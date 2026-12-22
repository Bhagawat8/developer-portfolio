from django.db import models


class Project(models.Model):
    objects = models.Manager()
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=120)
    category = models.CharField(max_length=80)
    summary = models.TextField()
    stack = models.JSONField(default=list)
    problem = models.TextField()
    approach = models.TextField()
    limitation = models.TextField()
    highlights = models.JSONField(default=list)
    topics = models.JSONField(default=list)
    pipeline = models.JSONField(default=list)
    outcome = models.CharField(max_length=160, blank=True, default="")
    period = models.CharField(max_length=40, blank=True, default="")
    featured = models.BooleanField(default=False)
    repository = models.URLField()
    demo_url = models.URLField(blank=True, default="")
    position = models.PositiveSmallIntegerField()

    class Meta:
        ordering = ["position", "slug"]

    def __str__(self) -> str:
        return str(self.title)
