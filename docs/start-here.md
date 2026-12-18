# Your first session: open a project, save it and pick up tomorrow

[Home](../README.md) · [简体中文](start-here.zh-CN.md) · [Which folder?](#folders) · [Daily prompts](#daily) · [Skills](#skill) · [Troubleshooting](#help)

**Your project folder is your desk.** A new assistant may know nothing about yesterday's conversation. Give it the three notes on that desk. You'll know the handoff worked when a fresh chat can explain what changed and what to do next.

## 1. Download one kit and extract it

| What do you want to do? | Pick one | Find this after extraction |
| --- | --- | --- |
| Work on one project or use a browser or phone | [Download Lite in English](https://github.com/Hansen/ai-workspace/releases/download/v1.2.0/ai-workspace-lite-1.2.0-en.zip) | `START-HERE.txt` and `01_My_Project` |
| Manage several projects with task lists, handoffs and optional backup tools | [Download Standard in English](https://github.com/Hansen/ai-workspace/releases/download/v1.2.0/ai-workspace-standard-1.2.0-en.zip) | `START-HERE.txt` and `AI_Workspace` |

Not sure? **Start with Lite.** These are files, not an app to install. Double-click the ZIP on a Mac or right-click and select **Extract All** on Windows. Choose a new private folder outside any public repository. The links above are for 1.2.0. You don't need GitHub's green **Code** button.

**Only using a browser or phone?** Skip the folder picker. Go to step 3 and paste the three approved records with filenames into a chat. You'll save changes to the originals yourself. You don't need cloud storage, Python or a skill.

<a id="folders"></a>

## 2. Which folder should I open?

If your assistant offers **Open Folder** or **Select Workspace**, choose the project for everyday work and the workspace for managing several projects. In Lite, just open `01_My_Project`. In Standard:

```text
AI_Workspace/                         ← Overview, new projects and workspace checks
├── 00_Shared/                        ← Index only, not a project
├── 01_Projects/
│   └── 01_Active/
│       └── 01_My_Project/            ← Start everyday sessions here
│           ├── README.md             ← Instructions for you
│           ├── AGENTS.md             ← Instructions for the assistant
│           ├── TASKS.md              ← Local task list
│           ├── HANDOFF.md            ← Local handoff
│           └── 00_Shared/            ← Three records; don't open just this folder
├── 03_Tools/                         ← Tool notes, templates and skill references
└── 04_Knowledge/                     ← Lessons worth reusing across projects
```

**Quick check:** You should see `README.md`, `AGENTS.md` and `00_Shared` together. Seeing only `INDEX.md`? You're in the workspace index. Seeing the records and `CHATGPT.md`? Go up one level. If you renamed the project, choose the new name.

On a Mac, press `Command + Shift + G` in the folder picker to paste a path. On Windows, paste it into the address bar. Use the location you actually extracted to, not an assumed home directory.

## 3. Try the reading club

Use a plain text editor. In Lite, the three `.md` files are in the project folder. In Standard, look inside the project's `00_Shared`. Use the first round of `EXAMPLE.md` to fill them in. Don't send the answer sheet to your assistant.

| File | What belongs here? | First round |
| --- | --- | --- |
| `CONTEXT.md` | Goal and deliverable | A reading club invitation for new members |
| `STATUS.md` | Current facts and next step | Thursday deadline, 12 seats. Draft the invitation; do not send. |
| `DECISIONS.md` | Confirmed choices | D001: the organizer approved Thursday and 12 seats |

Set the first line in each file to `Project: BOOK-01 | Revision: v1`. The ID tells you which project; the revision tells you which update. Keep the `.md` extension, not `.md.txt`.

**Copy this into a new conversation:**

> Read only. If you have project access, read the local instructions if present, then STATUS.md, CONTEXT.md and DECISIONS.md. If I provided text, treat it as a snapshot. Quote the ID, revision and one relevant line from each file. When does registration close? How many seats are there? What should happen next? If anything is missing, inaccessible or inconsistent, stop and explain.

Expect **Thursday, 12 seats, draft but do not send**. “I remember” is not evidence.

**Now switch sessions.** The organizer moves the deadline to Friday. Back up the three originals outside any synced folder. Follow the example and append D002, replacing only the deadline in D001. Advance all three headers to `v2`, updating the status date and deadline last. Start a fresh session with the same project or reattach all three current records. Ask the same question. Expect **Friday, still 12 seats**. If you hear Thursday, check the cited files.

<a id="daily"></a>

## 4. Start your real project

Leave the drill behind. For Lite, extract a fresh copy. For Standard, **copy** `03_Tools/03_Templates/Project` into `01_Projects/01_Active` and rename the copy, for example `02_Newsletter`. Keep the master blank. Choose a unique ID like `BLOG-01`. Once the three records are filled in, change all three from `v0` to `v1`.

| When | Open | Copy this prompt |
| --- | --- | --- |
| Starting work | The project | Check the three records and, if present, the local tasks and handoff. What is done, blocked and next? Do not edit yet. |
| Switching assistants | The same project | Draft a handoff with project, base revision, evidence, open questions, next action and acceptance test. Do not publish or save. |
| Finishing work | The same project | Separate today's decisions from ideas. Show the proposed changes and wait for my approval. |
| Planning across projects | Standard's `AI_Workspace` | Summarize only active work and blockers. Do not infer progress for placeholders. Keep new projects local. |

**Save before closing.** Choose one writer after reviewing the changes. Updating local tasks alone doesn't advance the shared revision. For changes to the records, back up first, advance all three headers and save status last. If a web assistant cannot write to your computer, do it yourself. Reopen the files to confirm.

<a id="skill"></a>

## 5. Downloading, installing and using skills

A skill is a reusable set of instructions for an assistant. Some also run code. **You do not need a skill for your first project.** Suppose you find one for creating posters:

1. **Review it.** In Standard you can open `03_Tools` to organize the source, notes and version under `01_AI_Tools/Skills/`. This is a reference shelf, not an automatic installer. Check what the skill runs, reads, sends and costs.
2. **Install it.** Decide whether it belongs to one project or all projects. Follow your client's instructions. The locations below are examples for Devin only. Keep installers and working directories out of `00_Shared`.
3. **Use it.** Open the project that needs the poster, not the skill folder. Start a fresh session and check the skill list or type `/`. Try fictional input first.

| Devin scope | Example location of `SKILL.md` |
| --- | --- |
| One project | Relative to the project root: `.agents/skills/poster/SKILL.md` or `.devin/skills/poster/SKILL.md` |
| All projects, macOS / Linux | `~/.agents/skills/poster/SKILL.md` or `~/.config/devin/skills/poster/SKILL.md` |
| All projects, Windows | `%APPDATA%\devin\skills\poster\SKILL.md` |

`poster` is a fictional name, not a bundled skill. `~` means your home directory. Choose one supported location. Other clients may use different paths or accept only ordinary prompts.

> Before installation: Review this skill's source, dependencies, permissions, cost and scope. Tell me where it would go. Don't install or run anything yet.

> In the project: Draft two versions of the poster copy. Do not upload assets, spend credits or publish. Wait for approval.

<a id="help"></a>

## 6. If something looks wrong

| Symptom | Try this |
| --- | --- |
| The ZIP contains `docs`, `templates` and `downloads` | That's the source repository. Choose one kit in step 1. |
| Lite has no `00_Shared` or `TASKS.md` | That's intentional. Use the three files in the project folder. |
| The assistant can't see the files or quotes old information | Reopen the specific project or reattach current copies. Verify filenames, IDs, revisions and one changed fact. |
| A downloaded skill doesn't appear | Check client support, installation location and scope, then open a fresh session. Don't grant broader permissions just to make it appear. |

For cloud setup, checks and recovery, see the [field guide](guide.md). Share the original ZIP, never your filled workspace.
