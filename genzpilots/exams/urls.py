from django.urls import path

from . import views

urlpatterns = [
    path("me/", views.me),
    path("studio/", views.studio),
    path("studio/audit/", views.studio_audit_summary),
    path("studio/audit/runs/", views.studio_audit_start),
    path("studio/audit/results/<int:pk>/", views.studio_audit_detail),
    path("studio/audit/results/", views.studio_audit_results),
    path("studio/audit/results/<int:pk>/note/", views.studio_audit_note),
    path("studio/audit/results/<int:pk>/status/", views.studio_audit_set_status),
    path("signup/", views.signup),
    path("login/", views.login_view),
    path("logout/", views.logout_view),
    path("password-reset/", views.password_reset),
    path("track/", views.set_track),
    path("subjects/", views.subjects),
    path("subjects/<slug:slug>/chapters/", views.chapters),
    path("papers/mocks/<int:num>/", views.mock_paper),
    path("papers/sets/<slug:chapter>/<int:num>/", views.chapter_set),
    path("papers/<slug:slug>/", views.paper),
    path("questions/<int:pk>/reveal/", views.reveal_question),
    path("speak/", views.speak_audio),
    path("tutor-speak/", views.tutor_speak),
    path("attempts/", views.attempts),
    path("attempts/<int:pk>/", views.attempt_detail_view),
]
