from typing import TypedDict


class ExperienceItem(TypedDict):
    company: str
    role: str
    period: str
    location: str
    summary: str
    highlights: list[str]


EXPERIENCE: list[ExperienceItem] = [
    {
        "company": "Baker Hughes",
        "role": "Data Science Intern",
        "period": "Feb – Aug 2026",
        "location": "Pune · On-site",
        "summary": "Built a Python/ML Document AI & layout-aware OCR pipeline extracting 200+ engineering fields across 10+ document types, plus React/TypeScript, C#/.NET REST APIs, and GitHub Actions CI/CD.",
        "highlights": [
            "Built a document extraction pipeline that turned 200+ engineering and manufacturing fields across 10+ document types into structured JSON.",
            "Used the positions of text, tables and formulas to match values with their labels in scanned certificates and technical reports.",
            "Built React and TypeScript features for an enterprise IoT admin portal and developed REST endpoints for its C# and .NET backend.",
            "Fixed production issues in the portal and used GitHub Actions in the team’s build and release workflow.",
        ],
    },
    {
        "company": "123 of AI",
        "role": "Machine Learning Intern",
        "period": "Oct 2025 – Jan 2026",
        "location": "Remote",
        "summary": "Built a Django & FastAPI natural-language SQL analytics platform for PostgreSQL and multi-stage AWS ML/OCR/RAG pipelines for self-hosted LLMs.",
        "highlights": [
            "Built a Django and FastAPI analytics platform that let people query PostgreSQL by asking a question in plain English.",
            "Developed REST endpoints that routed each question, generated SQL with a language model and returned the database results.",
            "Built AWS workflows for document questions. The pipeline classified queries, read scanned text with OCR and retrieved passages for a self-hosted language model.",
        ],
    },
    {
        "company": "Prodigal AI",
        "role": "Generative AI Intern",
        "period": "May – Aug 2025",
        "location": "Remote",
        "summary": "Built a multi-agent LangGraph & Apache Airflow pipeline coordinating Outline, Script, and QA agents with OpenAI/Gemini over Kafka, Docker, AWS S3, and Redis.",
        "highlights": [
            "Designed a workflow for podcast and movie scripts using LangGraph for agent coordination and Airflow for orchestration.",
            "Developed outline, script and quality-review agents. Refined OpenAI and Gemini prompts so each stage produced material the next agent could use.",
            "Used Kafka for messaging, Docker for deployment, and S3 and Redis for storage within the media pipeline.",
        ],
    },
]
