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
TEMPLATE = ROOT / '03_Tools/03_Templates/通用项目'
HISTORY = ROOT / '99_Archive/03_Old_Versions'
FOLDERS = ('00_Shared', '01_项目规划', '02_调研资料', '03_内容创作',
           '04_素材资源', '05_交付成果', '06_会议与讨论记录', '99_历史归档')
MEMORY = ('STATUS.md', 'CONTEXT.md', 'DECISIONS.md')
LOCAL = ('README.md', 'AGENTS.md', 'TASKS.md', 'HANDOFF.md')
SHARED = MEMORY + ('CHATGPT.md',)
DOCS = LOCAL + tuple('00_Shared/' + name for name in SHARED)
TOP = ('README.md', 'AGENTS.md', '00_Shared/INDEX.md')
HEADER = re.compile(r'项目代号：([^|\n]+?)\s*\|\s*批次：(v\d+)')
EMPTY = '项目代号：待填 | 批次：v0'


def local(path):
    """Do not cross directory links for project files or writes."""
    if path.resolve() != path:
        raise ValueError('不是普通本地路径：' + str(path))
    return path


def projects():
    for stage in STAGES:
        for p in sorted(local(stage).iterdir()):
            if p.name.startswith('.') or p.is_symlink() or not p.is_dir():
                continue
            if any((p / n).exists() or (p / n).is_symlink()
                   for n in ('00_Shared', 'HANDOFF.md', 'TASKS.md', '01_项目规划')):
                yield p


