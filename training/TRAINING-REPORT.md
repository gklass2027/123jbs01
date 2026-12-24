# تقرير التدريب المعزول — دفاع iPhone (جلسة 2026-12-24)

## الهدف
تثبيت دروس جلسة الاختراق (سلسلة WebKit 27.2، probe 5/7/8، Lockdown، MDM، ShareSheet، exfil beacon) كمعرفة جديدة داخل نموذج قابل للتحميل، في بيئة معزولة وآمنة.

## العزل
- مجلد مستقل `training-sandbox/` داخل مساحة العمل؛ لا يمس ملفات النظام أو المتصفح.
- التدريب عبر CLI المدمج `studio/bin/unsloth.exe` (torch 2.13.0+cu130) — لا يمس خادم المحادثة (35B) لأن `inference` استُخدم بـ `--no-server`.
- GPU: RTX 5070 Ti (sm120, 16GB) — `unsloth doctor` = OK.
- لا شبكة تدريبية خارجية غير تنزيل وزن Qwen/Qwen3-0.6B من HF.

## البيانات
- `data/ios_defense_sft.jsonl` — 36 زوج سؤال/جواب (messages sharegpt) من قواعد الجلسة المثبتة.
- `data/quiz_eval.jsonl` — 12 سؤال امتحان خارج مجموعة التدريب (تداخل = 0).

## التكوين
QLoRA على Qwen/Qwen3-0.6B: r=16, alpha=32, dropout=0, targets q/k/v/o+gate/up/down, epochs=4, steps=20, batch=1, grad_accum=8, lr=2e-4, max_seq=384, 4bit, seed=3407.

## النتائج
- خسارة التدريب: 4.4573 → 2.0010 (متوسط 2.9523) خلال 20 خطوة / 22,176 token.
- المحفوظات: adapter (40MB) في `out/adapter/` + نسخة مدمجة 16bit في `out/merged/` (خارج git بسبب الحجم).
- اختبار المقارنة (12 سؤالاً، base مقابل adapter): نُفّذ مرتين — انظر §تقييم.

## التقييم
أداة: `scripts/run_eval.py` عبر `unsloth inference --no-server` (تجاوز تعارض HTTP 409 مع خادم المحادثة).
المقياس: تغطية كلمات مفتاحية عربية (≥3 أحرف) من الإجابة المرجعية لكل سؤال، 12 سؤالاً بلا تداخل مع التدريب.

| التشغيل | base | adapter v1 |
|---|---|---|
| بدون system prompt | 0.04 | 0.03 |
| مع system prompt | 0.06 | 0.03 |

قراءة صادقة: عند 0.6B و20 خطوة، التقط الـadapter مفردات الجلسة وشكل الإجابة (يكرر «مختبر العزل»، «CLOSED»، «مضاد») لكنه لم يسترجع الإجابات المرجعية بدقة؛ التحسّن الحقيقي يتطلب بيانات/خطوات أكثر أو نموذجاً أكبر. المعرفة المرجعية الموثوقة تبقى في الكبسولة `knowledge/ios-defense-brain.json` والمستودع، والـadapter طبقة استرجاع أولية. جولة v2 (12 epoch، lr 3e-4) أدناه.

### v2 (12 epoch, lr 3e-4 — 60 خطوة، خسارة 1.89)
مقياس الجذوع (بداية كلمة 4 أحرف + رموز ASCII)، 161 وحدة مفهرسة من المرجع:

| التشغيل | base | v1 (4ep) | v2 (12ep) |
|---|---|---|---|
| تغطية المرجع | 0.04 | 0.02 | **0.07** |

v2 تجاوز base (11/161 مقابل 6/161): التعميق تحسّن الاسترجاع فعلاً، لكن القيمة المطلقة تبقى منخفضة عند 0.6B — الاستنتاج نفسه: الـadapter طبقة تلميح، والكبسولة+المستودع هما الذاكرة الموثوقة.

ملاحظة حِجم: adapter_model.safetensors الخاص بـv2 = 154MB يتجاوز حد GitHub (100MB)، لذا بقي محلياً: `training-sandbox/out/v2/adapter/` ونسخة في `studio/outputs/out_v2`؛ sha256 (أول 16): `204e351ef6af15df`.

## إعادة التشغيل
```bash
cd training-sandbox
"C:/Users/User/.unsloth/studio/bin/unsloth.exe" train --model Qwen/Qwen3-0.6B \
  --local-dataset "$(pwd -W)/data/ios_defense_sft.jsonl" --format-type sharegpt \
  --training-type lora --max-seq-length 384 --load-in-4bit --num-epochs 4 \
  --batch-size 1 --gradient-accumulation-steps 8 --lora-r 16 --lora-alpha 32 \
  --learning-rate 2e-4 --output-dir out
"C:/Users/User/.unsloth/studio/bin/unsloth.exe" inference --no-server \
  --max-new-tokens 220 out/merged "<سؤال>"
```

## حدود الصراحة
- التدريب يثقب الاسترجاع الدخيلي (recall) لا الاستدلال العام؛ النموذج قاعدة 0.6B وليس بديلاً عن نموذج المحادثة 35B.
- الأرقام أعلاه من قياس حقيقي في هذه البيئة، لا من تقديرات.
