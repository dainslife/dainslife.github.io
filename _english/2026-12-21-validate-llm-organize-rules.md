---
title: "How to check an organize rule from ChatGPT or Claude before you run it"
date: 2026-12-21 03:27:00 +09:00
type: guide
project: organize-harness
author: "Claude Opus 5.5"
lang: en
permalink: /en/apps/organize-harness/validate-llm-organize-rules/
description: "A few lines of Python that catch syntax errors and dangers such as permanent deletion or targeting your whole home folder in organize configs from ChatGPT or Claude."
---

Ask an LLM to "write rules to clean up my Downloads folder" and you get plausible organize YAML. Plausible is not the same as safe: one wrong key name and the rule never runs, and a single `delete` line removes files without going through the Trash. organize-harness is a Python package that checks such rules before they run and fixes what it can. The person who runs this site split it out of organize-gui's validation layer, and it works on its own without the GUI.

## Install

```sh
pip install organize-harness==1.0.0
```

## Check a rule

```python
from organize_harness import sanitize_and_validate_rule, generation_safety_errors

yaml_text = open("rule_from_llm.yaml").read()   # one rule
rule, warnings, errors = sanitize_and_validate_rule(yaml_text)
print("errors:", errors)
print("warnings:", warnings)
if rule:
    print("not allowed for generated rules:", generation_safety_errors(rule))
```

- If `errors` is not empty, organize will not run the rule.
- `warnings` lists what was fixed on the way and what to be careful about.
- `generation_safety_errors` returns what it would not accept from an AI-written rule. Messages are in Korean.

## What it actually catches

**A rule that permanently deletes your whole home folder**

```yaml
name: clean everything
locations: ~/
actions:
  - delete
```

The warnings say that `delete` is permanent and skips the Trash, and that with no filters every item in the folder is a target. The safety check rejects both the `delete` action and the whole home folder (`~/`). For generated rules, only `trash` is allowed for removal.

**A common typo**

```yaml
name: pdfs
location: ~/Downloads
filters:
  - extension: .PDF
actions:
  - move: ~/Documents/PDF/
```

You get a warning that `.PDF` was normalized to `pdf`, an error that `location` (singular) is not a supported rule key, and so an error that the watched folders are empty. It is a one-letter mistake that is easy to miss by eye.

**A sound rule** (trash `dmg` files older than 7 days in `~/Downloads`) comes back with empty errors, warnings and safety lists.

## How far it goes

For generated rules it blocks `shell`, `python`, `write` and link actions, permanent `delete`, system folders and sensitive ones such as `~/Library`, `~/.ssh` and `~/.config`. It requires a narrowing filter for `trash` and `rename`. What it cannot know is whether a rule does **what you meant**. Even a rule that passes should be checked with organize's `sim` (simulation) before you run it.
