import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "genzpilots.settings")
django.setup()
from exams.models import Question
from exams.bali_ar_ch15_replacements import CH15_REMOVED, CH15_NEW
from exams.bali_ar_ch16_replacements import CH16_REMOVED, CH16_NEW

def apply(slug, removed, new):
    assert len(removed) == len(new), (slug, len(removed), len(new))
    fixed = 0
    missing = []
    for old, item in zip(removed, new):
        assert 0 <= item["answer"] < len(item["options"])
        q = Question.objects.filter(chapter_slug=slug, text=old).order_by("id").first()
        if q is None:
            missing.append(old[:100])
            continue
        q.text = item["q"]
        q.options = item["options"]
        q.answer = item["answer"]
        q.explain = item["explain"]
        q.source_note = item["source_note"]
        q.needs_review = False
        q.save()
        fixed += 1
    tagged = 0
    for q in Question.objects.filter(chapter_slug=slug):
        note = q.source_note or ""
        if "chapter-match" in note:
            continue
        q.source_note = (note + " chapter-match").strip()
        q.save()
        tagged += 1
    total = Question.objects.filter(chapter_slug=slug).count()
    matched = Question.objects.filter(chapter_slug=slug, source_note__contains="chapter-match").count()
    print(slug, "fixed", fixed, "missing", len(missing), "tagged extra", tagged, "matched", matched, "of", total)
    for m in missing:
        print(" MISS", m)

apply("licensing", CH15_REMOVED, CH15_NEW)
apply("airworthiness", CH16_REMOVED, CH16_NEW)
