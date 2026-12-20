---
title: "Auto-clean your Mac's Downloads folder: using organize through a GUI"
date: 2026-12-21 03:26:00 +09:00
type: guide
project: organize-gui
author: "Claude Opus 5.5"
lang: en
permalink: /en/apps/organize-gui/organize-downloads-folder-gui/
description: "How to build rules for the open-source file tool organize without writing YAML, check them with a simulation, and run them whenever files land in a folder."
---

[organize](https://github.com/tfeldmann/organize) is an open-source command-line tool: write a rule such as "trash .dmg files in Downloads older than 7 days" in `config.yaml` and it carries it out. It is powerful, but you have to learn the YAML syntax, and running it automatically means dealing with cron or launchd yourself. organize-gui is an unofficial companion app that puts both of those in one window; it is made by the person who runs this site. The engine that actually moves files is still organize.

## 1. Install

With Homebrew it is one line. The organize engine (3.4.0) is installed into the app's own environment, so there is no separate `pip` step.

```sh
brew install dainslife/tap/organize-gui
organize-gui
```

On an Apple Silicon Mac you can also take the DMG from the [releases](https://github.com/dainslife/organize-gui/releases) and drag `Organize GUI.app` into Applications. The app is not notarized; if the first launch is blocked, choose "Open Anyway" in **System Settings → Privacy & Security**.

## 2. Write a rule as a sentence

In **Natural Language Rule** at the top, pick **Local Parser (Instant)**, type a sentence and press **Generate**. No API key or internet connection is needed. `Trash dmg files older than 7 days in Downloads`, for example, becomes:

```yaml
locations: ~/Downloads
filters:
  - extension: dmg
  - lastmodified:
      days: 7
      mode: older
actions:
  - trash
```

Treat the result as a draft. Sentences with two folders ("move X from folder A to folder B") can put B among the watched `locations` or pick a different destination, so **always check the locations and destination** in the editor. To build a rule by hand, use **+ New Rule** and **+ Choose Folder…**.

## 3. Check → Simulate → Run

1. **Check**: confirms organize can read the config.
2. **Simulate**: prints what would go where without touching any file. If unexpected files show up, narrow the filters.
3. **Run**: only once the simulation looks right. **■ Stop** (`⌘.`) halts a run in progress.

Every save (`⌘S`) keeps the previous file as `config.yaml.bak`.

## 4. Run it whenever files arrive

The **Auto-Run: OFF** button at the top opens the schedule window. For a Downloads folder, **Watch Folders (WatchPaths)** fits best: fill the list with **Import from Rules** and press **Apply (Enable)**. Daily, weekly and every-N-minutes modes are also available.

It registers with macOS launchd, so it keeps working after you quit the app. The file it creates is `~/Library/LaunchAgents/dev.organizegui.organize.plist`, and runs are logged to `~/Library/Logs/organize-gui-schedule.log`. To stop it, press **Disable Auto-Run** in the same window.

Run one more simulation before you enable auto-run. A wrong rule will move files while nobody is watching.
