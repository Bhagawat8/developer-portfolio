from django.db import migrations


# Match the seeded copy before updating so a manually edited record stays intact.
COPY = [
    ("support-agent",
     "Apex Support Agent",
     "A support agent that checks orders, applies refund rules and escalates cases it cannot resolve.",
     "Apex Autonomous Support Agent",
     "An AI agent checks order history and refund policies, drafts customer replies and sends exceptions to a human reviewer. A dashboard shows how it reached each decision."),
    ("label-reader",
     "Label Reader",
     "A two-stage pipeline that reads product images and extracts quantities such as weight, volume and dimensions.",
     "Product Label Measurement Extraction",
     "This system reads product photos and turns printed weights, volumes and dimensions into standardized values for a catalogue. A fine-tuned T5 model reached 0.75 F1 on the evaluation dataset."),
    ("fuel-route",
     "Fuel Route Optimizer",
     "A Django API that plans refuelling stops and estimates fuel spend along a US driving route.",
     "Fuel Route Optimizer",
     "Drivers enter a US route and get a map of suggested fuel stops, how much to buy at each stop and an estimated total cost. The planner accounts for tank range and fuel prices."),
    ("scheme-search",
     "Scheme Search",
     "A question-and-answer tool that finds relevant Indian government schemes and shows the source behind each answer.",
     "MyScheme Government Benefits Assistant",
     "People can ask which Indian government schemes fit their situation. The assistant searches eligibility rules and benefits, then shows the source passages behind its answer."),
    ("freight-rates",
     "Freight Rate Prediction",
     "A freight pricing model evaluated on future months and on cities held out of training.",
     "Truckload Freight Rate Prediction",
     "I used a dataset of 48,000 shipments to build and evaluate a freight pricing model. I tested predictions for later months and cities the model had never seen during training."),
    ("atlas",
     "ATLAS Document Search",
     "A document workspace where a reader can follow a generated answer back to the exact PDF page.",
     "ATLAS Document Intelligence Platform",
     "Readers can ask questions about uploaded PDFs and jump from an answer to the exact page it cites. Background workers process files while the chat stays available."),
    ("conveyor-monitor",
     "Conveyor Monitor",
     "A CPU-first monitoring system that measures belt speed, tracks packages and counts items crossing a gate.",
     "Guardex Edge Conveyor Monitoring",
     "A fixed camera tracks packages and measures conveyor speed. The dashboard shows counts and alerts when packages stop moving or slide on the belt."),
    ("property-finder",
     "Property Finder",
     "A property explorer that estimates prices and suggests similar homes from a buyer’s preferences.",
     "Real Estate Price Prediction & Recommendations",
     "Buyers can estimate a home’s price from its features and location, then compare similar properties within their budget and bedroom requirements."),
    ("cube-solver",
     "CubeSolver-X",
     "A Python search engine that solves a scrambled cube and shows the sequence one move at a time.",
     "CubeSolver-X Rubik’s Cube Solver & Visualizer",
     "The solver finds a sequence of moves for a scrambled cube, verifies the solution and plays it back step by step in 2D or 3D."),
    ("diffusion-inference",
     "Stable Diffusion in PyTorch",
     "An implementation of text-to-image and image-to-image inference using pretrained diffusion weights.",
     "Stable Diffusion Inference in PyTorch",
     "This implementation turns text prompts or source images into new images using pretrained weights. It exposes each step from text encoding to noise removal and image decoding."),
]


def update(apps, schema_editor, reverse=False):
    projects = apps.get_model("catalog", "Project").objects.using(schema_editor.connection.alias)
    for slug, title, summary, new_title, new_summary in COPY:
        if reverse:
            title, new_title = new_title, title
            summary, new_summary = new_summary, summary
        projects.filter(slug=slug, title=title, summary=summary).update(
            title=new_title, summary=new_summary
        )


def restore(apps, schema_editor):
    update(apps, schema_editor, reverse=True)


class Migration(migrations.Migration):
    dependencies = [("catalog", "0003_project_highlights")]
    operations = [migrations.RunPython(update, restore)]
