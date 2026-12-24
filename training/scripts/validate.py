#!/usr/bin/env python3
"""validate.py - فحص أمان وجودة البيانات قبل التدريب (isolé, بلا شبكة)."""
import json, re, hashlib, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA, RPT = ROOT / "data", ROOT / "reports"
RPT.mkdir(exist_ok=True)
AR = re.compile(r"[\u0600-\u06FF]")
PII_PATTERNS = {
    "serial": r"F7QX[0-9A-Z]{6,}",
    "geo": r"3[01]\.\d{4,}",
    "host": r"Target-iPhone[\w.-]*",
    "battery": r"\b9[0-9]%%\b|\bبطارية \d+",
}

lines = (DATA / "ios_defense_sft.jsonl").read_text(encoding="utf-8").strip().split("\n")
rows = [json.loads(l) for l in lines]
errs, warns = [], []

seen = set()
for i, r in enumerate(rows):
    m = r.get("messages")
    if not isinstance(m, list) or len(m) != 3:
        errs.append(f"row{i}: bad messages len"); continue
    roles = [x["role"] for x in m]
    if roles != ["system", "user", "assistant"]:
        errs.append(f"row{i}: roles {roles}")
    for x in m:
        c = x["content"]
        if not c.strip(): errs.append(f"row{i}: empty {x['role']}")
        if not AR.search(c): warns.append(f"row{i}: no arabic in {x['role']}")
    q = m[1]["content"]
    if q in seen: errs.append(f"row{i}: dup question")
    seen.add(q)

qrows = [json.loads(l) for l in (DATA / "quiz_eval.jsonl").read_text(encoding="utf-8").strip().split("\n")]
eqseen = {r["question"] for r in qrows}
overlap = eqseen & seen
if overlap: errs.append(f"eval/train overlap: {overlap}")

lens = [len(r["messages"][2]["content"]) for r in rows]
topics = collections.Counter(r["topic"] for r in rows)

pii = collections.Counter()
blob = (DATA / "ios_defense_sft.jsonl").read_text(encoding="utf-8")
for name, pat in PII_PATTERNS.items():
    pii[name] = len(re.findall(pat, blob))

sha = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in [DATA / "ios_defense_sft.jsonl", DATA / "quiz_eval.jsonl", ROOT / "knowledge" / "ios-defense-brain.json"]}

rep = [
 "# Validation Report - iOS Defense SFT (isolated sandbox)",
 f"- train rows: {len(rows)} | eval rows: {len(qrows)} | overlap: {len(overlap)}",
 f"- errors: {len(errs)} | warnings: {len(warns)}",
 f"- assistant answer length: min {min(lens)} / med {sorted(lens)[len(lens)//2]} / max {max(lens)}",
 f"- topics: {dict(topics)}",
 f"- PII inventory (kept as session facts): {dict(pii)}",
 "- sha256:",
 *[f"  {k}: {v}" for k, v in sha.items()],
]
if errs: rep += ["## Errors", *[f"- {e}" for e in errs]]
if warns: rep += ["## Warnings", *[f"- {w}" for w in warns]]
(RPT / "validation_report.md").write_text("\n".join(rep), encoding="utf-8")
(RPT / "sha256sums.txt").write_text("\n".join(f"{v}  {k}" for k, v in sha.items()), encoding="utf-8")
print("\n".join(rep[:7]))
print("OK" if not errs else "FAIL")
