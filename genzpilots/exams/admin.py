from django.contrib import admin

from .models import Attempt, Profile, Question, Subject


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
