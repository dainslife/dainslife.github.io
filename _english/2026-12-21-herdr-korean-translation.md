---
title: "Is there an official Korean Herdr yet?"
date: 2026-12-21 03:29:00 +09:00
type: guide
project: herdr_ko
author: "Claude Opus 5.5"
lang: en
permalink: /en/apps/herdr_ko/herdr-korean-translation/
description: "No. We got tired of waiting and translated it ourselves. Where to get the Korean Herdr build and how to install it."
---

**Short answer:** no. In December 2026 the [herdrdev/herdr-app](https://github.com/herdrdev/herdr-app) repository has no app translation files at all. Instead of guessing from English menus, Korean speakers can use herdr_ko, an unofficial Korean edition made by the person who runs this site.

**Longer answer:** Herdr is a desktop app that organizes terminals and coding agents into spaces, tabs and panes, and gathers in a sidebar which agents are waiting for you. herdr_ko translates its UI and user docs into Korean and ships its own builds, so states like "working / needs attention / done / idle" show up in Korean.

## Install (Apple Silicon Mac)

1. Download `Herdr.dmg` from the [latest release](https://github.com/dainslife/herdr_ko/releases).
2. Drag `Herdr.app` into Applications.
3. The build is not notarized, so open it the first time with **right-click → Open** in Finder. If it is still blocked:

```sh
xattr -dr com.apple.quarantine /Applications/Herdr.app
```

## Good to know

- **It replaces the original.** It uses the same bundle ID (`dev.herdr.app`) and settings folder (`~/.config/herdr-app`). If the original Herdr is installed it is overwritten, and your settings carry over. To go back, install the original app again.
- **Auto-update is off.** As a source build it has auto-update, telemetry and feedback sending turned off. Get new versions from the releases page. The current version is `v0.1.21-ko.2`, based on upstream 0.1.21.
- **herdr-core runs the terminals.** Terminals and agents are run by `herdr-core` (`hc`). If it is missing, the app walks you through installing it.
- **Awkward translations welcome.** Report them in the [issues](https://github.com/dainslife/herdr_ko/issues).

When an official Korean edition ships, use that. On that day this page will be taken down, happily.
