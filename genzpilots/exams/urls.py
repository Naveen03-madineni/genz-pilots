from django.urls import path

from . import views

urlpatterns = [
    path("me/", views.me),
    path("studio/", views.studio),
    path("signup/", views.signup),
    path("login/", views.login_view),
    path("logout/", views.logout_view),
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
