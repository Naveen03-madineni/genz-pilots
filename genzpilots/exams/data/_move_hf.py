from exams.models import Question, Subject
from exams.question_data import AR_CHAPTERS, SUBJECTS

ar = Subject.objects.get(slug="air-regulations")
hf = Subject.objects.filter(slug="human-perf").first()
moved = 0
if hf:
    moved = Question.objects.filter(subject=hf).update(subject=ar)
    hf.delete()
slugs = [c["id"] for c in AR_CHAPTERS]
print("moved", moved)
print("subjects", list(Subject.objects.values_list("slug", flat=True)))
print("ar chapters in catalog", len(AR_CHAPTERS), "has 26", "physiology" in slugs)
print("subject list has hf", any(s["slug"] == "human-perf" for s in SUBJECTS))
for slug in ("hpl-limits", "crm", "psychology", "physiology"):
    print(slug, Question.objects.filter(subject=ar, chapter_slug=slug).count())
print("human-perf questions left", Question.objects.filter(subject__slug="human-perf").count())
