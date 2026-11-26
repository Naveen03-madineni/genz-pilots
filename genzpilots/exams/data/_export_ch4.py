from pathlib import Path
from exams.models import Question

qs = Question.objects.filter(chapter_slug="rules-air").order_by("id")
lines = [f"count {qs.count()}"]
matched = 0
for q in qs:
    note = q.source_note or ""
    if "chapter-match" in note:
        matched += 1
    ans = q.options[q.answer] if isinstance(q.options, list) else "?"
    lines.append(f"Q: {q.text}")
    lines.append(f"A: {ans}")
    lines.append("")
lines.insert(1, f"matched {matched}")
Path(r"exams/data/_ch4_now.txt").write_text("\n".join(lines), encoding="utf-8")
print("wrote", qs.count(), "matched", matched)
