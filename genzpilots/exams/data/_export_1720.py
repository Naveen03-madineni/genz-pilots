import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "genzpilots.settings")
django.setup()
from exams.models import Question

for slug in ("licensing", "airworthiness", "ops", "special-ops", "communications", "accident"):
    qs = Question.objects.filter(chapter_slug=slug)
    total = qs.count()
    matched = qs.filter(source_note__contains="chapter-match").count()
    print(f"COUNT {slug} {matched} of {total}")

out = []
for slug in ("ops", "special-ops", "communications", "accident"):
    qs = list(Question.objects.filter(chapter_slug=slug).order_by("id"))
    out.append(f"\n===== {slug} {len(qs)} =====\n")
    for q in qs:
        opts = q.options if isinstance(q.options, list) else []
        ans = opts[q.answer] if isinstance(q.answer, int) and 0 <= q.answer < len(opts) else "?"
        out.append(f"Q: {q.text}\nA: {ans}\n")
path = r"exams/data/_qs_1720.txt"
open(path, "w", encoding="utf-8").write("\n".join(out))
print("wrote", path)
