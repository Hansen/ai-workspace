"""AI Workspace 1.2: offline checks, project creation and document history."""
import argparse
import hashlib
import json
import re
import sys
import tempfile
import time
import unicodedata
from datetime import date, datetime
from pathlib import Path, PureWindowsPath
from urllib.parse import unquote
from zipfile import BadZipFile, ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[2]
STAGES = [ROOT / '01_Projects' / name for name in
          ('01_Active', '02_On_Hold', '03_Completed')]
TEMPLATE = ROOT / '03_Tools/03_Templates/Project'
HISTORY = ROOT / '99_Archive/03_Old_Versions'
FOLDERS = ('00_Shared', '01_Planning', '02_Research', '03_Drafts',
           '04_Assets', '05_Deliverables', '06_Discussions', '99_Archive')
MEMORY = ('STATUS.md', 'CONTEXT.md', 'DECISIONS.md')
LOCAL = ('README.md', 'AGENTS.md', 'TASKS.md', 'HANDOFF.md')
SHARED = MEMORY + ('CHATGPT.md',)
DOCS = LOCAL + tuple('00_Shared/' + name for name in SHARED)
TOP = ('README.md', 'AGENTS.md', '00_Shared/INDEX.md')
HEADER = re.compile(r'Project: ([^|\n]+?)\s*\|\s*Revision: (v\d+)')
EMPTY = 'Project: UNSET | Revision: v0'


def local(path):
    """Do not cross directory links for project files or writes."""
    if path.resolve() != path:
        raise ValueError('Expected a local path: ' + str(path))
    return path


def projects():
    for stage in STAGES:
        for p in sorted(local(stage).iterdir()):
            if p.name.startswith('.') or p.is_symlink() or not p.is_dir():
                continue
            if any((p / n).exists() or (p / n).is_symlink()
                   for n in ('00_Shared', 'HANDOFF.md', 'TASKS.md', '01_Planning')):
                yield p


def documents():
    for name in TOP:
        yield ROOT / name
    for name in ('01_Projects/01_Active/AGENTS.md',
                 '00_AI_Context/04_Collaboration/OPERATIONS.md',
                 '03_Tools/01_AI_Tools/AI_CAPABILITIES.md',
                 '03_Tools/03_Templates/RETROSPECTIVE.md',
                 '03_Tools/04_Scripts/workspace.py'):
        if (ROOT / name).is_file():
            yield local(ROOT / name)
    for p in [TEMPLATE, *projects()]:
        for name in DOCS:
            yield local(p / name)


def read_files():
    files = {}
    for path in documents():
        if path.name == 'INDEX.md':
            # Only the main index may live behind a Drive directory link.
            if path.is_symlink():
                raise ValueError('The index file cannot itself be a symlink')
        else:
            local(path)
        files[path.relative_to(ROOT).as_posix()] = path.read_bytes()
    return files


def code_key(name):
    return unicodedata.normalize('NFC', name).casefold()


