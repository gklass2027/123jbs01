#!/usr/bin/env python3
"""eval_quiz.py — base vs adapter على أسئلة الاختبار المحفوظة (quiz_eval.jsonl).

يستدعي unsloth inference لكل سؤال مرتين (base ثم المزج/adapter) ويحفظ المخرجات
في out/eval_report.md مع درجة مطابقة مفاتيح الإجابة.
"""
import json, subprocess, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SANDBOX = os.path.dirname(HERE)
UNSL = "C:/Users/User/.unsloth/studio/bin/unsloth.exe"
QUIZ = os.path.join(SANDBOX, "data", "quiz_eval.jsonl")

def run_inference(model, prompt):
    r = subprocess.run([UNSL, "inference", model, prompt],
                       capture_output=True, text=True, timeout=600)
    out = r.stdout + r.stderr
    # التقط السطر الأخير الطويل كإجابة النموذج
    lines = [l for l in out.splitlines() if len(l.strip()) > 20]
    return lines[-1] if lines else "<no output>"

def keys_of(ans):
    ks = ["Lockdown", "JIT", "طيران", "DFU", "beacon", "manifest", "proxy", "مشفرة",
          "DNS", "فصل", "قيمة", "سطح", "PAC", "sandbox", "keychain", "serial"]
    return [k for k in ks if k in ans]

quiz = [json.loads(l) for l in open(QUIZ, encoding="utf-8")]
BASE = sys.argv[1] if len(sys.argv) > 1 else "Qwen/Qwen3-0.6B"
ADAPT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(SANDBOX, "out")

rep = ["# Quiz eval: base vs trained", f"- base: {BASE}", f"- trained: {ADAPT}", ""]
scores = {"base": 0, "trained": 0}
for row in quiz:
    q = row["question"]
    gold = row["answer"]
    for tag, model in (("base", BASE), ("trained", ADAPT)):
        out = run_inference(model, q)
        hit = len(keys_of(gold) and set(keys_of(gold)) & set(keys_of(out)))
        gold_keys = keys_of(gold)
        got = set(keys_of(out))
        hitk = sum(1 for k in gold_keys if k in got)
        scores[tag] += 1 if hitk >= max(1, len(gold_keys)//2) else 0
        rep.append(f"## [{tag}] {q}\nGOLD: {gold[:200]}\nGOT: {out[:300]}\nmatch {hitk}/{len(gold_keys)}\n")
rep.append(f"\n- base score: {scores['base']}/12\n- trained score: {scores['trained']}/12\n")
open(os.path.join(SANDBOX, "out", "eval_report.md"), "w", encoding="utf-8").write("\n".join(rep))
print("eval done:", scores)
