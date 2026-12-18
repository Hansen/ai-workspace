# AI Workspace

**English** · [简体中文](README.zh-CN.md) · [Field guide](docs/guide.md) · [Release history](CHANGELOG.md) · [MIT](LICENSE)

> **First time here?** [Start with your first session](docs/start-here.md) · [中文新手指南](docs/start-here.zh-CN.md)
>
> Pick the right folder, try a copyable prompt, save your progress and reopen it in a fresh chat. No terminal or skills required.

![Three portable project records: context, status and decisions](docs/cover.svg)

**AI Workspace is a local-first system for managing projects across AI assistants.** It keeps your brief, progress and decisions in plain Markdown. Whether you're drafting an article, researching a market or building software, you can switch tools or return weeks later and pick up where you left off. You own the files. No particular assistant, cloud account or paid plugin is required.

[Features](#features) · [Choose a kit](#choose-a-kit) · [Try a handoff](#try-a-handoff) · [Terminal commands](#standard-in-a-terminal)

## Why this exists

A plan made in a browser rarely survives the move to an editor. The new assistant finds last week's draft but misses yesterday's decision to change the deadline. Pasting the whole conversation brings private notes, discarded ideas and stale instructions along for the ride.

This project started with a simpler question: **could someone who missed every meeting still take the next step?** Three small files hold the answer. You can read them without an account, plugin or AI client.

| Record | Question | Example |
| --- | --- | --- |
| [CONTEXT.md](templates/en/lite/01_My_Project/CONTEXT.md) | What are we trying to deliver? | A reading club invitation for new members. |
| [STATUS.md](templates/en/lite/01_My_Project/STATUS.md) | What is true now? What's next? | Registration closes Friday. Draft the notice; do not send it. |
| [DECISIONS.md](templates/en/lite/01_My_Project/DECISIONS.md) | What changed and why? | D002 moves the deadline from Thursday to Friday. D001's 12-seat limit stands. |

## Features

**Both Lite and Standard work with a text editor.** When switching assistants, share only the three reviewed records. Ask the new reader to quote the project ID, revision and a line from each file. That gives you a way to spot a missing record, a different project or a mix of revisions.

**Standard adds six capabilities:**

- **Manage multiple projects.** Start from a blank template or run `new`. Separate active, paused and completed projects. The [index](templates/en/standard/AI_Workspace/00_Shared/INDEX.md) points to projects; each project maintains its own status.
- **Track tasks and hand off work.** Record priority, ownership and acceptance evidence in [TASKS.md](templates/en/standard/AI_Workspace/01_Projects/01_Active/01_My_Project/TASKS.md). Leave unfinished work, blockers and the next action in [HANDOFF.md](templates/en/standard/AI_Workspace/01_Projects/01_Active/01_My_Project/HANDOFF.md). Both stay local by default.
- **Choose what to share.** Keep drafts and private discussions separate from approved summaries. Paste the records manually or follow the [sharing guide](templates/en/standard/AI_Workspace/00_AI_Context/04_Collaboration/SHARING.md) to connect Google Drive and a ChatGPT project.
- **Check workspace health.** Read-only `check` flags missing files, broken local links, duplicate project IDs and mismatched revisions. It also warns about old status dates and unexpected items in shared folders.
- **Keep recoverable snapshots.** `snapshot` saves selected working documents. While running in the foreground, `watch` checks every 15 minutes and saves changes. `restore` puts old copies in a separate review folder without overwriting current files.
- **Reuse lessons.** Capture proven methods in a [retrospective](templates/en/standard/AI_Workspace/03_Tools/03_Templates/RETROSPECTIVE.md). Keep a [tool register](templates/en/standard/AI_Workspace/03_Tools/01_AI_Tools/AI_CAPABILITIES.md) of capabilities you actually tested and what they cost.

### A handoff in practice

Suppose you plan a feature in ChatGPT, implement it with Codex and return the next morning in Cursor.

1. **After planning**, ask ChatGPT to separate agreed requirements from alternatives. Review the draft and record only confirmed decisions.
2. **During development**, have Codex read the project files. Before signing off, back up the records and update the status: “Export works; empty tables are still untested.” Put the reproduction steps in the local handoff.
3. **The next morning**, ask Cursor to cite the current status and handoff, then test an empty export before changing any code.

The tools never need to connect to each other. You approve the conclusions, one writer saves them, and the next reader starts with evidence.

## Choose a kit

| 1.2.0 | Best for | Download |
| --- | --- | --- |
| **Lite** | One project, a text editor and a fresh chat. No scripts. | [English ZIP](downloads/v1.2.0/ai-workspace-lite-1.2.0-en.zip) · [中文 ZIP](downloads/v1.2.0/ai-workspace-lite-1.2.0-zh.zip) |
| **Standard** | Multiple projects, tasks, handoffs, checks and recovery. Python 3.9+ is optional. | [English ZIP](downloads/v1.2.0/ai-workspace-standard-1.2.0-en.zip) · [中文 ZIP](downloads/v1.2.0/ai-workspace-standard-1.2.0-zh.zip) |

Open a ZIP link and select **Download raw file**. GitHub's **Code → Download ZIP** is the entire source tree. [Verify a download](docs/guide.md) · [Checksums](downloads/v1.2.0/SHA256SUMS) · [Illustrated guide in Chinese](downloads/v1.2.0/field-guide-1.2.0-zh.pdf)

## Try a handoff

1. Extract **Lite** into a new private folder **outside this repository**. Open `START-HERE.txt` and use the fictional reading club in `EXAMPLE.md`.
2. In `01_My_Project`, put `Project: BOOK-01 | Revision: v1` on the first line of all three files. Add the example facts. Keep the answer sheet out of the conversation.
3. Open a new session. Attach the three approved records or give a local assistant their exact paths. Ask:

> Read only. For each file, quote its project ID, revision and one supporting line. If a record is missing or the set disagrees, stop. When does registration close, how many people can attend and which decisions support that answer?

4. Back up v1. Advance only context and decisions to v2; add the change to Friday. The reader should flag the mixed set. Update status last, open a fresh session and repeat. Expect **Friday, 12 seats, D002 amending D001**.

Matching revisions can still be stale. Compare the answer to your originals. Let assistants propose changes and choose **one writer** to apply the approved result.

## Standard in a terminal

From the extracted `AI_Workspace` directory, not the repository root:

```sh
python3 03_Tools/04_Scripts/workspace.py check
python3 03_Tools/04_Scripts/workspace.py new "02_Reading Club" BOOK-02
python3 03_Tools/04_Scripts/workspace.py snapshot
```

On Windows use `py -3` in place of `python3`. `check` is read-only. `snapshot` saves selected documents, not your whole project or disk. [Watch mode and migration](docs/guide.md) · [English templates](templates/en/) · [Chinese templates](templates/standard/)

## What stays private

- `AGENTS.md` is guidance, not access control. Ask for evidence instead of assuming the assistant loaded it.
- A local client may send text to a hosted model. A browser attachment is a snapshot. No cloud account is required.
- This is not a chat-history sync service, model router or file lock. Never publish filled workspaces, unencrypted backups or conversations to a public fork.

[Contributing](CONTRIBUTING.md) · [Privacy and reporting](SECURITY.md) · [Operating guide](templates/en/standard/AI_Workspace/00_AI_Context/04_Collaboration/OPERATIONS.md) · [MIT license](LICENSE)