def check():
    errors, warnings, ids = [], [], {}
    texts = {}
    for path in documents():
        label = str(path.relative_to(ROOT))
        if not path.is_file() or path.is_symlink():
            errors.append('Missing file or invalid entry: ' + label)
            continue
        text = path.read_text(encoding='utf-8-sig')
        if not text.strip():
            errors.append('Empty file: ' + label)
        texts[path] = text
        if path.suffix != '.md':
            continue
        for link in re.findall(r'\]\(([^)]+)\)', text):
            name = unquote(link.split('#')[0])
            if not name or re.match(r'^\w+:', name):
                continue
            target = path.parent / name
            if Path(name).is_absolute() or not (target.resolve().is_relative_to(ROOT)
                                               or target == ROOT / '00_Shared/INDEX.md'):
                warnings.append('Check external path manually: ' + label)
            elif not target.exists():
                errors.append(f'Broken link: {label} -> {name}')
    print('AI Workspace 1.2 | Read-only local check and project list')
    for p in [TEMPLATE, *projects()]:
        for folder in FOLDERS:
            if not local(p / folder).is_dir():
                errors.append(f'{p.name} missing folder: {folder}')
        shared = p / '00_Shared'
        if shared.is_dir():
            for item in shared.iterdir():
                if item.name not in (*SHARED, '.DS_Store'):
                    warnings.append(f'{p.name} review extra shared item: {item.name}')
        data = [texts.get(shared / n, '').strip() for n in MEMORY]
        headers = [HEADER.fullmatch(t.partition('\n')[0]) for t in data]
        version = 'unverified'
        if all(headers) and len({h.groups() for h in headers}) == 1:
            code, version = headers[0].groups()
            if p == TEMPLATE and (code != 'UNSET' or version != 'v0'):
                errors.append('Master template header was filled in')
            elif code == 'UNSET':
                if version != 'v0':
                    errors.append(p.name + ' missing project ID')
            elif p != TEMPLATE:
                if not re.fullmatch(r'[A-Z][A-Z0-9_-]{1,31}', code):
                    warnings.append(p.name + ' nonstandard ID; check for ambiguity')
                key = code_key(code)
                if key in ids:
                    errors.append(f'Duplicate ID {code}: {ids[key]}, {p.name}')
                ids[key] = p.name
            version = code + ' / ' + version
        elif not any('Revision: ' in t or 'Project: ' in t for t in data) and p != TEMPLATE:
            old = re.search(r'^Version: (v\d+)\s*\|', data[0], re.M)
            if old:
                version = old[1] + ' (legacy: status only)'
            else:
                errors.append(p.name + ' missing project ID or revision')
        else:
            errors.append(p.name + ' mismatched IDs, revisions or malformed headers')
        if p == TEMPLATE:
            continue
        print(' ', p.relative_to(ROOT), '|', version)
        if p.parent == STAGES[0] and not (version.endswith(' / v0') or version.startswith('v0 (')):
            stamp = re.search(r'Updated:\s*(\d{4}-\d\d-\d\d)', data[0])
            try:
                age = (date.today() - date.fromisoformat(stamp[1])).days if stamp else None
            except ValueError:
                age = None
            if age is None or age < 0:
                warnings.append(p.name + ' missing a valid update date')
            elif age > 30:
                warnings.append(f'{p.name} last updated {age} days ago')
    for level, msgs in [('warnings', warnings), ('errors', errors)]:
        for msg in msgs:
            print(level + ': ' + msg)
    print(f'{len(texts)} files | {len(errors)} errors | {len(warnings)} warnings')
    recent = max(local(HISTORY).glob('Workspace_*.zip'), default=None)
    print('Latest snapshot:', recent.name if recent else 'none; run snapshot before major changes')
    print('Cloud, external URLs and model access were not checked. A check is not a backup.')
    return not errors


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verified(path):
    with ZipFile(local(path)) as z:
        manifest = json.loads(z.read('SHA256.json'))
        if not manifest or sorted(z.namelist()) != sorted([*manifest, 'SHA256.json']):
            raise ValueError('Incomplete snapshot manifest')
        files = {}
        for name, expected in manifest.items():
            if (not name.endswith(('.md', '.py')) or '\\' in name or ':' in name
                    or name.startswith('/') or '..' in name.split('/')):
                raise ValueError('Invalid snapshot path')
            data = z.read(name)
            if digest(data) != expected:
                raise ValueError('Snapshot checksum failed: ' + name)
            files[name] = data
        return files


