from django.db import migrations


PROJECTS = [
    {
        "slug": "scheme-search",
        "title": "Scheme Search",
        "category": "Language models",
        "summary": "A question-and-answer tool that finds relevant Indian government schemes and shows the source behind each answer.",
        "stack": ["Python", "LangChain", "Chroma", "Streamlit"],
        "problem": "A question about eligibility can span several scheme listings. Searching by the name of a scheme is difficult when you only know what help you need.",
        "approach": "Keep each scheme as one document so its benefits, eligibility rules and source stay together. Embed the question with BGE-M3, find related documents in Chroma and pass them to Falcon to compose a response. Streamlit presents the answer alongside the retrieved context.",
        "limitation": "Retrieval depends on the indexed snapshot. A visitor needs to check the official scheme page for current rules before applying.",
        "repository": "https://github.com/Bhagawat8/Government-Scheme-QnA-using-RAG-on-MyScheme-Portal",
    },
    {
        "slug": "label-reader",
        "title": "Label Reader",
        "category": "Computer vision",
        "summary": "A two-stage pipeline that reads product images and extracts quantities such as weight, volume and dimensions.",
        "stack": ["Python", "Florence-2", "T5", "Transformers"],
        "problem": "Product measurements often appear only on packaging. A usable catalogue needs a number and unit even when the label is an image.",
        "approach": "Florence-2 reads the text in a product image. After text cleanup, a fine-tuned T5 model identifies the requested measurement and formats it as a value and unit for CSV output.",
        "limitation": "Text recognition is an upstream dependency. A missed decimal point can change the extracted measurement, making OCR output the first place to inspect a bad result.",
        "repository": "https://github.com/Bhagawat8/Image-Based-Quantity-Extraction-System",
    },
    {
        "slug": "property-finder",
        "title": "Property Finder",
        "category": "Machine learning",
        "summary": "A property explorer that estimates prices and suggests similar homes from a buyer’s preferences.",
        "stack": ["Python", "scikit-learn", "XGBoost", "Streamlit"],
        "problem": "A buyer needs to compare listings on more than price. Size, bedroom count, location and amenities all affect which alternatives are worth a look.",
        "approach": "A gradient-boosting pipeline estimates price from property features. A separate recommendation step filters for buyer preferences, then uses cosine similarity to find properties with comparable attributes.",
        "limitation": "Price estimates depend on the market represented in the dataset. Similarity can surface comparable listings, but it cannot verify their availability.",
        "repository": "https://github.com/Bhagawat8/Real-Estate-Price-Prediction-and-Recommendation-App",
    },
]


def seed(apps, schema_editor):
    model = apps.get_model("catalog", "Project")
    for position, project in enumerate(PROJECTS):
        model.objects.create(position=position, **project)


def unseed(apps, schema_editor):
    apps.get_model("catalog", "Project").objects.filter(slug__in=[p["slug"] for p in PROJECTS]).delete()


class Migration(migrations.Migration):
    dependencies = [("catalog", "0001_initial")]
    operations = [migrations.RunPython(seed, unseed)]
