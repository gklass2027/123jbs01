import json, subprocess, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXE = "C:/Users/User/.unsloth/studio/bin/unsloth.exe"
Q = [r["question"] for r in (json.loads(l) for l in open(os.path.join(ROOT, "data", "quiz_eval.jsonl"), encoding="utf-8"))]
MODELS = {"base": "Qwen/Qwen3-0.6B", "adapter": os.path.join(ROOT, "out", "merged")}
SEP = "=" * 70
SUF = os.environ.get("EVAL_SUFFIX", "")
SYS = os.environ.get("EVAL_SYS", "")
for name, model in MODELS.items():
    out = os.path.join(ROOT, "logs", "eval_%s%s.txt" % (name, SUF))
    with open(out, "w", encoding="utf-8") as f:
        for i, q in enumerate(Q, 1):
            t = time.time()
            cmd = [EXE, "inference", "--no-server", "--max-new-tokens", "220"]
            if SYS:
                cmd += ["--system-prompt", SYS]
            cmd += [model, q]
            p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
            block = "### Q%d: %s\n--- stdout ---\n%s\n--- stderr(tail) ---\n%s\n%s\n" % (i, q, p.stdout, p.stderr[-400:], SEP)
            f.write(block)
            f.flush()
            print("%s Q%d done in %.1fs rc=%d" % (name, i, time.time() - t, p.returncode), flush=True)
print("EVAL DONE")
