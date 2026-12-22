from django.db import migrations, models
from django.db.models import F


SEATRUSH = {
    "title": "SeatRush Event Ticketing Platform",
    "category": "Full-stack development",
    "summary": (
        "A full-stack event ticketing platform with atomic seat holds, live SSE updates, "
        "server-priced checkout recovery, single-use QR gate scanning, and an on-device "
        "MiniLM semantic AI assistant."
    ),
    "stack": ["Java", "Spring Boot", "React", "PostgreSQL", "Docker"],
    "problem": (
        "Online ticketing platforms break under burst contention: two buyers can click the "
        "same seat simultaneously, a delayed payment callback can land after a hold expires, "
        "or a staff scan can race against a customer refund. Most small demos avoid these "
        "edge cases with optimistic frontend state or delayed cleanup jobs."
    ),
    "approach": (
        "SeatRush pushes every invariant into PostgreSQL 17 and a single-origin Spring Boot "
        "4.2 + React 19 container with Flyway migrations (V1–V8). Account-then-sorted-inventory "
        "row locks enforce atomic 5-minute holds, post-commit listeners coalesce live SSE "
        "refreshes every 250 ms, checkout and refund recovery use a server-priced state "
        "machine with HMAC-SHA256 verification, and gate scanning shares the checkout lock "
        "with cancellation. An in-process quantized MiniLM-L6-v2 ONNX model adds semantic "
        "search and contiguous seat suggestions without external LLM API calls."
    ),
    "limitation": (
        "The live demo runs on free-tier Render and Neon instances (cold starts take ~50–60 "
        "seconds after idle) with fictional events, simulated or test-mode payments, and a "
        "single-instance in-memory SSE broadcaster (capped at 128 viewers). Scaling to "
        "multi-region traffic would require Redis/Valkey Pub/Sub and sessions, PgBouncer, "
        "external object storage for covers, durable transactional email, and organizer-scoped "
        "event ownership."
    ),
    "highlights": [
        "Prevented double-booking with PostgreSQL FOR UPDATE row locks in ascending seat order, SKIP LOCKED general admission allocation, a partial unique active-claim index, and idempotent requestId retries.",
        "Expired unpaid 5-minute holds directly in SQL via clock_timestamp() predicates without cron jobs, and broadcast after-commit updates coalesced every 250 ms over Server-Sent Events.",
        "Implemented integer-paise server-side pricing and coupons (RUSH10, STAGE15) with Razorpay HMAC-SHA256 verification, LATE_CAPTURE auto-refunds, idempotent refund keys, and a SKIP LOCKED reconciliation worker.",
        "Issued unguessable SR1 QR tickets and synchronized gate scans with customer cancellations on the same FOR UPDATE checkout lock so a ticket cannot be admitted and refunded simultaneously.",
        "Embedded a quantized MiniLM-L6-v2 ONNX model in the JVM via LangChain4j for natural-language search, multi-turn filtering, saved-event affinity, and aisle-aware contiguous seat pairing at zero LLM API cost.",
        "Shipped an RBAC-protected admin console with REPEATABLE READ analytics, optimistic revision locking, venue overlap guards, and a non-root 512 MiB Docker image (-Xmx192m) deployed on Render and Neon.",
    ],
    "topics": ["backend", "ml"],
    "pipeline": [
        "Event Discovery & Local MiniLM AI",
        "Sorted FOR UPDATE Seat Hold",
        "Coalesced SSE Broadcast",
        "Server-Priced Checkout & Refund",
        "SR1 QR Wallet & Gate Scan",
    ],
    "outcome": "Live demo · 20-way race → 1 × 200, 19 × 409 · 43 JUnit + 14 E2E tests",
    "period": "Dec 2026",
    "featured": True,
    "repository": "https://github.com/Bhagawat8/SeatRush",
    "demo_url": "https://seatrush-69qi.onrender.com/",
    "position": 0,
}


def add_seatrush(apps, schema_editor):
    project_model = apps.get_model("catalog", "Project").objects.using(
        schema_editor.connection.alias
    )
    if not project_model.filter(slug="seatrush").exists():
        project_model.update(position=F("position") + 1)
    project_model.update_or_create(slug="seatrush", defaults=SEATRUSH)


def remove_seatrush(apps, schema_editor):
    project_model = apps.get_model("catalog", "Project").objects.using(
        schema_editor.connection.alias
    )
    deleted, _ = project_model.filter(slug="seatrush").delete()
    if deleted:
        project_model.filter(position__gt=0).update(position=F("position") - 1)


class Migration(migrations.Migration):
    dependencies = [("catalog", "0005_project_metadata")]
    operations = [
        migrations.AddField(
            model_name="project",
            name="demo_url",
            field=models.URLField(blank=True, default=""),
        ),
        migrations.RunPython(add_seatrush, remove_seatrush),
    ]
