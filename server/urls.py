from pathlib import Path

from django.conf import settings
from django.http import FileResponse, HttpResponse
from django.urls import path, re_path

from catalog.views import ProjectDetail, ProjectList, health, profile, resume


def frontend(request, **kwargs):
    base_dir = settings.BASE_DIR
    if not isinstance(base_dir, (str, Path)):
        return HttpResponse("Build the frontend with npm run build.", status=503)
    entry = Path(base_dir) / "dist" / "index.html"
    if not entry.is_file():
        return HttpResponse("Build the frontend with npm run build.", status=503)
    return FileResponse(entry.open("rb"), content_type="text/html; charset=utf-8")


urlpatterns = [
    path("api/health/", health),
    path("api/profile/", profile),
    path("api/resume/", resume),
    path("api/projects/", ProjectList.as_view()),
    path("api/projects/<slug:slug>/", ProjectDetail.as_view()),
    re_path(r"^(?!api(?:/|$)|assets/|.*\.[^/]+$).*$", frontend),
]
