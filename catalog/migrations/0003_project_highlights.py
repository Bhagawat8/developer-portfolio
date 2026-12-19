from django.db import migrations, models


# Records without a title update the three projects originally seeded in 0002.
PROJECTS = [
    {
        "slug": "support-agent",
        "title": "Apex Support Agent",
        "category": "Backend engineering",
        "summary": "A support agent that checks orders, applies refund rules and escalates cases it cannot resolve.",
        "stack": [
            "LangGraph",
            "FastAPI",
            "React",
            "Docker"
        ],
        "repository": "https://github.com/Bhagawat8/Autonomous-Multi-Channel-Customer-Ticket-Resolution-System",
        "problem": "A support ticket can involve several systems before a reply is possible. A single failed lookup should not silently end the case.",
        "approach": "The agent reads order and policy data through tools. Separate Python rules constrain its actions, and the dashboard exposes the resulting audit trail.",
        "limitation": "The repository uses simulated orders, customers and failures. Its benchmark describes a test workload.",
        "highlights": [
            "Designed a LangGraph workflow that checks customer and order history before deciding how to handle a ticket.",
            "Kept refund limits and return windows in deterministic rules so a generated reply cannot authorize an out-of-policy refund.",
            "Added offline BM25 search so the agent can retrieve the policy that applies to a case.",
            "Processed a batch of 20 sample tickets concurrently and exercised retries with backoff against simulated API failures.",
            "Built a React and FastAPI dashboard that shows tool calls, replies and escalations. Structured logs make individual cases traceable."
        ]
    },
    {
        "slug": "label-reader",
        "highlights": [
            "Split measurement extraction into two steps: reading packaging text and identifying the requested value and unit.",
            "Used Florence-2 for OCR and normalized its output before passing the text to the extraction model.",
            "Fine-tuned T5-base to recognize quantities such as weight, volume and dimensions in noisy OCR text.",
            "Reached an F1 score of 0.75 on the project’s evaluation dataset for quantity extraction.",
            "Exported predictions as CSV rows with standardized units and an empty value when no measurement was found."
        ]
    },
    {
        "slug": "fuel-route",
        "title": "Fuel Route Optimizer",
        "category": "API development",
        "summary": "A Django API that plans refuelling stops and estimates fuel spend along a US driving route.",
        "stack": [
            "Django",
            "Django REST Framework",
            "NumPy",
            "Leaflet"
        ],
        "repository": "https://github.com/Bhagawat8/django-fuel-route-optimizer",
        "problem": "The cheapest station on a route may be beyond the vehicle’s remaining range. The purchase at one stop changes the options at the next.",
        "approach": "The service obtains a route, narrows the candidate stations to its corridor, then computes purchase quantities under the vehicle’s range constraint.",
        "limitation": "Results are estimates based on the station price dataset and the assumed fuel economy.",
        "highlights": [
            "Translated a 500-mile range and 10 miles per gallon into fuel constraints the optimizer checks at each stop.",
            "Preprocessed station coordinates offline so planning a trip does not require a geocoding call for every station.",
            "Filtered stations near the chosen route, then looked ahead to cheaper reachable stops when deciding how much fuel to buy.",
            "Separated the fuel calculation from Django and HTTP so route scenarios can be tested without a routing provider.",
            "Returned itemized fuel costs and GeoJSON markers from the API, with a Leaflet map for inspecting the proposed stops."
        ]
    },
    {
        "slug": "scheme-search",
        "highlights": [
            "Collected eligibility rules, benefits and application instructions from India’s MyScheme portal into a searchable dataset.",
            "Kept each scheme together as one document so a retrieved eligibility rule stays attached to its source.",
            "Encoded questions and scheme records with BGE-M3, then retrieved matching documents from Chroma.",
            "Persisted the embeddings across sessions so returning users can search without rebuilding the index.",
            "Passed the retrieved records to Falcon and displayed their source passages alongside each answer in Streamlit."
        ]
    },
    {
        "slug": "freight-rates",
        "title": "Freight Rate Prediction",
        "category": "Applied machine learning",
        "summary": "A freight pricing model evaluated on future months and on cities held out of training.",
        "stack": [
            "Python",
            "LightGBM",
            "Ridge regression",
            "Jupyter"
        ],
        "repository": "https://github.com/Bhagawat8/SpotterAI-Freight-Rate-Prediction-Challenge",
        "problem": "A model that fits familiar routes can still give poor quotes in a new city or a later month.",
        "approach": "A linear model captures the time trend. Gradient-boosted trees learn the remaining variation from shipment and route features.",
        "limitation": "The recorded errors are from internal holdouts. The 12,000 future loads supplied for prediction were unlabeled.",
        "highlights": [
            "Audited 48,000 labeled shipments for data-quality issues and checked which inputs would be available when quoting a new load.",
            "Identified a quote signal whose relationship to price changed by month. Removing it reduced August mean absolute error from $99.30 to $63.56 in the documented comparison.",
            "Combined a Ridge time trend with LightGBM to model residual differences in shipment and route characteristics.",
            "Tested later-month performance separately from unseen-city performance. The project reports mean absolute errors of $42.75 and $37.97 on those respective holdouts.",
            "Generated predictions for 12,000 unlabeled loads and a 31-day fixed-lane chart to inspect how the quoted rate changed over time."
        ]
    },
    {
        "slug": "atlas",
        "title": "ATLAS Document Search",
        "category": "Full-stack development",
        "summary": "A document workspace where a reader can follow a generated answer back to the exact PDF page.",
        "stack": [
            "FastAPI",
            "React",
            "PostgreSQL",
            "Redis",
            "Pinecone"
        ],
        "repository": "https://github.com/Bhagawat8/AI-Document-Intelligence-Platform",
        "problem": "Reviewing a generated summary is difficult when its supporting passage is buried somewhere in a long document.",
        "approach": "The ingestion worker preserves page metadata. The chat interface carries those references through retrieval and into a clickable PDF preview.",
        "limitation": "Citation links let readers check a claim. An answer’s completeness still depends on the text successfully extracted and retrieved.",
        "highlights": [
            "Moved document ingestion into a Redis-backed worker queue so parsing and embedding can run outside the upload request.",
            "Preserved PDF page numbers during extraction and stored the resulting chunks in PostgreSQL.",
            "Indexed vectors in user-specific Pinecone namespaces so retrieval stays within the selected document collection.",
            "Streamed model responses through FastAPI and added a local passage-matching fallback for provider outages or rate limits.",
            "Connected inline citations to a React PDF preview that opens directly at the cited page."
        ]
    },
    {
        "slug": "conveyor-monitor",
        "title": "Conveyor Monitor",
        "category": "Computer vision",
        "summary": "A CPU-first monitoring system that measures belt speed, tracks packages and counts items crossing a gate.",
        "stack": [
            "Python",
            "FastAPI",
            "SQLite",
            "ONNX Runtime"
        ],
        "repository": "https://github.com/Bhagawat8/cctv-conveyor-speed-counter",
        "problem": "A moving belt and a sliding or jammed package can have different speeds. Treating them as one signal can hide a stoppage.",
        "approach": "The monitor calibrates the camera against the belt plane, estimates belt motion from exposed texture and maintains an independent track for each item.",
        "limitation": "A fixed camera and a calibrated belt plane are prerequisites for interpreting motion in centimetres per second.",
        "highlights": [
            "Mapped a four-corner camera calibration into real-world coordinates to report speeds in centimetres per second.",
            "Estimated belt speed from visible belt texture independently of each package’s movement.",
            "Combined Kalman tracking with a directional gate to count a package once when it passes.",
            "Handled jams by protecting stationary packages from being absorbed into the background model.",
            "Exposed counts, speeds and alerts in a FastAPI dashboard and retained measurements for later inspection."
        ]
    },
    {
        "slug": "property-finder",
        "highlights": [
            "Built a Streamlit workflow that estimates a property’s price from location, size, age and amenities.",
            "Trained a gradient-boosting model on log-transformed prices to model differences across the price range.",
            "Filtered homes by budget and bedroom count before ranking similar listings with cosine similarity.",
            "Added maps and price-distribution charts so visitors can explore relationships between location, features and price.",
            "Presented price estimates and comparable homes in separate views so buyers can inspect both outputs."
        ]
    },
    {
        "slug": "cube-solver",
        "title": "CubeSolver-X",
        "category": "Algorithms",
        "summary": "A Python search engine that solves a scrambled cube and shows the sequence one move at a time.",
        "stack": [
            "Python",
            "Matplotlib"
        ],
        "repository": "https://github.com/Bhagawat8/Rubik-s-Cube-Solver-Visualizer",
        "problem": "A solution must be short enough to follow and valid when every move is replayed on the original scramble.",
        "approach": "The engine translates sticker positions into a representation of the cube pieces, searches in stages and exposes intermediate states for inspection.",
        "limitation": "The visualizer demonstrates the move sequence. Solution length and search time depend on the input and search strategy.",
        "highlights": [
            "Represented a cube both as 54 visible stickers and as corner and edge pieces for the solver.",
            "Used a two-stage heuristic search to narrow the set of candidate move sequences.",
            "Used compressed precomputed tables to avoid repeating work during the search.",
            "Exposed scramble, solve and verification functions so a returned move sequence can be checked against the starting state.",
            "Added step-by-step ASCII output and optional 2D and 3D animations to make the algorithm’s decisions visible."
        ]
    },
    {
        "slug": "diffusion-inference",
        "title": "Stable Diffusion in PyTorch",
        "category": "ML engineering",
        "summary": "An implementation of text-to-image and image-to-image inference using pretrained diffusion weights.",
        "stack": [
            "PyTorch",
            "Python",
            "NumPy"
        ],
        "repository": "https://github.com/Bhagawat8/Stable_diffusion_implementation_in_pytorch",
        "problem": "An image-generation API hides how a prompt becomes pixels. This project makes each inference stage inspectable.",
        "approach": "The pipeline encodes text, initializes a latent image, iteratively predicts and removes noise, then decodes the result into pixels.",
        "limitation": "This is an inference implementation using pretrained weights. Its scope is the generation pipeline.",
        "highlights": [
            "Connected CLIP text encoding, a conditional U-Net, DDPM sampling and VAE decoding in one PyTorch generation pipeline.",
            "Performed denoising in a 64 × 64 latent grid before decoding a 512 × 512 image.",
            "Supported two starting points: random noise for a text prompt and an encoded source image for image-to-image generation.",
            "Exposed classifier-free guidance strength and sampling steps so a caller can compare how settings affect an output.",
            "Accepted a random seed to make comparisons between inference runs easier to reproduce."
        ]
    }
]


def populate(apps, schema_editor):
    project_model = apps.get_model("catalog", "Project")
    for position, record in enumerate(PROJECTS):
        fields = dict(record, position=position)
        slug = fields.pop("slug")
        if "title" in fields:
            project_model.objects.update_or_create(slug=slug, defaults=fields)
        else:
            project_model.objects.filter(slug=slug).update(**fields)


def restore_catalog(apps, schema_editor):
    project_model = apps.get_model("catalog", "Project")
    project_model.objects.filter(slug__in=[p["slug"] for p in PROJECTS if "title" in p]).delete()
    for position, slug in enumerate(["scheme-search", "label-reader", "property-finder"]):
        project_model.objects.filter(slug=slug).update(position=position)


class Migration(migrations.Migration):
    dependencies = [("catalog", "0002_seed_projects")]
    operations = [
        migrations.AddField(model_name="project", name="highlights", field=models.JSONField(default=list)),
        migrations.RunPython(populate, restore_catalog),
    ]
