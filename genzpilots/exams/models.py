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


class OfficialUpdate(models.Model):
    CATEGORY_EXAM = "exam_schedule"
    CATEGORY_APPLICATION = "application"
    CATEGORY_RESULT = "result"
    CATEGORY_ANNOUNCEMENT = "announcement"
    CATEGORY_TRAINING = "training"
    CATEGORY_CHOICES = (
        (CATEGORY_EXAM, "Examination schedule"),
        (CATEGORY_APPLICATION, "Application window"),
        (CATEGORY_RESULT, "Examination result"),
        (CATEGORY_ANNOUNCEMENT, "Important announcement"),
        (CATEGORY_TRAINING, "Pilot training update"),
    )

    title = models.CharField(max_length=180)
    body = models.TextField()
    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES)
    source_name = models.CharField(max_length=120, blank=True, default="")
    source_url = models.URLField(blank=True, default="")
    source_key = models.CharField(max_length=80, unique=True, null=True, blank=True)
    content_fingerprint = models.CharField(max_length=64, blank=True, default="")
    notify_email = models.BooleanField(default=False)
    published_on = models.DateField(null=True, blank=True)
    checked_on = models.DateField(null=True, blank=True)
    is_official = models.BooleanField(default=False)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-published_on", "-created_at"]

    def __str__(self):
        return self.title


class UpdatePreference(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="update_preference"
    )
    exam_schedule = models.BooleanField(default=True)
    application = models.BooleanField(default=True)
    result = models.BooleanField(default=True)
    announcement = models.BooleanField(default=True)
    training = models.BooleanField(default=True)

    def __str__(self):
        return f"Preferences {self.user_id}"


class UpdateSeen(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="seen_updates")
    update = models.ForeignKey(OfficialUpdate, on_delete=models.CASCADE, related_name="seen_by")
    seen_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "update")


class DgcaEmailAccount(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="dgca_email_account"
    )
    token = models.CharField(max_length=64, unique=True)
    subscribed = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"DGCA email {self.user_id}"


class NoticeEmailLog(models.Model):
    STATUS_PENDING = "pending"
    STATUS_SENT = "sent"
    STATUS_BASELINE = "baseline"
    STATUS_UNSUBSCRIBED = "unsubscribed"
    STATUS_FAILED = "failed"
    STATUS_CHOICES = (
        (STATUS_PENDING, "Pending"),
        (STATUS_SENT, "Sent"),
        (STATUS_BASELINE, "Baseline"),
        (STATUS_UNSUBSCRIBED, "Unsubscribed"),
        (STATUS_FAILED, "Failed"),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="dgca_email_logs"
    )
    update = models.ForeignKey(OfficialUpdate, on_delete=models.CASCADE, related_name="email_logs")
    fingerprint = models.CharField(max_length=64)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "update", "fingerprint")

    def __str__(self):
        return f"{self.user_id} {self.update_id} {self.status}"


class FlyingSchool(models.Model):
    name = models.CharField(max_length=160)
    city = models.CharField(max_length=80)
    state = models.CharField(max_length=80, blank=True, default="")
    country = models.CharField(max_length=80, default="India")
    website = models.URLField(blank=True, default="")
    contact_phone = models.CharField(max_length=40, blank=True, default="")
    contact_email = models.EmailField(blank=True, default="")
    training_details = models.TextField(blank=True, default="")
    fees_note = models.CharField(max_length=240, blank=True, default="")
    facilities_note = models.TextField(blank=True, default="")
    fleet_note = models.TextField(blank=True, default="")
    last_checked = models.DateField(null=True, blank=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["country", "state", "city", "name"]

    def __str__(self):
        return self.name


class SchoolReport(models.Model):
    school = models.ForeignKey(FlyingSchool, on_delete=models.CASCADE, related_name="reports")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report {self.school_id}"


class PilotProfile(models.Model):
    display_name = models.CharField(max_length=120)
    experience = models.TextField(blank=True, default="")
    qualifications = models.TextField(blank=True, default="")
    expertise = models.CharField(max_length=200, blank=True, default="")
    verified = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_name"]

    def __str__(self):
        return self.display_name


class PilotSlot(models.Model):
    pilot = models.ForeignKey(PilotProfile, on_delete=models.CASCADE, related_name="slots")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    is_open = models.BooleanField(default=True)

    class Meta:
        ordering = ["starts_at"]

    def __str__(self):
        return f"{self.pilot_id} {self.starts_at}"


class Appointment(models.Model):
    STATUS_REQUESTED = "requested"
    STATUS_CONFIRMED = "confirmed"
    STATUS_CANCELLED = "cancelled"
    STATUS_COMPLETED = "completed"
    STATUS_CHOICES = (
        (STATUS_REQUESTED, "Requested"),
        (STATUS_CONFIRMED, "Confirmed"),
        (STATUS_CANCELLED, "Cancelled"),
        (STATUS_COMPLETED, "Completed"),
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="appointments"
    )
    pilot = models.ForeignKey(PilotProfile, on_delete=models.CASCADE, related_name="appointments")
    slot = models.ForeignKey(PilotSlot, on_delete=models.CASCADE, related_name="appointments")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_REQUESTED)
    student_note = models.CharField(max_length=240, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.student_id} {self.pilot_id} {self.status}"
