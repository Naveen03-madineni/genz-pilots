from django.contrib import admin

from .models import Attempt, AuditResult, AuditRun, Profile, Question, Subject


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
