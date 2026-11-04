from django.conf import settings
from django.db import models


class Profile(models.Model):
    ROLE_STUDENT = "student"
    ROLE_FOUNDER = "founder"
    ROLE_CHOICES = (
        (ROLE_STUDENT, "Student"),
        (ROLE_FOUNDER, "Founder"),
    )

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    name = models.CharField(max_length=120)
    mobile = models.CharField(max_length=10)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_STUDENT)

    def __str__(self):
        return self.name


class Subject(models.Model):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=80)
    code = models.CharField(max_length=8)
    duration = models.PositiveIntegerField(default=20)
    blurb = models.CharField(max_length=200)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return self.name


class Question(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="questions")
    chapter_slug = models.SlugField(blank=True, default="")
    chapter_title = models.CharField(max_length=120, blank=True, default="")
    text = models.TextField()
    options = models.JSONField()
    answer = models.PositiveSmallIntegerField()
    explain = models.TextField()
    difficulty = models.CharField(max_length=20, blank=True, default="")
    syllabus_objective = models.CharField(max_length=220, blank=True, default="")
    source_note = models.TextField(blank=True, default="")
    needs_review = models.BooleanField(default=False)
    review_flag = models.CharField(max_length=400, blank=True, default="")
    study_ref = models.CharField(max_length=160, blank=True, default="")

    def __str__(self):
        return self.text[:80]


class Attempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="attempts")
    subject_id_slug = models.CharField(max_length=40)
    title = models.CharField(max_length=80)
    score = models.PositiveIntegerField()
    total = models.PositiveIntegerField()
    percent = models.PositiveIntegerField()
    review = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} {self.title} {self.percent}%"
