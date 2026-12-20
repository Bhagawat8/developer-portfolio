from django.db import migrations, models


METADATA = {
    "support-agent": {
        "featured": True,
        "period": "May 2026",
        "outcome": "20 concurrent tickets · 3 recovery layers · deterministic refund cap",
        "topics": ["backend", "ml"],
        "pipeline": [
            "Ticket Intake",
            "LangGraph Router",
            "Order & BM25 Policy Lookup",
            "Deterministic Guardrails",
            "Audit Dashboard",
        ],
    },
    "label-reader": {
        "featured": False,
        "period": "Jan 2025",
        "outcome": "0.75 F1 on evaluation set · Florence-2 OCR + fine-tuned T5-base",
        "topics": ["ml"],
        "pipeline": [
            "Product Image",
            "Florence-2 OCR",
            "Text Normalization",
            "Fine-tuned T5-base",
            "Standardized CSV",
        ],
    },
    "fuel-route": {
        "featured": True,
        "period": "",
        "outcome": "500-mile range constraint · offline station lookup & GeoJSON API",
        "topics": ["backend", "algorithms"],
        "pipeline": [
            "Route Geometry",
            "Corridor Station Filter",
            "500-mi Lookahead Optimizer",
            "Itemized Cost & GeoJSON",
        ],
    },
    "scheme-search": {
        "featured": False,
        "period": "Apr 2025",
        "outcome": "BGE-M3 + persistent Chroma index · source-grounded answers",
        "topics": ["ml"],
        "pipeline": [
            "MyScheme Scraper",
            "BGE-M3 Embeddings",
            "Persistent Chroma Index",
            "Falcon Q&A + Sources",
        ],
    },
    "freight-rates": {
        "featured": True,
        "period": "",
        "outcome": "48,000 shipments · Aug MAE $99.30 → $63.56 · $37.97 unseen-city MAE",
        "topics": ["ml"],
        "pipeline": [
            "48k Shipment Audit",
            "Leakage Removal",
            "Ridge Time Trend",
            "LightGBM Residuals",
            "Holdout Evaluation",
        ],
    },
    "atlas": {
        "featured": True,
        "period": "",
        "outcome": "Async Redis queue · page-level PDF citations · outage fallback",
        "topics": ["backend", "ml"],
        "pipeline": [
            "PDF Upload",
            "Redis Worker Queue",
            "PostgreSQL + Pinecone Index",
            "FastAPI Stream + PDF Jump",
        ],
    },
    "conveyor-monitor": {
        "featured": False,
        "period": "",
        "outcome": "CPU-first ONNX · cm/s belt & package speed · jam-safe tracking",
        "topics": ["backend", "ml"],
        "pipeline": [
            "4-Corner Calibration",
            "Belt Texture Flow",
            "Kalman Tracking",
            "Gate Counter + FastAPI Alerts",
        ],
    },
    "property-finder": {
        "featured": False,
        "period": "",
        "outcome": "Log-price gradient boosting · cosine similarity recommendations",
        "topics": ["ml"],
        "pipeline": [
            "Feature & Location Prep",
            "Log-Price Gradient Boosting",
            "Budget & BHK Filter",
            "Cosine Similarity Ranking",
        ],
    },
    "cube-solver": {
        "featured": False,
        "period": "",
        "outcome": "Two-stage heuristic search · 54-sticker verification & 3D playback",
        "topics": ["algorithms"],
        "pipeline": [
            "54-Sticker Input",
            "Corner & Edge Mapping",
            "Two-Stage Search",
            "Move Verifier & 2D/3D Playback",
        ],
    },
    "diffusion-inference": {
        "featured": False,
        "period": "",
        "outcome": "64 × 64 latent DDPM → 512 × 512 output · txt2img & img2img",
        "topics": ["ml"],
        "pipeline": [
            "CLIP Text Encoder",
            "64x64 Latent U-Net",
            "DDPM + Guidance Scale",
            "VAE Decode (512x512)",
        ],
    },
}


def populate_metadata(apps, schema_editor):
    project_model = apps.get_model("catalog", "Project").objects.using(
        schema_editor.connection.alias
    )
    for slug, values in METADATA.items():
        project_model.filter(slug=slug).update(**values)


def clear_metadata(apps, schema_editor):
    project_model = apps.get_model("catalog", "Project").objects.using(
        schema_editor.connection.alias
    )
    project_model.update(
        featured=False,
        period="",
        outcome="",
        topics=[],
        pipeline=[],
    )


class Migration(migrations.Migration):
    dependencies = [("catalog", "0004_project_descriptions")]
    operations = [
        migrations.AddField(
            model_name="project",
            name="featured",
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name="project",
            name="outcome",
            field=models.CharField(blank=True, default="", max_length=160),
        ),
        migrations.AddField(
            model_name="project",
            name="period",
            field=models.CharField(blank=True, default="", max_length=40),
        ),
        migrations.AddField(
            model_name="project",
            name="pipeline",
            field=models.JSONField(default=list),
        ),
        migrations.AddField(
            model_name="project",
            name="topics",
            field=models.JSONField(default=list),
        ),
        migrations.RunPython(populate_metadata, clear_metadata),
    ]
