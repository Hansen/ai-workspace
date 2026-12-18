"""Exercise the same archives a reader downloads, without a model or cloud account."""
import hashlib
import re
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path, PurePosixPath
from urllib.parse import unquote
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = ROOT / 'downloads'
CURRENT = DOWNLOADS / 'v1.2.0'
RECORDS = {'CONTEXT.md', 'STATUS.md', 'DECISIONS.md'}


def workspace_files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in root.rglob('*') if p.is_file() and p.name != '.gitkeep'}


class Distribution(unittest.TestCase):
    def test_release_manifests(self):
        for version, count in [('1.0.0', 2), ('1.1.0', 2), ('1.2.0', 5)]:
            folder = DOWNLOADS / ('v' + version)
            lines = (folder / 'SHA256SUMS').read_text(encoding='utf-8').splitlines()
            self.assertEqual(len(lines), count)
            expected = {p.name for p in folder.iterdir() if p.suffix in ('.pdf', '.zip')}
            for line in lines:
                digest, name = line.split('  ')
                expected.remove(name)
                self.assertEqual(hashlib.sha256((folder / name).read_bytes()).hexdigest(), digest, name)
            self.assertFalse(expected)

    def test_archives_and_embedded_guides(self):
        for archive in DOWNLOADS.glob('*/*.zip'):
            with self.subTest(kit=archive.name), ZipFile(archive) as z:
                self.assertIsNone(z.testzip())
                seen = set()
                for info in z.infolist():
                    name = info.filename
                    self.assertNotIn(name.casefold(), seen)
                    seen.add(name.casefold())
                    self.assertFalse(stat.S_ISLNK(info.external_attr >> 16))
                    self.assertNotRegex(name, r'[:\\]|^/|(^|/)\.')
                    if not info.is_dir():
                        self.assertIn(PurePosixPath(name).suffix, {'.pdf', '.py', '.md', '.txt'})
                if archive.name.endswith('-zh.zip'):
                    pdf, = [n for n in z.namelist() if n.endswith('.pdf')]
                    self.assertEqual(z.read(pdf), next(archive.parent.glob('*.pdf')).read_bytes())
                if '-lite-' in archive.name:
                    self.assertFalse(any(n.endswith('.py') for n in seen))
                    self.assertEqual({PurePosixPath(n).name for n in z.namelist()
                                      if n.endswith('.md') and '/' in n}, RECORDS)

    def test_editable_templates(self):
        for archive in CURRENT.glob('*.zip'):
            lang = 'en' if archive.name.endswith('-en.zip') else ''
            edition = 'lite' if '-lite-' in archive.name else 'standard'
            folder = ROOT / 'templates' / lang / edition
            with self.subTest(kit=archive.name), ZipFile(archive) as z:
                source = workspace_files(folder)
                names = {n for n in z.namelist() if not n.endswith(('/', '.pdf'))}
                self.assertEqual(set(source), names)
                for name, data in source.items():
                    self.assertEqual(data.replace(b'\r\n', b'\n'), z.read(name).replace(b'\r\n', b'\n'), name)
                dirs = {p.relative_to(folder).as_posix() + '/' for p in folder.rglob('*') if p.is_dir()}
                self.assertEqual(dirs, {n for n in z.namelist() if n.endswith('/')})

    def test_relative_markdown_links(self):
        for doc in ROOT.rglob('*.md'):
            if '.git' in doc.parts:
                continue
            for link in re.findall(r'\]\(([^)\n]+)\)', doc.read_text(encoding='utf-8')):
                if link.startswith(('https://', 'http://', '#')):
                    continue
                target = (doc.parent / unquote(link.split('#')[0])).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.exists(), f'{doc}: {link}')


class Standard(unittest.TestCase):
    def exercise(self, language):
        temp = tempfile.TemporaryDirectory(prefix='Workspace 测试 ')
        self.addCleanup(temp.cleanup)
        with ZipFile(CURRENT / f'ai-workspace-standard-1.2.0-{language}.zip') as archive:
            archive.extractall(temp.name)
        root = Path(temp.name) / 'AI_Workspace'
        script = root / '03_Tools/04_Scripts/workspace.py'
        history = root / '99_Archive/03_Old_Versions'
        active = root / '01_Projects/01_Active'

        def run(*args, success=True):
            result = subprocess.run([sys.executable, '-X', 'utf8', script, *args],
                                    cwd=temp.name, capture_output=True, encoding='utf-8', timeout=30)
            self.assertNotIn('Traceback', result.stderr)
            self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)

        initial = workspace_files(root)
        run('check')
        self.assertEqual(initial, workspace_files(root))
        run('new', '02_Reading 会', 'BOOK-02')
        run('new', '03_Other', 'BOOK-02', success=False)
        self.assertFalse((active / '03_Other').exists())
        shared = active / '02_Reading 会/00_Shared'
        self.assertEqual({f.name for f in shared.iterdir()}, RECORDS | {'CHATGPT.md'})
        run('snapshot')
        run('snapshot')
        snapshot, = history.glob('Workspace_*.zip')
        for record in ['CONTEXT.md', 'DECISIONS.md', 'STATUS.md']:
            path = shared / record
            before = path.read_text(encoding='utf-8')
            self.assertIn('BOOK-02', before)
            path.write_text(before.replace('v0', 'v1'), encoding='utf-8')
            if record == 'DECISIONS.md':
                run('check', success=False)
                run('snapshot', success=False)
                self.assertEqual(list(history.glob('*.zip')), [snapshot])
        run('check')
        run('snapshot')
        self.assertEqual(len(list(history.glob('*.zip'))), 2)
        run('restore', snapshot.name)
        restored, = [p for p in history.iterdir() if p.is_dir()]
        self.assertIn('v0', (restored / path.relative_to(root)).read_text(encoding='utf-8'))
        self.assertIn('v1', path.read_text(encoding='utf-8'))

    def test_english_standard(self):
        self.exercise('en')

    def test_chinese_standard(self):
        self.exercise('zh')


if __name__ == '__main__':
    unittest.main()
