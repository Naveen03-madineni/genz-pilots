from django.contrib import admin
from django.urls import include, path, re_path

from exams.views import frontend

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("exams.urls")),
    re_path(r"^(?P<path>.*)$", frontend),
]
