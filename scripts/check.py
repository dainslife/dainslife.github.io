#!/usr/bin/env python3
"""Publishing contract check for dainslife. Standard library only.

    python3 scripts/check.py           # content rules
    python3 scripts/check.py --site    # also scan the built _site for leaks

Exit 0 = every rule holds. Exit 1 = prints one line per violation.
The rules are the ones in AGENTS.md ("Post contract"); change both together.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = {"ko": "_posts", "en": "_english", "ja": "_japanese"}
TYPES = {"article", "cluster", "digest", "op-ed", "guide"}
NEEDS_DESC = {"article", "cluster", "op-ed", "guide"}
NO_PROMO = {"article", "cluster", "op-ed"}  # owner projects are not promoted in news or editorials
FNAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-(?:\d{4}-)?[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"

errors = []


def err(path, msg):
    errors.append(f"{os.path.relpath(path, ROOT)}: {msg}")


def front_matter(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    fm = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            fm[m.group(1)] = v
    return fm, text[end + 5:]


def yaml_keys(path):
    """Top-level keys of a simple YAML mapping (tags.yml)."""
    keys = set()
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            m = re.match(r"^([a-z0-9-]+):\s*$", line)
            if m:
                keys.add(m.group(1))
    return keys


def project_names():
    names = set()
    p = os.path.join(ROOT, "_data", "make.yml")
    for line in open(p, encoding="utf-8"):
        m = re.match(r"^- name:\s*(\S+)", line)
        if m:
            names.add(m.group(1))
    return names


def expected_permalink(lang, ty, fm, fname):
    pre = "" if lang == "ko" else lang + "/"
    if ty in ("article", "cluster"):
        return rf"^/ai-news/{pre}\d{{4}}-\d{{2}}-\d{{2}}/{SLUG}/$"
    if ty == "digest":
        return rf"^/ai-news/{pre}\d{{4}}-\d{{2}}-\d{{2}}/(\d{{4}}/)?$"
    if ty == "op-ed":
        return rf"^/ai-news/{pre}human-slop/{SLUG}/$"
    if ty == "guide":
        proj = re.escape(fm.get("project", "").lower())
        return rf"^/{pre}apps/{proj}/{SLUG}/$"
    return r"^$"


def main():
    tags = yaml_keys(os.path.join(ROOT, "_data", "tags.yml"))
    projects = project_names()
    seen_links = {}
    by_lang = {}
    for lang, d in DIRS.items():
        folder = os.path.join(ROOT, d)
        by_lang[lang] = {}
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            fm, body = front_matter(path)
            if fm is None:
                err(path, "no front matter")
                continue
            by_lang[lang][name] = fm
            m = FNAME.match(name)
            if not m:
                err(path, "file name must be YYYY-MM-DD-<slug>.md (lowercase, hyphens)")
            ty = fm.get("type", "")
            if ty not in TYPES:
                err(path, f"type must be one of {sorted(TYPES)}, got {ty!r}")
                continue
            if fm.get("lang") != lang:
                err(path, f"lang must be {lang!r} in {d}/")
            for key in ("title", "date"):
                if not fm.get(key):
                    err(path, f"missing {key}")
            if ty in NEEDS_DESC and not fm.get("description"):
                err(path, "missing description (it is the dek and the meta description)")
            date = fm.get("date", "")
            if not re.match(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} \+09:00$", date):
                err(path, "date must look like 2026-12-21 09:00:00 +09:00")
            elif m and date[:10] != m.group(1):
                err(path, f"file date {m.group(1)} != front matter date {date[:10]}")
            link = fm.get("permalink", "")
            if not (ty == "digest" and lang == "ko" and not link):
                if not re.match(expected_permalink(lang, ty, fm, name), link):
                    err(path, f"permalink {link!r} does not fit type {ty} / {lang}")
                if link in seen_links:
                    err(path, f"permalink also used by {seen_links[link]}")
                seen_links[link] = name
            if ty in ("article", "cluster", "guide") and not fm.get("author"):
                err(path, "missing author (the model that wrote it, e.g. \"Claude Opus 5.5\")")
            if ty == "guide" and fm.get("project") not in projects:
                err(path, f"project must be one of {sorted(projects)}")
            if "tags" in fm and fm["tags"]:
                for tg in re.findall(r"[a-z0-9-]+", fm["tags"]):
                    if tg not in tags:
                        err(path, f"unknown tag {tg!r} (add it to _data/*tags.yml and the three tag pages first)")
            if ty in NO_PROMO and projects and re.search(r"(?<![\w-])(" + "|".join(map(re.escape, projects)) + r")(?![\w-])", body):
                err(path, "news and editorials do not promote the owner's projects")
            if fm.get("category") == "human-slop":
                err(path, "category: human-slop is retired; use type: op-ed")

    # every Korean post has both translations, same type and date; no orphans
    ko = by_lang["ko"]
    for lang in ("en", "ja"):
        other = by_lang[lang]
        for name, fm in ko.items():
            if name not in other:
                err(os.path.join(ROOT, DIRS[lang], name), "missing translation")
                continue
            for key in ("type", "date", "project", "author"):
                if fm.get(key) != other[name].get(key):
                    err(os.path.join(ROOT, DIRS[lang], name), f"{key} differs from the Korean original")
        for name in other:
            if name not in ko:
                err(os.path.join(ROOT, DIRS[lang], name), "translation without a Korean original")

    if "--site" in sys.argv:
        site = os.path.join(ROOT, "_site")
        bad = re.compile(r"/Users/|\.config/opencode|ai-news-aa-key|_bin/|topics\.db")
        for base, _, files in os.walk(site):
            for f in files:
                p = os.path.join(base, f)
                if f in ("AGENTS.md", "CLAUDE.md") or "/docs/" in p:
                    err(p, "local-only file in _site")
                if f.endswith((".html", ".xml", ".css", ".txt")):
                    if bad.search(open(p, encoding="utf-8", errors="ignore").read()):
                        err(p, "internal path or secret name in public output")

    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s)" if errors else "check ok")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
