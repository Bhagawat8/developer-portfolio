from django.db import migrations
from django.db.models import F

WEATHER_ROUTING = {
    "title": "WeatherRoute Dispatch — Weather-Aware Truck Routing",
    "category": "Full-stack development",
    "summary": (
        "A full-stack fleet dispatch console comparing three truck route options with "
        "ETA-aligned weather forecasts, cargo load-weight wind escalation rules, and a "
        "60fps 0–48 hour WebGL corridor weather heatmap."
    ),
    "stack": ["Django", "React", "TypeScript", "MapLibre GL JS", "Docker"],
    "problem": (
        "Standard turn-by-turn routing minimizes distance or duration without checking "
        "crosswinds, heavy rain, or snow at the truck's actual arrival time along each "
        "corridor—or how cargo weight turns moderate winds into rollover hazards."
    ),
    "approach": (
        "WeatherRoute Dispatch queries Valhalla (truck costing), OSRM, and optional Mapbox "
        "in parallel, synthesizes orthogonal detour corridors when highways yield fewer than "
        "three distinct routes, interpolates hourly Open-Meteo forecasts at 10/25/50 mile "
        "checkpoint ETAs, partitions mileage via midpoint Voronoi boundaries, and serves "
        "49 precomputed hourly heatmap frames so the React + MapLibre WebGL slider scrubs "
        "locally with zero network requests."
    ),
    "limitation": (
        "Free-tier Render hosting sleeps after idle (~30–45 s cold start) and relies on "
        "public keyless routing and weather providers (Valhalla, OSRM, Open-Meteo) whose "
        "rate limits and latency vary under load."
    ),
    "highlights": [
        "Queries Valhalla truck routing (Class-8 dimensions & weight), OSRM, and optional Mapbox concurrently with two-wave perpendicular detour synthesis for up to 3 distinct corridors.",
        "Maps maneuver/step durations onto cumulative Haversine polyline distances so 10/25/50 mile checkpoints interpolate exact arrival-time wind, gusts, rain, and snowfall.",
        "Applies cargo load-weight wind escalation (>40,000 lb at 35–44 mph -> Severe; >30,000 lb at 45–54 mph -> No Travel; >=55 mph -> No Travel) with transparent reason explanations.",
        "Partitions route risk tiers via midpoint Voronoi boundaries so Low + Moderate + High + Severe + No Travel miles sum exactly to total route distance.",
        "Precomputes 49 hourly corridor heatmap frames (0–48 h) rendered in MapLibre WebGL with an in-memory safer-departure shift advisor (+3h to +36h) requiring zero extra API calls.",
        "Hardened with singleflight request coalescing, 0.08-degree weather grid caching, Ruff linting, 46 pytest tests, 7 Vitest component tests, and Playwright E2E Chromium verification.",
    ],
    "topics": ["backend", "ml"],
    "pipeline": [
        "Origin/Dest Geocode & TZ",
        "Parallel 3-Route Synthesis",
        "ETA Weather Interpolation",
        "Load-Risk & Voronoi Ranking",
        "WebGL 0–48h Heatmap UI",
    ],
    "outcome": "Live demo · 46 pytest + 7 Vitest + Playwright E2E CI",
    "period": "Dec 2026",
    "featured": True,
    "repository": "https://github.com/Bhagawat8/weather-aware-truck-routing",
    "demo_url": "https://weather-routing-web.onrender.com",
    "position": 1,
}


def apply_updates(apps, schema_editor):
    project_model = apps.get_model("catalog", "Project").objects.using(
        schema_editor.connection.alias
    )
    project_model.filter(slug="freight-rates").update(
        repository="https://github.com/Bhagawat8/Freight-Rate-Prediction-Challenge"
    )
    project_model.filter(slug="conveyor-monitor").update(
        title="Edge Conveyor Speed & Count Monitor"
    )
    if not project_model.filter(slug="weather-routing").exists():
        project_model.filter(position__gte=1).update(position=F("position") + 1)
    project_model.update_or_create(slug="weather-routing", defaults=WEATHER_ROUTING)


def revert_updates(apps, schema_editor):
    project_model = apps.get_model("catalog", "Project").objects.using(
        schema_editor.connection.alias
    )
    deleted, _ = project_model.filter(slug="weather-routing").delete()
    if deleted:
        project_model.filter(position__gt=1).update(position=F("position") - 1)
    project_model.filter(slug="freight-rates").update(
        repository="https://github.com/Bhagawat8/SpotterAI-Freight-Rate-Prediction-Challenge"
    )
    project_model.filter(slug="conveyor-monitor").update(
        title="Guardex Edge Conveyor Monitoring"
    )


class Migration(migrations.Migration):
    dependencies = [("catalog", "0006_add_seatrush")]
    operations = [
        migrations.RunPython(apply_updates, revert_updates),
    ]