def snapshot():
    files = read_files()
    manifest = {k: digest(v) for k, v in files.items()}
    local(HISTORY).mkdir(parents=True, exist_ok=True)
    latest = max(HISTORY.glob('Workspace_*.zip'), default=None)
    if latest:
        try:
            if verified(latest) == files:
                print('Unchanged; reusing verified snapshot:', latest)
                return
        except (BadZipFile, KeyError, ValueError):
            print('Warning: previous snapshot invalid. Keeping it and creating another.')
    path = HISTORY / datetime.now().strftime('Workspace_%Y%m%d_%H%M%S_%f.zip')
    with ZipFile(path, 'x', compression=ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)
        z.writestr('SHA256.json', json.dumps(manifest, ensure_ascii=False, indent=2))
    path.chmod(0o600)
    if verified(path) != files or files != read_files():
        raise ValueError('Files changed during capture or verification failed; pause edits and review')
    print(f'Verified {len(files)} working files: {path}')


def restore(name):
    if not name.endswith('.zip') or Path(name).name != name:
        raise ValueError('Provide only the ZIP filename from local history')
    files = verified(HISTORY / name)
    dest = Path(tempfile.mkdtemp(prefix='Review_', dir=local(HISTORY)))
    for key, data in files.items():
        target = dest / key
        target.parent.mkdir(exist_ok=True, parents=True)
        with target.open('xb') as f:
            f.write(data)
        if target.read_bytes() != data:
            raise ValueError('Restored file verification failed')
    print(f'Restored {len(files)} files separately; originals untouched: {dest}')


def create(name, code):
    if (not name or name != name.strip() or name.startswith('.') or name.endswith('.')
            or PureWindowsPath(name).is_reserved() or re.search(r'[<>:"/\\|?*\x00-\x1f]', name)):
        raise ValueError('Use a single portable folder name')
    if not re.fullmatch(r'[A-Z][A-Z0-9_-]{1,31}', code):
        raise ValueError('Use 2-32 uppercase letters, digits, underscores or hyphens, starting with a letter')
    if not check():
        raise ValueError('Resolve check errors before creating a project')
    for p in projects():
        text = (p / '00_Shared/STATUS.md').read_text(encoding='utf-8-sig')
        header = HEADER.fullmatch(text.strip().partition('\n')[0])
        if code_key(name) == code_key(p.name) or (header and code_key(header[1]) == code_key(code)):
            raise ValueError('Project name or ID already exists; no changes made')
    dest = STAGES[0] / name
    if dest.exists() or dest.is_symlink():
        raise ValueError('Destination already exists')
    docs = {n: (TEMPLATE / n).read_text(encoding='utf-8-sig') for n in DOCS}
    for file in MEMORY:
        key = '00_Shared/' + file
        if not docs[key].startswith(EMPTY):
            raise ValueError('Review the blank master header first')
        docs[key] = docs[key].replace(EMPTY, f'Project: {code} | Revision: v0', 1)
    dest.mkdir()
    for folder in FOLDERS:
        (dest / folder).mkdir()
    for key, text in docs.items():
        with (dest / key).open('x', encoding='utf-8') as f:
            f.write(text)
    print('Created locally, not connected to cloud:', dest)
    print('Confirm what can be shared. Fill in all three records and advance to v1.')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest='command', required=True)
    commands.add_parser('check', help='Read-only checks and project list')
    commands.add_parser('snapshot', help='Check and capture selected documents')
    commands.add_parser('watch', help='Check every 15 minutes and snapshot changes; Ctrl+C stops')
    commands.add_parser('restore', help='Restore to a new directory').add_argument('zip_name')
    new = commands.add_parser('new', help='Create a local project from the blank template')
    new.add_argument('name')
    new.add_argument('code')
    args = cli.parse_args()
    if args.command == 'restore':
        restore(args.zip_name)
    elif args.command == 'new':
        create(args.name, args.code)
    elif args.command == 'watch':
        print('Watching in foreground; Ctrl+C stops.')
        try:
            while True:
                if check():
                    snapshot()
                else:
                    print('Check failed; skipping snapshot')
                time.sleep(900)
        except KeyboardInterrupt:
            print('Watch stopped')
    elif not check():
        return 1
    elif args.command == 'snapshot':
        snapshot()
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, BadZipFile, RuntimeError) as exc:
        sys.exit(f'Failed: {exc}')
