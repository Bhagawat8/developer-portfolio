from pathlib import Path

from django.db.models import Q
from django.http import FileResponse, Http404
from django.views.decorators.http import require_safe
from rest_framework import generics, serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Project
from .experience import EXPERIENCE
from .skills import ADDITIONAL_SKILLS, JOB_SKILLS, PROJECT_SKILLS


RESUME = Path(__file__).with_name("Bhagawat-Karhale-Resume.pdf")


@require_safe
def resume(request):
    try:
        pdf = RESUME.open("rb")
    except FileNotFoundError as exc:
        raise Http404("Resume unavailable") from exc
    return FileResponse(pdf, as_attachment=True, content_type="application/pdf")


class ProjectSummary(serializers.ModelSerializer):
    skills = serializers.SerializerMethodField()

    def get_skills(self, project):
        return PROJECT_SKILLS.get(project.slug, [])

    class Meta:
        model = Project
        fields = ["slug", "title", "category", "summary", "stack", "repository", "skills"]


class ProjectCaseStudy(ProjectSummary):
    class Meta(ProjectSummary.Meta):
        fields = [*ProjectSummary.Meta.fields, "problem", "approach", "limitation", "highlights"]


class ProjectList(generics.ListAPIView):
    serializer_class = ProjectSummary

    def get_queryset(self):
        projects = Project.objects.all()
        query = self.request.query_params.get("q", "").strip()
        if query:
            matches = [slug for slug, skills in PROJECT_SKILLS.items()
                       if any(query.casefold() in skill.casefold() for skill in skills)]
            projects = projects.filter(
                Q(slug__in=matches) |
                Q(title__icontains=query) | Q(category__icontains=query)
                | Q(summary__icontains=query) | Q(stack__icontains=query)
            )
        return projects


class ProjectDetail(generics.RetrieveAPIView):
    serializer_class = ProjectCaseStudy
    queryset = Project.objects.all()
    lookup_field = "slug"


@api_view(["GET"])
def profile(request):
    return Response({
        "name": "Bhagawat Karhale",
        "role": "Software developer",
        "education": {
            "degree": "B.Tech in Computer Science and Engineering",
            "institution": "Rajiv Gandhi Institute of Petroleum Technology",
            "period": "Nov 2022 – Apr 2026",
        },
        "certifications": [
            {
                "title": "AWS Cloud Practitioner Essentials",
                "issuer": "Amazon Web Services",
                "date": "Aug 2026",
                "url": "https://drive.google.com/file/d/1yHGyd8PqNmdhk-BlpecmV4eDVUjJLuTV/view?usp=sharing",
            },
            {
                "title": "LLM Course",
                "issuer": "Hugging Face",
                "date": "Jul 2025",
                "url": "https://drive.google.com/drive/folders/1lw6coXIISbjQDz6gy24_n1hthKiEzfUv?usp=sharing",
            },
            {
                "title": "CampusX Data Science Mentorship Program",
                "issuer": "CampusX",
                "date": "Jan 2025",
                "url": "https://drive.google.com/file/d/1XUS1LIPbokaIuQ73YflGjB3qFX5sAHDj/view?usp=sharing",
            },
        ],
        "leetcode": "https://leetcode.com/u/Bhagwat2004/",
        "experience": [dict(job, skills=JOB_SKILLS.get(job["company"], [])) for job in EXPERIENCE],
        "additionalSkills": ADDITIONAL_SKILLS,
        "technicalSkills": sorted(
            set(ADDITIONAL_SKILLS).union(*JOB_SKILLS.values(), *PROJECT_SKILLS.values()),
            key=str.casefold,
        ),
        "skills": ["Backend development", "Machine learning", "API development"],
        "github": "https://github.com/Bhagawat8",
        "linkedin": "https://www.linkedin.com/in/bhagawat-karhale-b86084270/",
    })
