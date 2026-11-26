from exams.models import Question

slugs = [
    "facilitation", "security",
    "hpl-limits", "crm", "psychology", "physiology",
]
lines = []
for slug in slugs:
    qs = Question.objects.filter(chapter_slug=slug).order_by("id")
    # also by subject if empty
    lines.append(f"===== {slug} {qs.count()} =====")
    subj = {}
    for q in qs:
        subj[q.subject.slug if q.subject_id else "?"] = subj.get(q.subject.slug if q.subject_id else "?", 0) + 1
        note = " MATCH" if "chapter-match" in (q.source_note or "") else ""
        ans = q.options[q.answer] if isinstance(q.options, list) and 0 <= q.answer < len(q.options) else "?"
        lines.append(f"Q: {q.text}")
        lines.append(f"A: {ans}{note}")
        lines.append("")
    lines.append("subjects " + str(subj))
    lines.append("")

# human-perf all chapters
hp = Question.objects.filter(subject__slug="human-perf")
from collections import Counter
c = Counter(hp.values_list("chapter_slug", flat=True))
lines.append("human-perf chapters " + str(dict(c)))
lines.append("human-perf total " + str(hp.count()))
Path = __import__("pathlib").Path
Path(r"exams/data/_qs_21.txt").write_text("\n".join(lines), encoding="utf-8")
print("wrote", len(lines))
