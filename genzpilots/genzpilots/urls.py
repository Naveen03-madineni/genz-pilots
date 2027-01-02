from django.contrib import admin
from django.urls import include, path, re_path

from exams.hub import unsubscribe_dgca_email
from exams.views import frontend

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("exams.urls")),
    path("unsubscribe/dgca/<str:token>/", unsubscribe_dgca_email),
    re_path(r"^(?P<path>.*)$", frontend),
]
