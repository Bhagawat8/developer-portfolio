from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("slug", models.SlugField(unique=True)),
                ("title", models.CharField(max_length=120)),
                ("category", models.CharField(max_length=80)),
                ("summary", models.TextField()),
                ("stack", models.JSONField(default=list)),
                ("problem", models.TextField()),
                ("approach", models.TextField()),
                ("limitation", models.TextField()),
                ("repository", models.URLField()),
                ("position", models.PositiveSmallIntegerField()),
            ],
            options={"ordering": ["position", "slug"]},
        ),
    ]
