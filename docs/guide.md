# Field guide · 使用与迁移手册

[English home](../README.md) · [中文首页](../README.zh-CN.md) · [Downloads / 下载](../CHANGELOG.md)

New here? [Walk through your first session](start-here.md) before using the optional commands.

第一次用？先看[新手指南：选目录、开会话、用技能、做交接](start-here.zh-CN.md)，不用先学命令。

## 1. Choose and verify · 选择与校验

Lite is for one project. Standard adds a folder tree and an optional Python utility. Download a single kit and its version's `SHA256SUMS`. Compare the **entire** digest next to the exact filename. A checksum detects changed bytes; it does not verify who published the file.

一个项目优先选 Lite，需要管理多个项目时再选 Standard。下载 ZIP 和该版的 `SHA256SUMS`，在下载目录运行对应命令，文件名按实际选择替换。检查完整摘要是否一致。校验可以发现文件变化，不能证明发布者身份。

```sh
# macOS
shasum -a 256 ai-workspace-standard-1.2.0-en.zip
# Linux
sha256sum ai-workspace-standard-1.2.0-en.zip
```

```powershell
Get-FileHash .\ai-workspace-standard-1.2.0-zh.zip -Algorithm SHA256
```

Keep working files in a private folder outside any public clone. Check whether its parent is already synced. Use UTF-8 plain text; keep the `.md` extension.

在公开仓库之外新建私人目录，先检查父目录是否自动同步。保存为 UTF-8 纯文本，别让编辑器追加 `.txt`。

## 2. First project · 第一个项目

| Edition / 版本 | Open this folder / 打开目录 |
| --- | --- |
| Lite EN | `01_My_Project` |
| Lite 中文 | `01_我的项目` |
| Standard EN | `AI_Workspace/01_Projects/01_Active/01_My_Project` |
| Standard 中文 | `AI_Workspace/01_Projects/01_Active/01_我的项目` |

In Standard, the records live in the project's `00_Shared`. The other `00_Shared` at workspace level holds **only the index**. Never merge the two. Keep `TASKS.md` and `HANDOFF.md` next to the project README, outside the shared folder.

标准版在项目内的 `00_Shared` 维护三份记录。工作区顶层的同名目录只放索引，两者不能合并。本地任务表与交接单和项目 README 同级，不随摘要同步。

**Use the header that matches your kit.** The languages have different paths and header syntax. Do not mix utilities, rename standard subfolders or turn these headers into Markdown headings.

**首行必须对应下载版本。** 语言版本的目录名、标头格式不同，不能混用脚本，也不要把首行改成 Markdown 标题。先填同一代号和批次，再填背景、目标、已确认决定和下一步。

| Kit | First line of all three records / 三份首行 | Status date / 进度日期 |
| --- | --- | --- |
| EN | `Project: BOOK-01 \| Revision: v1` | `Updated: 2026-12-16` |
| 中文 | `项目代号：BOOK-01 \| 批次：v1` | `更新日期：2026-12-16` |

## 3. Switch assistants · 更换助手

**Local client:** start in the project folder. Explicitly request the README, AGENTS and three records. A cloud development environment does not automatically see your laptop. **Web or mobile:** paste only approved records with filenames, not the whole ZIP. For an optional connected source, check its scope and compare the actual web copy before trusting a response.

**本地工具**：从具体项目启动，明确要求读取 README、AGENTS 和三份原文。远程开发环境无法天然访问本地电脑。**网页或手机**：只上传审核后的三份文件或粘贴带文件名的正文。使用云盘来源时，核对授权范围和网页端的实际文件，再验证模型引用。

> Return a draft handoff: project ID, base revision, confirmed results and evidence, unresolved questions, next action and acceptance test. Do not write, publish or spend credits.

> 只输出交接稿：项目代号、依据批次、已确认结果与证据、未决问题、下一步与验收标准。不写文件、不发布、不消费额度。

Only one writer applies changes. Re-read the local originals first. If anything changed, reconcile it before continuing. Back up, update context and decisions, then status and its date last. Increment all three revisions together. A decision change gets a new ID referencing the previous one.

只允许一个编辑者写回。先重读原件；发现差异就暂停核对。备份后先改背景和决策，最后改进度和日期。三份标头统一升级，修改决定时追加新编号指向旧决定。

