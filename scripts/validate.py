#!/usr/bin/env python3
"""Check data/*.json before building: required fields, URLs, duplicates, skills on disk."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = lambda n: json.loads((ROOT / "data" / n).read_text())
errors = []
URL = re.compile(r"^https://\S+$")
BANNED = re.compile(r"guaranteed (profit|return)|signal group|100x your|get rich", re.I)

directory = D("directory.json")
for s in directory:
    for g in s["groups"]:
        if not g.get("why"):
            errors.append(f"{s['page']} / {g['title']}: missing 'why'")
        seen = set()
        for r in g["rows"] + g["more"]:
            where = f"{s['page']} / {r.get('name')}"
            if not r.get("name"):
                errors.append(f"{where}: missing name")
            if not URL.match(r.get("link", "")):
                errors.append(f"{where}: bad link {r.get('link')!r}")
            if r["link"] in seen:
                errors.append(f"{where}: duplicate link in group")
            seen.add(r["link"])
            if BANNED.search(r.get("desc", "")):
                errors.append(f"{where}: description looks like a scam or hype")
            if r.get("activity") not in ("", "active", "<1y", "stale"):
                errors.append(f"{where}: unknown activity {r['activity']!r}")

for x in D("services.json"):
    if not URL.match(x["link"]) or not x["free"]:
        errors.append(f"services / {x['name']}: needs an https link and a free note")
for q in D("quick-connect.json"):
    if not q["snippet"]:
        errors.append(f"quick-connect / {q['name']}: empty snippet")
fx = D("from-x.json")
for p in fx["posts"]:
    if not p["link"].startswith("https://x.com/"):
        errors.append(f"from-x: bad link {p['link']}")

skills = D("skills.json")
for s in skills:
    f = ROOT / "skills" / s["name"] / "SKILL.md"
    if not f.exists():
        errors.append(f"skill {s['name']}: SKILL.md missing")
    elif not f.read_text().startswith(f"---\nname: {s['name']}\n"):
        errors.append(f"skill {s['name']}: frontmatter name mismatch")
EFFORTS = {"low", "medium", "high", "xhigh", "max"}
for s in skills:
    if not set(re.split(r"[/ ,]+", s["effort"])) <= EFFORTS:
        errors.append(f"skill {s['name']}: effort {s['effort']!r}")

ids = set()
for p in D("prompts.json"):
    if p["id"] in ids:
        errors.append(f"prompt {p['id']}: duplicate id")
    ids.add(p["id"])
    if not p["text"].strip() or not p["title"].strip():
        errors.append(f"prompt {p['id']}: empty")
    if not set(re.split(r"[/ ,]+", p["effort"])) <= EFFORTS:
        errors.append(f"prompt {p['id']}: effort {p['effort']!r}")

if errors:
    print(*errors, sep="\n")
    sys.exit(f"{len(errors)} problem(s)")
n = sum(len(g["rows"]) + len(g["more"]) for s in directory for g in s["groups"])
print(f"OK: {n} directory rows, {len(skills)} skills, {len(ids)} prompts")
