from django.db import models


class Project(models.Model):
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=120)
    category = models.CharField(max_length=80)
    summary = models.TextField()
    stack = models.JSONField(default=list)
    problem = models.TextField()
    approach = models.TextField()
    limitation = models.TextField()
    highlights = models.JSONField(default=list)
    repository = models.URLField()
    position = models.PositiveSmallIntegerField()

    class Meta:
        ordering = ["position", "slug"]
