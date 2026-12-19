from django.conf import settings
from django.http import FileResponse, HttpResponse
from django.urls import path, re_path

from catalog.views import ProjectDetail, ProjectList, profile, resume


def frontend(request, **kwargs):
    entry = settings.BASE_DIR / "dist" / "index.html"
    if not entry.is_file():
        return HttpResponse("Build the frontend with npm run build.", status=503)
    return FileResponse(entry.open("rb"), content_type="text/html; charset=utf-8")


urlpatterns = [
    path("api/profile/", profile),
    path("api/resume/", resume),
    path("api/projects/", ProjectList.as_view()),
    path("api/projects/<slug:slug>/", ProjectDetail.as_view()),
    re_path(r"^(?!api(?:/|$)|assets/|.*\.[^/]+$).*$", frontend),
]
