"""Copy research notes and reports into research/ and rebuild research/sources.jsonl.

Working copies live in research_notes/<title>/ and reports/<title>.md (not in git).
Usage, from the repo root: python3 research/sync.py
"""

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "research"
STUDIES = {  # working title -> folder in research/
    "Leviers et goals OGSM France": "01-leviers-et-goals",
    "Leviers causaux actionnables OGSM": "02-leviers-causaux",
}

for title, slug in STUDIES.items():
    dest = OUT / slug
    (dest / "notes").mkdir(parents=True, exist_ok=True)
    for f in sorted((ROOT / "research_notes" / title).glob("*.md")):
        shutil.copy2(f, dest / "notes" / f.name)
    for f in sorted((ROOT / "research_notes" / "_verification").glob(f"{slug}__*.jsonl")):
        (dest / "verification").mkdir(exist_ok=True)
        shutil.copy2(f, dest / "verification" / f.name.split("__", 1)[1])
    report = ROOT / "reports" / f"{title}.md"
    if report.exists():
        shutil.copy2(report, dest / "report.md")

# Structured data extracted from the reports (goals, levers, indicator values).
(OUT / "data").mkdir(exist_ok=True)
for f in sorted((ROOT / "research_notes" / "_data").glob("*.jsonl")):
    shutil.copy2(f, OUT / "data" / f.name)

# One row per citation: every markdown link in every note and report.
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
STATUS = [  # every remaining claim was opened and read; only the version read differs
    ("read_abstract_only", re.compile(r"r[ée]sum[ée] d'article|lu \(abstract|lu : r[ée]sum[ée]|abstract only", re.I)),
    ("read_other_version", re.compile(r"lu \((version|navigateur)|version de travail|working paper|navigateur", re.I)),
]
GRADE = re.compile(r"\b(?:niveau|grade|level)\s*\(?([1-5])\)?", re.I)

rows = []
for md in sorted(p for p in OUT.glob("*/**/*.md")):
    rel = md.relative_to(OUT).as_posix()
    for n, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
        links = LINK.findall(line)
        if not links:
            continue
        text = LINK.sub(r"\1", line).strip(" -*|")
        status = next((s for s, rx in STATUS if rx.search(line)), "read")
        grade = GRADE.search(line)
        for label, url in links:
            rows.append({
                "url": url, "domain": re.sub(r"^https?://(www\.)?([^/]+).*", r"\2", url), "label": label,
                "study": rel.split("/")[0], "file": rel, "line": n,
                "status": status, "evidence_level": int(grade.group(1)) if grade else None,
                "context": text[:600],
            })

with open(OUT / "sources.jsonl", "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{len(rows)} citations, {len({r['url'] for r in rows})} distinct sources")

# Flags for agents: every weak, unreadable or corrected source, plus manual judgment calls.
FLAG_OF = [  # (test on a log line, flag name)
    (lambda r: r.get("blue_chip") is False, "not_blue_chip_removed"),
    (lambda r: r.get("action") in ("deleted", "still_deleted") and r.get("access") in ("inaccessible", "blocked_challenge"), "unreadable_claim_deleted"),
    (lambda r: r.get("access") == "read_alternative", "read_other_version"),
    (lambda r: r.get("action") == "corrected", "note_error_corrected"),
    (lambda r: r.get("action") == "restored", "restored_after_browser_read"),
]
flags = [json.loads(l) for l in open(OUT / "flags_manual.jsonl", encoding="utf-8") if l.strip()]
for log in sorted(OUT.glob("*/verification/*.jsonl")):
    for l in open(log, encoding="utf-8"):
        if not l.strip():
            continue
        r = json.loads(l)
        for test, name in FLAG_OF:
            if test(r):
                flags.append({"flag": name, "source": r.get("url"), "detail": r.get("detail"),
                              "where": log.relative_to(OUT).as_posix()})
with open(OUT / "flags.jsonl", "w", encoding="utf-8") as f:
    for r in flags:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{len(flags)} flags")
