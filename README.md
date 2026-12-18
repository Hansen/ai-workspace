# AI Workspace

**English** · [简体中文](README.zh-CN.md) · [Field guide](docs/guide.md) · [Release history](CHANGELOG.md) · [MIT](LICENSE)

![Three portable project records: context, status and decisions](docs/cover.svg)

**Switch assistants without starting over.** Keep your project in plain Markdown, not in a particular chat app. Give the next assistant just enough information to continue.

## Why this exists

A plan made in a browser rarely survives the move to an editor. The new assistant finds last week's draft but misses yesterday's decision to change the deadline. Pasting the whole conversation brings private notes, discarded ideas and stale instructions along for the ride.

This project started with a simpler question: **could someone who missed every meeting still take the next step?** Three small files hold the answer. You can read them without an account, plugin or AI client.

| Record | Question | Example |
| --- | --- | --- |
| [CONTEXT.md](templates/en/lite/01_My_Project/CONTEXT.md) | What are we trying to deliver? | A reading club invitation for new members. |
| [STATUS.md](templates/en/lite/01_My_Project/STATUS.md) | What is true now? What's next? | Registration closes Friday. Draft the notice; do not send it. |
| [DECISIONS.md](templates/en/lite/01_My_Project/DECISIONS.md) | What changed and why? | D002 moves the deadline from Thursday to Friday. D001's 12-seat limit stands. |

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
