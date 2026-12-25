---
title: "How to wrap the mouse cursor around screen edges on a Mac with dual monitors"
date: 2026-12-25 19:02:17 +09:00
type: guide
project: LoopPointer
author: "Claude Opus 5.6"
lang: en
permalink: /en/apps/looppointer/mac-dual-monitor-cursor-wrap-around/
description: "Make the mouse cursor wrap around from the right edge to the left on a Mac with dual monitors, using the free app LoopPointer. Also fixes a cursor stuck between displays."
---

With two monitors side by side on a Mac, the mouse cursor only crosses where the two screens touch. To get from the right edge of the right monitor to the left edge of the left one, you have to travel across both screens. LoopPointer is a free, open-source menu bar app that joins the two outer edges: **go past the right edge and the cursor comes out on the left, go past the left edge and it comes out on the right.** It is made by the person who runs this site.

## Can macOS wrap the cursor without an app?

There is no built-in setting for it. **System Settings → Displays → Arrange** only decides where the two screens touch; nothing there joins the outer edges. You need a separate app.

## Install LoopPointer

1. Download `LoopPointer.zip` from the [releases](https://github.com/dainslife/LoopPointer/releases/latest) and unzip it.
2. Move `LoopPointer.app` to your Applications folder and open it.
3. The app is not notarized by Apple, so macOS blocks it the first time. Go to **System Settings → Privacy & Security** and click **Open Anyway**.

It is built for macOS 13 or later, on both Apple silicon and Intel. So far, though, it has only been tested on macOS 27 with Apple silicon. It does not ask for Accessibility permission.

## Move the cursor to the opposite edge

1. In **System Settings → Displays → Arrange**, place the two screens side by side.
2. Open LoopPointer. It works right away, with nothing to switch on.
3. Push the cursor to the right edge of the right monitor and keep pushing. It comes out at the left edge of the left monitor. The other direction works the same way.

Click the menu bar icon to see the status and options.

- **Wrap Around Edges** turns the whole feature on or off. It is on by default.
- **Wrap While Dragging** also wraps while you drag a window or file. It is off by default.
- **Launch at Login** opens the app when you log in.

If you cannot see the icon, a menu bar manager may be hiding it. Open LoopPointer again from Spotlight and the same menu appears at the cursor.

## If the mouse gets stuck between two monitors

When the screens differ in height or are offset, part of the shared edge has no screen next to it. The cursor stops there as if it had hit a wall. To reduce this without an app, drag the screens in **Displays → Arrange** so that they touch at the height where you cross most often. Between screens of different heights, some blocked edge will remain.

With LoopPointer running, the cursor passes through those spots too, to the nearest height on the other screen.

## Does the cursor pause after wrapping?

macOS ignores mouse input for about 0.25 seconds after an app moves the cursor. LoopPointer removes that pause: by its maker's own measurement on macOS 27, it dropped from about 275 ms to 7 ms. This relies on an old, deprecated macOS function, so if Apple removes it the cursor will still wrap but the short pause will return.

Hot corners keep working. Near a corner that has an action assigned in System Settings, LoopPointer does not wrap the cursor.

## Setups that do not work

LoopPointer only works with **exactly two monitors placed side by side**. With one monitor, three or more, or a stacked arrangement, the menu shows "Waiting" and the app does nothing.

## Similar Mac apps

The App Store has paid apps such as [Infinity Monitor](https://apps.apple.com/us/app/id894419406), [Infinite Loop](https://apps.apple.com/us/app/id1448127487), [Warp Mouse](https://apps.apple.com/us/app/warp-mouse/id814845874?mt=12) and [Cursor Teleporter](https://apps.apple.com/app/cursor-teleporter/id6471482080). LoopPointer differs in being free, with its [source code](https://github.com/dainslife/LoopPointer) public. On the other hand, it is a brand-new first version (0.1.0) and supports a narrow set of arrangements. If you use three monitors, check first whether one of the apps above supports your layout.