## 4. Check and recover · 体检与恢复

From `AI_Workspace` with Python 3.9+. Windows: substitute `py -3`. Only run on a workspace you have permission to read in full. No third-party packages or network calls are needed by the tool itself.

在 `AI_Workspace` 根目录执行，需 Python 3.9+，Windows 可用 `py -3`。只在获准读取整个工作区时使用。脚本无需第三方依赖，不主动联网。

```sh
python3 03_Tools/04_Scripts/workspace.py check
python3 03_Tools/04_Scripts/workspace.py new "02_Reading Club" BOOK-02
python3 03_Tools/04_Scripts/workspace.py snapshot
python3 03_Tools/04_Scripts/workspace.py watch
```

| Command | English | 中文 |
| --- | --- | --- |
| `check` | Read-only. Errors return nonzero. Warnings include extra shared items and old status dates. | 只读。错误返回非零；额外共享项、长期未更新会提醒。 |
| `new` | Creates a local v0 project, not a cloud entry. Use an ID starting with a capital, then uppercase letters, digits, `_` or `-`, 2–32 characters total. | 只建本地 v0 项目。代号以大写英文字母开头，允许大写字母、数字、下划线和连字符，共 2–32 位。 |
| `snapshot` | Checks first, then saves selected documents. Unchanged content reuses the last verified snapshot. | 先检查，再保存指定文档。内容无变化时复用已核验快照。 |
| `watch` | Runs immediately, then every 15 minutes while awake. Foreground only. Stop with Ctrl+C. No automatic pruning. | 前台立即运行，以后每 15 分钟一轮。按 Ctrl+C 停止，不自动删除历史。 |
| `restore` | Copies a trusted snapshot to a separate review folder, never over the live project. | 仅从自己可信的快照恢复到新目录，不覆盖原件。 |

**Recovery drill:** Pick a filename from `99_Archive/03_Old_Versions`. Replace the example below with that basename, not a full path. Compare the restored files against your originals before selectively merging. Snapshots are unencrypted and exclude arbitrary drafts, source repositories and media. Keep a separate device backup.

**恢复演练**：在 `99_Archive/03_Old_Versions` 找到快照文件名，替换下方示例，仅填写文件名。恢复后先核对再逐项合并，不能用恢复目录替换整个工作区。快照未加密，不包括所有草稿、代码或素材。请另做独立设备备份。

```sh
python3 03_Tools/04_Scripts/workspace.py restore "Workspace_YYYYMMDD_HHMMSS_NNNNNN.zip"
```

## 5. Upgrade without overwriting · 不覆盖原件地升级

Stop writers and back up outside sync. Extract 1.2 into a new directory, then work on copies. Preserve decision IDs and the actual revision. Never run two sync clients on overlapping trees.

先停止并行编辑，在同步范围外备份。将 1.2 解压到新目录，只在副本上迁移。保留决策编号和实际版本，不要并行同步新旧目录。

| Starting point / 起点 | Migration / 迁移方式 |
| --- | --- |
| 1.0 | Compare all three originals first. Assign one ID and revision. Remove conflicting old version fields only in the copy. / 先确认三份原件一致，统一补代号和批次，只在副本中整理旧版本字段。 |
| 1.1 | Carry forward the reviewed records and merge rules manually. Add blank task and handoff files. / 沿用审核过的三份记录，手动合并规则，补齐本地任务和交接空表。 |
| Lite → Standard | Copy the three records into one project's `00_Shared`, never the index. / 将三份记录复制到具体项目的共享区，而非工作区总索引。 |
| 中文 ↔ EN | Start from the destination kit. Translate just the technical headers and status date label; keep the same ID and revision. / 用目标语言的完整模板，只转换技术标头和进度日期标签，保留代号和版本。 |

Run `check` where available. Ask a fresh reader to quote a changed fact and an unchanged fact. Switch only after comparing both with the originals. Recheck all source links after moving any synced folder.

能运行时先执行体检。新开会话，让助手分别引用一条已变更和一条没变的事实。对照原件无误才切换。移动已同步目录后重新核对来源链接。

[Cloud setup / 云端设置](../templates/standard/AI_Workspace/00_AI_Context/04_AI协作规范/跨端配置.md) · [English sharing guide](../templates/en/standard/AI_Workspace/00_AI_Context/04_Collaboration/SHARING.md)
