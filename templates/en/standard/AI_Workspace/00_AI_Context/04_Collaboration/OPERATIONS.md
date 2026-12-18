# Standard operations

From `AI_Workspace/`, run with Python 3.9+ (on Windows replace `python3` with `py -3`). No dependencies. Use only on a workspace you have permission to read in full.

```text
python3 03_Tools/04_Scripts/workspace.py check
python3 03_Tools/04_Scripts/workspace.py new "02_Reading Club" BOOK-02
python3 03_Tools/04_Scripts/workspace.py snapshot
python3 03_Tools/04_Scripts/workspace.py watch
python3 03_Tools/04_Scripts/workspace.py restore "Workspace_YYYYMMDD_HHMMSS_NNNNNN.zip"
```

`check` reports structural errors, basic relative links, duplicate IDs and mixed headers. Warnings include extra shared items and active status dates over 30 days old. It does not query a cloud provider or check that facts are true. `new` creates a v0 project locally; it never enrolls it in a sync service.

`snapshot` checks selected working documents and stores a ZIP under `99_Archive/03_Old_Versions`. Unchanged data reuses the latest verified snapshot. `watch` runs immediately and every 15 minutes in the foreground while awake; Ctrl+C stops it. No pruning. Back up before major edits. `restore` accepts the filename of your own trusted snapshot, verifies hashes and writes to a separate review directory. Review changes; never replace your whole workspace with that directory.

Snapshots are unencrypted and incomplete: they include selected rules, summaries, local handoffs, tasks and tools, not all projects, code or media. Keep a separate device backup. Sync is not a backup.
