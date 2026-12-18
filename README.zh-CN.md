# AI Workspace｜换个 AI，接着做

[English](README.md) · **简体中文** · [使用与升级](docs/guide.md) · [版本记录](CHANGELOG.md) · [MIT](LICENSE)

![三份文件接续项目：背景、进度和决定](docs/cover.svg)

用三个普通文本文件保留项目记忆。原件留在自己电脑上，只把经过审核的内容交给下一个助手。不需要 Devin、云盘或付费插件。

## 为什么做这个项目

在网页上讨论了一上午，换到编辑器里开始写稿，助手找到了上周的草稿，却不知道报名截止日昨天已经改了。把整段聊天搬过去，又会带上私人讨论和早已否决的选项。

我们从一个具体问题出发：**一个从没参加过会议的人，能不能只看几份文件就正确接手？** 把长期背景、当前状态和已经拍板的决定分开，读者就能知道该做什么，也能查清为什么。

| 文件 | 回答什么 | 读书会示例 |
| --- | --- | --- |
| [CONTEXT.md](templates/lite/01_我的项目/CONTEXT.md) | 为谁做，交付什么？ | 写一份给新读者的报名通知。 |
| [STATUS.md](templates/lite/01_我的项目/STATUS.md) | 现在怎样，下一步是什么？ | 周五截止。先起草，不直接发布。 |
| [DECISIONS.md](templates/lite/01_我的项目/DECISIONS.md) | 哪些事确认过，后来改了什么？ | D002 只将截止日从周四改为周五，D001 的 12 人上限不变。 |

## 选择一个版本

| 1.2.0 | 适用场景 | 下载 |
| --- | --- | --- |
| **Lite 轻量版** | 第一次尝试。一个项目、一款文本编辑器即可，不含程序。 | [中文 ZIP](downloads/v1.2.0/ai-workspace-lite-1.2.0-zh.zip) · [English ZIP](downloads/v1.2.0/ai-workspace-lite-1.2.0-en.zip) |
| **Standard 标准版** | 多项目、本地任务与交接、体检和恢复。可选工具需要 Python 3.9+。 | [中文 ZIP](downloads/v1.2.0/ai-workspace-standard-1.2.0-zh.zip) · [English ZIP](downloads/v1.2.0/ai-workspace-standard-1.2.0-en.zip) |

点开 ZIP 后选择 **Download raw file**。首页 **Code → Download ZIP** 下载的是整个源码仓库，不是单个套用包。

[六页中文图解](downloads/v1.2.0/field-guide-1.2.0-zh.pdf) · [下载校验值](downloads/v1.2.0/SHA256SUMS) · [1.0 和 1.1 历史版本](CHANGELOG.md)

## 第一次交接

1. 把 Lite 解压到**仓库之外的新私人文件夹**。打开 `先读我.txt` 和 `读书会示例.txt`，先用虚构资料练习。
2. 在 `01_我的项目` 的三份记录首行都写 `项目代号：BOOK-01 | 批次：v1`，按示例填入第一轮内容。不要把示例答案一起交给助手。
3. 新开会话。手动提供三份审核后的文件，或让有权限的本地助手读取指定路径。可以直接这样问：

> 只读接手。分别列出三份文件的项目代号、批次和一句原文。缺件、混版或内容矛盾就先停下。报名何时截止、多少人、依据哪几条决定？

4. 备份后只把背景和决策升到 v2，追加周五截止的决定。此时助手应指出混版。最后把进度更新到 v2，另开会话再问。正确结果是**周五、12 人，D002 只修改 D001 的截止日**。

三份旧文件也可能彼此一致，仍要对照本地原件。多个 AI 可以同时给建议，只让一个编辑者在本人确认后写回。

## 标准版命令

在解压后的 `AI_Workspace` 目录运行，不是在源码仓库根目录运行：

```sh
python3 03_Tools/04_Scripts/workspace.py check
python3 03_Tools/04_Scripts/workspace.py new "02_读书会" BOOK-02
python3 03_Tools/04_Scripts/workspace.py snapshot
```

Windows 可用 `py -3` 代替 `python3`。`check` 只读；`snapshot` 保存指定工作文档，不是整机或全部项目备份。详见[前台自动备份、恢复与迁移](docs/guide.md)、[中文操作手册](templates/standard/AI_Workspace/00_AI_Context/04_AI协作规范/工作区1.2.md)。

## 使用边界

- `AGENTS.md` 是工作说明，不是权限控制。不同宿主加载方式不同，要让助手引用原文核实。
- 本地打开文件不代表模型离线。聊天附件是快照，云盘来源也不保证实时更新。
- 本项目不搬运聊天记录、不调度模型、不锁定文件。请勿把填写过的工作区、未加密的快照、聊天记录或个人资料提交到公开仓库。

[参与贡献](CONTRIBUTING.md) · [隐私与反馈](SECURITY.md) · [版本说明](CHANGELOG.md) · [MIT 许可](LICENSE)
