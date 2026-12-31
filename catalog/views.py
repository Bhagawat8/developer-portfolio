"""REST API views and serializers for the developer portfolio catalog."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from django.db.models import Q, QuerySet
from django.http import FileResponse, Http404, HttpRequest
from django.views.decorators.http import require_safe
from rest_framework import generics, serializers
from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from .case_studies import FEATURED_CONTRIBUTIONS
from .experience import EXPERIENCE
from .models import Project
from .skills import ADDITIONAL_SKILLS, CORE_SKILL_GROUPS, JOB_SKILLS, PROJECT_SKILLS

RESUME = Path(__file__).with_name("Bhagawat-Karhale-Resume.pdf")


@api_view(["GET"])
def health(request: Request) -> Response:
    """Lightweight liveness probe for container and PaaS health checks."""
    return Response({"status": "ok", "service": "developer-portfolio"})


@require_safe
def resume(request: HttpRequest) -> FileResponse:
    """Serve the latest downloadable resume PDF attachment."""
    try:
        pdf = RESUME.open("rb")
    except FileNotFoundError as exc:
        raise Http404("Resume unavailable") from exc
    return FileResponse(
        pdf,
        as_attachment=True,
        filename=RESUME.name,
        content_type="application/pdf",
    )


class ProjectSummary(serializers.ModelSerializer):
    """Compact project representation used in gallery listings and search."""

    skills = serializers.SerializerMethodField()

    def get_skills(self, project: Project) -> list[str]:
        return PROJECT_SKILLS.get(project.slug, [])

    class Meta:
        model = Project
        fields = [
            "slug",
            "title",
            "category",
            "summary",
            "stack",
            "repository",
            "demo_url",
            "skills",
            "topics",
            "outcome",
            "period",
            "featured",
        ]


class ProjectCaseStudy(ProjectSummary):
    """Full project case-study payload including problem, architecture, and highlights."""

    contribution_details = serializers.SerializerMethodField()

    def get_contribution_details(self, project: Project) -> dict[str, str] | None:
        return FEATURED_CONTRIBUTIONS.get(project.slug)

    class Meta(ProjectSummary.Meta):
        fields = [
            *ProjectSummary.Meta.fields,
            "problem",
            "approach",
            "limitation",
            "highlights",
            "pipeline",
            "contribution_details",
        ]


class ProjectList(generics.ListAPIView):
    """List portfolio projects with optional full-text `?q=` filtering."""

    serializer_class = ProjectSummary

    def get_queryset(self) -> QuerySet[Project]:
        projects = Project.objects.all()
        query = self.request.query_params.get("q", "").strip()
        if query:
            matches = [
                slug
                for slug, skills in PROJECT_SKILLS.items()
                if any(query.casefold() in skill.casefold() for skill in skills)
            ]
            filters = Q()
            for lookup in (
                ("slug__in", matches),
                ("title__icontains", query),
                ("category__icontains", query),
                ("summary__icontains", query),
                ("stack__icontains", query),
                ("outcome__icontains", query),
            ):
                filters.add(Q(lookup), Q.OR)
            projects = projects.filter(filters)
        return projects


class ProjectDetail(generics.RetrieveAPIView):
    """Retrieve a single project case study by slug."""

    serializer_class = ProjectCaseStudy
    queryset = Project.objects.all()
    lookup_field = "slug"


@api_view(["GET"])
def profile(request: Request) -> Response:
    """Return profile metadata, education, certifications, internships, and skills."""
    data: dict[str, Any] = {
        "name": "Bhagawat Karhale",
        "role": "AI/ML & Full-Stack Engineer",
        "availability": "Bachelor of Technology CSE '26 (RGIPT) · Open to full-time AI, SWE & Backend roles",
        "location": "India · Open to relocation & remote",
        "email": "bhagawatkarhale14@gmail.com",
        "education": {
            "degree": "Bachelor of Technology in Computer Science and Engineering",
            "institution": "Rajiv Gandhi Institute of Petroleum Technology",
            "note": "An Institute of National Importance, Govt of India",
            "url": "https://www.rgipt.ac.in/",
            "period": "Nov 2022 – Apr 2026",
        },
        "certifications": [
            {
                "title": "AWS Cloud Practitioner Essentials",
                "kind": "Course certificate",
                "issuer": "Amazon Web Services",
                "date": "Aug 2026",
                "url": "https://drive.google.com/file/d/1yHGyd8PqNmdhk-BlpecmV4eDVUjJLuTV/view?usp=sharing",
            },
            {
                "title": "LLM Course",
                "kind": "Course certificate",
                "issuer": "Hugging Face",
                "date": "Jul 2025",
                "url": "https://drive.google.com/drive/folders/1lw6coXIISbjQDz6gy24_n1hthKiEzfUv?usp=sharing",
            },
            {
                "title": "CampusX Data Science Mentorship Program",
                "kind": "Course certificate",
                "issuer": "CampusX",
                "date": "Jan 2025",
                "url": "https://drive.google.com/file/d/1XUS1LIPbokaIuQ73YflGjB3qFX5sAHDj/view?usp=sharing",
            },
        ],
        "leetcode": "https://leetcode.com/u/Bhagwat2004/",
        "experience": [dict(job, skills=JOB_SKILLS.get(job["company"], [])) for job in EXPERIENCE],
        "skillGroups": CORE_SKILL_GROUPS,
        "additionalSkills": ADDITIONAL_SKILLS,
        "technicalSkills": sorted(
            set(ADDITIONAL_SKILLS).union(*JOB_SKILLS.values(), *PROJECT_SKILLS.values()),
            key=str.casefold,
        ),
        "skills": ["Machine learning", "API development", "Backend development"],
        "github": "https://github.com/Bhagawat8",
        "linkedin": "https://www.linkedin.com/in/bhagawat-karhale-b86084270/",
    }
    return Response(data)
