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
    track = models.CharField(max_length=8, blank=True, default="")

    def __str__(self):
        return self.name


class ContentRelease(models.Model):
    key = models.CharField(max_length=40, primary_key=True)
    revision = models.CharField(max_length=80)

    def __str__(self):
        return f"{self.key} {self.revision}"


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


class AuditRun(models.Model):
    STATUS_RUNNING = "running"
    STATUS_DONE = "done"
    STATUS_FAILED = "failed"
    STATUS_CHOICES = (
        (STATUS_RUNNING, "Running"),
        (STATUS_DONE, "Done"),
        (STATUS_FAILED, "Failed"),
    )

    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    started_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    batch_size = models.PositiveIntegerField(default=100)
    provider = models.CharField(max_length=40, blank=True, default="")
    model_name = models.CharField(max_length=80, blank=True, default="")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_RUNNING)
    note = models.TextField(blank=True, default="")
    processed = models.PositiveIntegerField(default=0)
    counts = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-started_at"]

    def __str__(self):
        return f"Audit {self.id} {self.status}"


class AuditResult(models.Model):
    STATUS_VERIFIED = "verified"
    STATUS_EXPERT = "needs_expert_review"
    STATUS_INCORRECT = "incorrect"
    STATUS_OUTDATED = "outdated"
    STATUS_DUPLICATE = "duplicate"
    STATUS_CHOICES = (
        (STATUS_VERIFIED, "Verified"),
        (STATUS_EXPERT, "Needs Expert Review"),
        (STATUS_INCORRECT, "Incorrect"),
        (STATUS_OUTDATED, "Outdated"),
        (STATUS_DUPLICATE, "Duplicate"),
    )

    run = models.ForeignKey(AuditRun, on_delete=models.CASCADE, related_name="results")
    question = models.ForeignKey(
        Question, null=True, blank=True, on_delete=models.SET_NULL, related_name="audit_results"
    )
    subject_slug = models.SlugField(blank=True, default="")
    chapter_slug = models.SlugField(blank=True, default="")
    frozen_text = models.TextField()
    frozen_options = models.JSONField(default=list)
    frozen_answer = models.PositiveSmallIntegerField()
    frozen_explain = models.TextField(blank=True, default="")
    independent_answer = models.SmallIntegerField(null=True, blank=True)
    status = models.CharField(max_length=32, choices=STATUS_CHOICES)
    confidence = models.FloatField(default=0)
    evidence_ok = models.BooleanField(default=False)
    reasoning = models.TextField(blank=True, default="")
    references = models.JSONField(default=list, blank=True)
    issues = models.JSONField(default=list, blank=True)
    duplicate_of_id = models.PositiveIntegerField(null=True, blank=True)
    founder_note = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["subject_slug"]),
        ]

    def __str__(self):
        return f"{self.status} #{self.id}"
