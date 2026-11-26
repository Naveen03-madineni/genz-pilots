from exams.models import Question

order = [
    "definitions", "organisations", "registration", "rules-air", "ats",
    "separation", "sep-aerodrome", "adc", "surveillance", "ais",
    "search-rescue", "visual-aids", "ans-ops", "national-law", "licensing",
    "airworthiness", "ops", "special-ops", "communications", "accident",
    "facilitation", "security", "hpl-limits", "crm", "psychology", "physiology",
]
for slug in order:
    qs = Question.objects.filter(chapter_slug=slug)
    total = qs.count()
    matched = qs.filter(source_note__contains="chapter-match").count()
    print(f"{slug} {matched} of {total}")
