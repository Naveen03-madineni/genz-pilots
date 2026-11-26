from exams.models import Question
from exams.bali_ar_ch21_replacements import CH21_REMOVED, CH21_NEW
from exams.bali_ar_ch22_replacements import CH22_REMOVED, CH22_NEW
from exams.bali_hf_ch23_replacements import (
    CH23_REMOVED, CH23_NEW, CH24_REMOVED, CH24_NEW,
    CH25_REMOVED, CH25_NEW, CH26_REMOVED, CH26_NEW,
)

pairs = [
    ("facilitation", CH21_REMOVED, CH21_NEW),
    ("security", CH22_REMOVED, CH22_NEW),
    ("hpl-limits", CH23_REMOVED, CH23_NEW),
    ("crm", CH24_REMOVED, CH24_NEW),
    ("psychology", CH25_REMOVED, CH25_NEW),
    ("physiology", CH26_REMOVED, CH26_NEW),
]
for slug, removed, new in pairs:
    print(slug, len(removed), len(new))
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
        print("  MISSING:", repr(m))

for slug, removed, new in pairs:
    apply(slug, removed, new)
