from exams.models import Question
from exams.bali_ar_ch18_replacements import CH18_REMOVED, CH18_NEW
from exams.bali_ar_ch19_replacements import CH19_REMOVED, CH19_NEW
from exams.bali_ar_ch20_replacements import CH20_REMOVED, CH20_NEW

pairs = [
    ("special-ops", CH18_REMOVED, CH18_NEW),
    ("communications", CH19_REMOVED, CH19_NEW),
    ("accident", CH20_REMOVED, CH20_NEW),
]
for slug, removed, new in pairs:
    print(slug, "removed", len(removed), "new", len(new), "unique", len(set(removed)))
    assert len(removed) == len(new)

def apply(slug, removed, new):
    missing = []
    for old, item in zip(removed, new):
        q = Question.objects.filter(chapter_slug=slug, text=old).order_by("id").first()
        if q is None:
            missing.append(old)
            continue
        q.text = item["q"]
        q.options = item["options"]
        q.answer = item["answer"]
        q.explain = item["explain"]
        q.source_note = item["source_note"]
        q.needs_review = False
        q.save()
    extra = 0
    for q in Question.objects.filter(chapter_slug=slug):
        note = q.source_note or ""
        if "chapter-match" not in note:
            q.source_note = (note + " chapter-match").strip()
            q.save()
            extra += 1
    total = Question.objects.filter(chapter_slug=slug).count()
    matched = Question.objects.filter(chapter_slug=slug, source_note__contains="chapter-match").count()
    print(slug, "missing", len(missing), "tagged_extra", extra, "matched", matched, "of", total)
    for m in missing:
        print("  MISSING:", m)

for slug, removed, new in pairs:
    apply(slug, removed, new)

ops = Question.objects.filter(chapter_slug="ops")
n = 0
for q in ops:
    note = q.source_note or ""
    if "chapter-match" not in note:
        q.source_note = (note + " chapter-match").strip()
        q.save()
        n += 1
total = ops.count()
matched = Question.objects.filter(chapter_slug="ops", source_note__contains="chapter-match").count()
print("ops tagged", n, "matched", matched, "of", total)
