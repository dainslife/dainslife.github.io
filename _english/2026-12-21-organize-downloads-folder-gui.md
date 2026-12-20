---
title: "A Hazel alternative for Mac: automate file cleanup with organize, a GUI and AI"
date: 2026-12-21 03:26:00 +09:00
type: guide
project: organize-gui
author: "Claude Opus 5.5"
lang: en
permalink: /en/apps/organize-gui/organize-downloads-folder-gui/
description: "Mac file automation such as cleaning the Downloads folder or renaming files from their contents, built from one sentence without YAML and run automatically. Free and open source."
---

[organize](https://github.com/tfeldmann/organize) is an open-source command-line tool: write a rule such as "trash .dmg files in Downloads older than 7 days" in `config.yaml` and it carries it out. It is powerful, but you have to learn the YAML syntax, and running it automatically means dealing with cron or launchd yourself. organize-gui is an unofficial companion app that puts both of those in one window; it is made by the person who runs this site. The engine that actually moves files is still organize.

## 1. Install

With Homebrew it is one line. The organize engine (3.4.0) is installed into the app's own environment, so there is no separate `pip` step.

```sh
brew install dainslife/tap/organize-gui
organize-gui
```

On an Apple Silicon Mac you can also take the DMG from the [releases](https://github.com/dainslife/organize-gui/releases) and drag `Organize GUI.app` into Applications. The app is not notarized; if the first launch is blocked, choose "Open Anyway" in **System Settings → Privacy & Security**.

## 2. Write a rule as a sentence: AI generation is the easy way

The easiest way to build a rule is to describe what you want in a sentence and let an AI write it.

1. Press the **LLM: …** button at the right of the **Natural Language Rule** bar and enter a provider, model and API Key. Google Gemini, OpenAI, Anthropic Claude, OpenRouter, OpenCode Go, local Ollama and OpenAI-compatible endpoints are available. Models running on your own machine, such as Ollama, need no key.
2. Switch the mode to **LLM (With Harness)**, type your sentence and press **Generate**.

This pays off for jobs that are tedious to write in YAML. In its author's own use, it handles requests like "rename files based on what the document says" well. That kind of job becomes a rule that pulls a value out of the PDF text with a regular expression and puts it in the name, shaped like this:

```yaml
locations: ~/Downloads
filters:
  - extension: pdf
  - filecontent: 'Invoice No\.?\s*(?P<no>[A-Z0-9-]+)'
actions:
  - rename: "invoice_{filecontent.no}{path.suffix}"
```

Before an AI-written rule reaches the editor, [organize-harness](/en/apps/organize-harness/) fixes its syntax and runs safety checks. Permanent deletion, shell or Python execution and targets such as your whole home folder are blocked at this step. Your sentence goes straight to the LLM server you chose, so keep sensitive paths and names out of it.

**To work without an API key**, leave the mode on **Local Parser (Instant)**. It runs offline and turns a simple sentence such as `Trash dmg files older than 7 days in Downloads` into:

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

The local parser is for simple sentences. Sentences with two folders ("move X from folder A to folder B") can put B among the watched `locations` or pick a different destination, so **always check the locations and destination** in the editor. To build a rule by hand, use **+ New Rule** and **+ Choose Folder…**.

## 3. Check → Simulate → Run

1. **Check**: confirms organize can read the config.
2. **Simulate**: prints what would go where without touching any file. If unexpected files show up, narrow the filters.
3. **Run**: only once the simulation looks right. **■ Stop** (`⌘.`) halts a run in progress.

Every save (`⌘S`) keeps the previous file as `config.yaml.bak`.

## 4. Run it whenever files arrive

The **Auto-Run: OFF** button at the top opens the schedule window. For a Downloads folder, **Watch Folders (WatchPaths)** fits best: fill the list with **Import from Rules** and press **Apply (Enable)**. Daily, weekly and every-N-minutes modes are also available.

It registers with macOS launchd, so it keeps working after you quit the app. The file it creates is `~/Library/LaunchAgents/dev.organizegui.organize.plist`, and runs are logged to `~/Library/Logs/organize-gui-schedule.log`. To stop it, press **Disable Auto-Run** in the same window.

Run one more simulation before you enable auto-run. A wrong rule will move files while nobody is watching.

## Can it replace Hazel?

The best-known app for this kind of automation on the Mac is Hazel, a paid app from Noodlesoft. For watching folders and moving, renaming or trashing files by rule, organize-gui can replace it to a fair degree. The differences are that it is free and open source, that rules are a text file (`config.yaml`) that is easy to back up or move to another Mac, and that you can ask an AI for a rule in plain words.

On the other hand, the interface is not as polished as Hazel's, and it can only do what its engine, organize, supports in filters and actions.
