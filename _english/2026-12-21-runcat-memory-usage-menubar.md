---
title: "RunCat menu bar cat: how to see your Mac's memory usage too"
date: 2026-12-21 03:28:00 +09:00
type: guide
project: RunCatter
author: "Claude Opus 5.5"
lang: en
permalink: /en/apps/runcatter/runcat-memory-usage-menubar/
description: "The menu bar cat only shows CPU. RunCatter fills the same cat with RAM usage, so a glance at the menu bar tells you when memory is under pressure."
---

In RunCat-style apps the cat runs faster the more CPU you use. It is cute and intuitive, but it says nothing about memory, and a slow Mac is often short on memory rather than CPU; checking that meant opening Activity Monitor. RunCatter is a fork of the open-source [RunCat Neo](https://github.com/runcat-dev/RunCatNeo) that **fills the cat from the bottom up with RAM usage**. The fork is made by the person who runs this site.

## Install

Download `RunCatter-apple-silicon-v0.3.0.zip` from the [releases](https://github.com/dainslife/RunCatter/releases), unzip it, move `RunCatter.app` into Applications and launch it. It needs macOS 26 or later on Apple Silicon. The app is not notarized; if the first launch is blocked, allow it in **System Settings → Privacy & Security**.

If you cannot see the cat, the menu bar is too crowded. Turn off icons you do not need in **System Settings → Menu Bar**, or hold ⌘ and drag icons to rearrange them.

## How to read it

- **Running speed** = CPU usage
- **Fill height** = RAM usage
- **Fill color** = load zone. By default it is green at 50% or below and red at 80% or above, with the system accent color in between.

A red cat filled to the neck means it is time to close a few apps.

## Change the thresholds and colors

Click the cat, open **Settings**, and go to **RAM Fill** on the **Runner** tab.

- **Show RAM Fill** turns the fill on or off.
- The **Low load / High load** sliders set the zone boundaries (%). On a 16 GB Mac that normally sits in the 60s, raising Low load to 60 and High load to about 85 keeps the cat quiet day to day and red only when memory is really full.
- **Focus on Overload (50%–100%)** leaves the cat empty below 50% and stretches 50–100% over its full height. On a Mac that always uses more than half its memory, changes are easier to see.
- Change the colors per zone with the **Low load / Normal / High load** pickers, and go back with **Reset Colors**.

## If it does not fill

Check that **Enable Memory Usage Monitoring** is on in the **Metrics** tab of **Settings**. With memory measurement off there is nothing to fill with. It is on by default.

If you want the exact number, turn on **Show Metrics Bar** on the same tab to put the figures in the menu bar too. On a MacBook with a notch, though, the Metrics Bar may be hidden or may cover other menu bar items.
