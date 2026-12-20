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
            "I built a Python pipeline that extracts 200+ engineering and manufacturing fields across 10+ document types and outputs structured JSON.",
            "I used the positions of text, tables and formulas to match values to the right labels in scanned certificates and technical reports.",
            "I built React and TypeScript features for an enterprise IoT admin portal, developed REST endpoints in C# and .NET, and fixed production issues.",
            "I used GitHub Actions as part of the team’s build and release workflow.",
        ],
    },
    {
        "company": "123 of AI",
        "role": "Machine Learning Intern",
        "period": "Oct 2025 – Jan 2026",
        "location": "Remote",
        "summary": "Built a Django & FastAPI natural-language SQL analytics platform for PostgreSQL and multi-stage AWS ML/OCR/RAG pipelines for self-hosted LLMs.",
        "highlights": [
            "I built the Django and FastAPI endpoints that let people query PostgreSQL in plain English. The endpoints routed questions, used a language model to generate SQL, and returned the query results.",
            "I built an AWS workflow for questions about documents. It classified each query, read scanned pages with OCR, and retrieved relevant passages for a self-hosted language model.",
        ],
    },
    {
        "company": "Prodigal AI",
        "role": "Generative AI Intern",
        "period": "May – Aug 2025",
        "location": "Remote",
        "summary": "Built a multi-agent LangGraph & Apache Airflow pipeline coordinating Outline, Script, and QA agents with OpenAI/Gemini over Kafka, Docker, AWS S3, and Redis.",
        "highlights": [
            "I designed how outline, scriptwriting, and quality-review agents handed off work for podcast and film scripts. I used LangGraph to coordinate the agents and Airflow to run the workflow.",
            "I built the three stages and refined the OpenAI and Gemini prompts so each stage gave the next agent the context it needed.",
            "I used Kafka for messaging, Docker for deployment, and S3 and Redis for storage in the media pipeline.",
        ],
    },
]
