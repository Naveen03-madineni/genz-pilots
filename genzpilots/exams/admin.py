from django.contrib import admin

from .models import (
    Appointment,
    Attempt,
    AuditResult,
    AuditRun,
    DgcaEmailAccount,
    FlyingSchool,
    NoticeEmailLog,
    OfficialUpdate,
    PilotProfile,
    PilotSlot,
    Profile,
    Question,
    SchoolReport,
    Subject,
    UpdatePreference,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "mobile", "role", "user")


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "slug", "duration")


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("text", "subject", "answer")
    list_filter = ("subject",)


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ("user", "title", "score", "total", "percent", "created_at")
    list_filter = ("subject_id_slug",)


@admin.register(AuditRun)
class AuditRunAdmin(admin.ModelAdmin):
    list_display = ("id", "status", "processed", "batch_size", "provider", "model_name", "started_at")
    list_filter = ("status", "provider")
    readonly_fields = ("counts", "note")


@admin.register(AuditResult)
class AuditResultAdmin(admin.ModelAdmin):
    list_display = ("id", "status", "subject_slug", "chapter_slug", "confidence", "evidence_ok", "created_at")
    list_filter = ("status", "subject_slug", "evidence_ok")
    search_fields = ("frozen_text", "reasoning")
    readonly_fields = (
        "frozen_text",
        "frozen_options",
        "frozen_answer",
        "frozen_explain",
        "independent_answer",
        "reasoning",
        "references",
        "issues",
    )


@admin.register(OfficialUpdate)
class OfficialUpdateAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_official", "published_on", "checked_on")
    list_filter = ("category", "is_official")


@admin.register(FlyingSchool)
class FlyingSchoolAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "state", "country", "last_checked", "is_published")
    search_fields = ("name", "city", "state")


@admin.register(SchoolReport)
class SchoolReportAdmin(admin.ModelAdmin):
    list_display = ("school", "created_at")


@admin.register(PilotProfile)
class PilotProfileAdmin(admin.ModelAdmin):
    list_display = ("display_name", "expertise", "verified", "is_published")
    list_filter = ("verified", "is_published")


@admin.register(PilotSlot)
class PilotSlotAdmin(admin.ModelAdmin):
    list_display = ("pilot", "starts_at", "ends_at", "is_open")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("student", "pilot", "status", "created_at")
    list_filter = ("status",)


@admin.register(UpdatePreference)
class UpdatePreferenceAdmin(admin.ModelAdmin):
    list_display = ("user", "exam_schedule", "application", "result", "announcement", "training")


@admin.register(DgcaEmailAccount)
class DgcaEmailAccountAdmin(admin.ModelAdmin):
    list_display = ("user", "subscribed", "updated_at")
    list_filter = ("subscribed",)


@admin.register(NoticeEmailLog)
class NoticeEmailLogAdmin(admin.ModelAdmin):
    list_display = ("user", "update", "status", "created_at", "sent_at")
    list_filter = ("status",)
