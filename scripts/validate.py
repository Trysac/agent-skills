#!/usr/bin/env python3
"""Validate the marketplace: JSON schema basics, plugin directories and SKILL.md frontmatter.

Standard library only. Run from anywhere: python3 scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
RESERVED = {"agent-skills", "claude-code-marketplace", "claude-code-plugins", "claude-plugins-official",
            "anthropic-marketplace", "anthropic-plugins", "anthropic-agent-skills"}
errors = []


def err(msg):
    errors.append(msg)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        err(f"{path.relative_to(ROOT)}: file not found")
    except json.JSONDecodeError as e:
        err(f"{path.relative_to(ROOT)}: invalid JSON: {e}")
    return None


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None
    out = {}
    for key in ("name", "description"):
        km = re.search(rf"^{key}:[ \t]*(.*)$", m.group(1), re.M)
        out[key] = km.group(1).strip().strip("\"'") if km else ""
    return out


def main():
    mp = ROOT / ".claude-plugin" / "marketplace.json"
    mk = load_json(mp)
    if not isinstance(mk, dict):
        return report()
    name = mk.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name):
        err("marketplace.name missing or invalid")
    elif name in RESERVED:
        err(f"marketplace.name {name!r} is reserved")
    owner = mk.get("owner")
    if not isinstance(owner, dict) or not owner.get("name"):
        err("marketplace.owner.name is required")
    plugins = mk.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        err("marketplace.plugins must be a non-empty array")
        return report()

    seen = set()
    for i, e in enumerate(plugins):
        pn = e.get("name") if isinstance(e, dict) else None
        where = f"plugins[{i}] ({pn})"
        if not isinstance(e, dict) or not isinstance(pn, str) or not NAME_RE.match(pn):
            err(f"{where}: name missing or invalid")
            continue
        if pn in seen:
            err(f"{where}: duplicate name")
        seen.add(pn)
        src = e.get("source")
        if not isinstance(src, str) or not src.startswith("./") or ".." in src:
            err(f"{where}: source must be a relative path starting with ./ and without ..")
            continue
        pdir = (ROOT / src).resolve()
        if not pdir.is_dir() or ROOT not in pdir.parents:
            err(f"{where}: source directory {src} does not exist inside the repo")
            continue
        if not e.get("description"):
            err(f"{where}: description missing")
        pj = load_json(pdir / ".claude-plugin" / "plugin.json")
        if isinstance(pj, dict):
            if pj.get("name") != pn:
                err(f"{where}: plugin.json name {pj.get('name')!r} differs from the entry name")
            for k in ("description", "version", "license", "homepage", "keywords"):
                if not pj.get(k):
                    err(f"{where}: plugin.json missing {k}")
            if not isinstance(pj.get("author"), dict) or not pj["author"].get("name"):
                err(f"{where}: plugin.json author.name missing")
        skills = sorted((pdir / "skills").glob("*/SKILL.md"))
        if not skills:
            err(f"{where}: no skills/<name>/SKILL.md found")
        for sm in skills:
            rel = sm.relative_to(ROOT)
            fm = frontmatter(sm)
            if fm is None:
                err(f"{rel}: missing YAML frontmatter")
                continue
            if not fm["name"]:
                err(f"{rel}: frontmatter name missing")
            elif fm["name"] != sm.parent.name:
                err(f"{rel}: frontmatter name {fm['name']!r} differs from folder {sm.parent.name!r}")
            if not fm["description"]:
                err(f"{rel}: frontmatter description missing")

    listed = {Path(e["source"]).name for e in plugins if isinstance(e, dict) and isinstance(e.get("source"), str)}
    for d in sorted((ROOT / "plugins").iterdir()):
        if d.is_dir() and d.name not in listed:
            err(f"plugins/{d.name}: not listed in marketplace.json")
    report(len(plugins))


def report(n=0):
    if errors:
        for m in errors:
            print("ERROR:", m)
        print(f"FAILED: {len(errors)} error(s)")
        sys.exit(1)
    print(f"OK: {n} plugins validated")


if __name__ == "__main__":
    main()
