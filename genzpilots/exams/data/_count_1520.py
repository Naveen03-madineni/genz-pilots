from exams.models import Question
for slug in ("licensing", "airworthiness", "ops", "special-ops", "communications", "accident"):
    total = Question.objects.filter(chapter_slug=slug).count()
    matched = Question.objects.filter(chapter_slug=slug, source_note__contains="chapter-match").count()
    print(slug, matched, "of", total)