def documents():
    for name in TOP:
        yield ROOT / name
    for name in ('01_Projects/01_Active/AGENTS.md',
                 '00_AI_Context/04_AI协作规范/工作区1.2.md',
                 '03_Tools/01_AI_Tools/AI_CAPABILITIES.md',
                 '03_Tools/03_Templates/项目复盘.md',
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
                raise ValueError('索引文件不应单独链接')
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
            errors.append('缺少文件或入口异常：' + label)
            continue
        text = path.read_text(encoding='utf-8-sig')
        if not text.strip():
            errors.append('文件为空：' + label)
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
                warnings.append('手动核对跨目录引用：' + label)
            elif not target.exists():
                errors.append(f'链接失效：{label} → {name}')
    print('AI Workspace 1.2 | 本地只读体检与项目导航')
    for p in [TEMPLATE, *projects()]:
        for folder in FOLDERS:
            if not local(p / folder).is_dir():
                errors.append(f'{p.name} 缺目录：{folder}')
        shared = p / '00_Shared'
        if shared.is_dir():
            for item in shared.iterdir():
                if item.name not in (*SHARED, '.DS_Store'):
                    warnings.append(f'{p.name} 共享区额外文件或目录，请核对：{item.name}')
        data = [texts.get(shared / n, '').strip() for n in MEMORY]
        headers = [HEADER.fullmatch(t.partition('\n')[0]) for t in data]
        version = '未核实'
        if all(headers) and len({h.groups() for h in headers}) == 1:
            code, version = headers[0].groups()
            if p == TEMPLATE and (code != '待填' or version != 'v0'):
                errors.append('母版标头已被填写')
            elif code == '待填':
                if version != 'v0':
                    errors.append(p.name + ' 缺项目代号')
            elif p != TEMPLATE:
                if not re.fullmatch(r'[A-Z][A-Z0-9_-]{1,31}', code):
                    warnings.append(p.name + ' 代号非标准，请确认可区分项目')
                key = code_key(code)
                if key in ids:
                    errors.append(f'重复代号 {code}：{ids[key]}、{p.name}')
                ids[key] = p.name
            version = code + ' / ' + version
        elif not any('批次：' in t or '项目代号：' in t for t in data) and p != TEMPLATE:
            old = re.search(r'^版本：(v\d+)\s*\|', data[0], re.M)
            if old:
                version = old[1] + '（旧版，仅核对进度版本）'
            else:
                errors.append(p.name + ' 缺项目代号或批次')
        else:
            errors.append(p.name + ' 三份摘要的代号或批次不一致，或标头格式错误')
        if p == TEMPLATE:
            continue
        print(' ', p.relative_to(ROOT), '|', version)
        if p.parent == STAGES[0] and not (version.endswith(' / v0') or version.startswith('v0（')):
            stamp = re.search(r'更新(?:日期)?[：:]\s*(\d{4}-\d\d-\d\d)', data[0])
            try:
                age = (date.today() - date.fromisoformat(stamp[1])).days if stamp else None
            except ValueError:
                age = None
            if age is None or age < 0:
                warnings.append(p.name + ' 进度缺有效更新日期')
            elif age > 30:
                warnings.append(f'{p.name} 距更新已 {age} 天')
    for level, msgs in [('提醒', warnings), ('错误', errors)]:
        for msg in msgs:
            print(level + '：' + msg)
    print(f'{len(texts)} 份文件 | {len(errors)} 错误 | {len(warnings)} 提醒')
    recent = max(local(HISTORY).glob('Workspace_*.zip'), default=None)
    print('最近工作快照：', recent.name if recent else '尚无，请在重要变更前执行 snapshot')
    print('云端、外部链接与模型读取：未联网核实。体检不代表已备份。')
    return not errors


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verified(path):
    with ZipFile(local(path)) as z:
        manifest = json.loads(z.read('SHA256.json'))
        if not manifest or sorted(z.namelist()) != sorted([*manifest, 'SHA256.json']):
            raise ValueError('快照清单不完整')
        files = {}
        for name, expected in manifest.items():
            if (not name.endswith(('.md', '.py')) or '\\' in name or ':' in name
                    or name.startswith('/') or '..' in name.split('/')):
                raise ValueError('快照路径异常')
            data = z.read(name)
            if digest(data) != expected:
                raise ValueError('快照校验失败：' + name)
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
                print('内容无变化，复用已校验快照：', latest)
                return
        except (BadZipFile, KeyError, ValueError):
            print('提醒：上一份快照异常，保留原件并另建快照')
    path = HISTORY / datetime.now().strftime('Workspace_%Y%m%d_%H%M%S_%f.zip')
    with ZipFile(path, 'x', compression=ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)
        z.writestr('SHA256.json', json.dumps(manifest, ensure_ascii=False, indent=2))
    path.chmod(0o600)
    if verified(path) != files or files != read_files():
        raise ValueError('快照写入期间文件变化或校验失败，请停止编辑并复核')
    print(f'已核对 {len(files)} 份工作文档：{path}')


def restore(name):
    if not name.endswith('.zip') or Path(name).name != name:
        raise ValueError('只输入本地历史目录内的 ZIP 文件名')
    files = verified(HISTORY / name)
    dest = Path(tempfile.mkdtemp(prefix='恢复核对_', dir=local(HISTORY)))
    for key, data in files.items():
        target = dest / key
        target.parent.mkdir(exist_ok=True, parents=True)
        with target.open('xb') as f:
            f.write(data)
        if target.read_bytes() != data:
            raise ValueError('恢复后校验失败')
    print(f'已恢复 {len(files)} 份到独立目录，未覆盖原件：{dest}')


def create(name, code):
    if (not name or name != name.strip() or name.startswith('.') or name.endswith('.')
            or PureWindowsPath(name).is_reserved() or re.search(r'[<>:"/\\|?*\x00-\x1f]', name)):
        raise ValueError('请用单层、可跨平台的项目名')
    if not re.fullmatch(r'[A-Z][A-Z0-9_-]{1,31}', code):
        raise ValueError('代号为 2–32 位大写字母、数字、下划线或连字符，以字母开头')
    if not check():
        raise ValueError('先处理上述错误，再创建项目')
    for p in projects():
        text = (p / '00_Shared/STATUS.md').read_text(encoding='utf-8-sig')
        header = HEADER.fullmatch(text.strip().partition('\n')[0])
        if code_key(name) == code_key(p.name) or (header and code_key(header[1]) == code_key(code)):
            raise ValueError('项目名或代号已存在，未写入')
    dest = STAGES[0] / name
    if dest.exists() or dest.is_symlink():
        raise ValueError('目标已存在')
    docs = {n: (TEMPLATE / n).read_text(encoding='utf-8-sig') for n in DOCS}
    for file in MEMORY:
        key = '00_Shared/' + file
        if not docs[key].startswith(EMPTY):
            raise ValueError('请先核对空白母版标头')
        docs[key] = docs[key].replace(EMPTY, f'项目代号：{code} | 批次：v0', 1)
    dest.mkdir()
    for folder in FOLDERS:
        (dest / folder).mkdir()
    for key, text in docs.items():
        with (dest / key).open('x', encoding='utf-8') as f:
            f.write(text)
    print('已建本地项目，尚未连接云端：', dest)
    print('请确认可共享的名称、目标与首个任务，填写三份摘要并升至 v1。')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest='command', required=True)
    commands.add_parser('check', help='只读体检和本地项目导航')
    commands.add_parser('snapshot', help='体检并保存工作文档快照')
    commands.add_parser('watch', help='前台每 15 分钟体检并按变化备份，Ctrl+C 停止')
    commands.add_parser('restore', help='恢复至新目录').add_argument('zip_name')
    new = commands.add_parser('new', help='从空白母版创建本地项目')
    new.add_argument('name')
    new.add_argument('code')
    args = cli.parse_args()
    if args.command == 'restore':
        restore(args.zip_name)
    elif args.command == 'new':
        create(args.name, args.code)
    elif args.command == 'watch':
        print('前台自动备份，按 Ctrl+C 停止。')
        try:
            while True:
                if check():
                    snapshot()
                else:
                    print('体检异常，本轮不创建快照')
                time.sleep(900)
        except KeyboardInterrupt:
            print('已停止自动备份')
    elif not check():
        return 1
    elif args.command == 'snapshot':
        snapshot()
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, BadZipFile, RuntimeError) as exc:
        sys.exit(f'未完成：{exc}')
