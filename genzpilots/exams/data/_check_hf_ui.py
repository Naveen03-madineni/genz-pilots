import json
from django.contrib.auth.models import User
from django.test import Client
from exams.models import Subject

user = User.objects.order_by("id").first()
print("user", user.username if user else None)
c = Client()
if user:
    c.force_login(user)
r = c.get("/api/subjects/")
print("subjects status", r.status_code)
body = json.loads(r.content)
print([s["id"] for s in body["subjects"]])
r2 = c.get("/api/subjects/air-regulations/chapters/")
print("chapters status", r2.status_code)
ch = json.loads(r2.content)
names = [row["name"] for row in ch["chapters"]]
print("chapter count", len(names))
print("last four", names[-4:])
print("hf subject exists", Subject.objects.filter(slug="human-perf").exists())
r3 = c.get("/api/subjects/human-perf/chapters/")
print("old subject status", r3.status_code)
