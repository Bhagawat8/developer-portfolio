"""Skills tied to work samples, separate from each project's core stack."""

PROJECT_SKILLS = {
    "seatrush": [
        "Java", "Spring Boot", "Backend", "Frontend", "React", "TypeScript", "CSS",
        "PostgreSQL", "Flyway", "REST APIs", "LangChain4j", "ONNX Runtime",
        "Docker", "GitHub Actions", "CI/CD", "JUnit", "Playwright", "System Design",
    ],
    "weather-routing": [
        "Python", "Backend", "Frontend", "Django", "Django REST Framework", "REST APIs",
        "React", "TypeScript", "CSS", "HTML", "Docker", "GitHub Actions", "CI/CD",
        "Playwright", "Unit Testing", "System Design",
    ],
    "support-agent": [
        "Python", "Backend", "FastAPI", "LangGraph", "LangChain", "AI Agents",
        "LLMs", "Generative AI", "React", "CSS", "Node.js", "Docker", "System Design",
    ],
    "label-reader": [
        "Python", "Pandas", "NumPy", "Machine Learning", "Deep Learning", "NLP", "Transformers",
    ],
    "fuel-route": [
        "Python", "Backend", "Django", "Django REST Framework", "REST APIs", "NumPy",
        "HTML", "JavaScript", "Leaflet", "Postman", "Unit Testing", "API Testing",
        "GitHub", "Docker",
    ],
    "scheme-search": [
        "Python", "LangChain", "Chroma", "RAG", "NLP", "LLMs", "Generative AI",
        "Pandas", "NumPy", "PyTorch", "Streamlit",
    ],
    "freight-rates": [
        "Python", "LightGBM", "Pandas", "NumPy", "Machine Learning", "EDA",
    ],
    "atlas": [
        "Python", "FastAPI", "Backend", "Frontend", "TypeScript", "React", "CSS",
        "PostgreSQL", "Redis", "Pinecone", "RAG", "LLMs", "Docker", "System Design",
    ],
    "conveyor-monitor": [
        "Python", "OpenCV", "ONNX Runtime", "FastAPI", "SQLite", "HTML", "JavaScript", "GitHub",
    ],
    "property-finder": [
        "Python", "scikit-learn", "XGBoost", "Streamlit", "Machine Learning", "EDA",
    ],
    "cube-solver": ["Python"],
    "diffusion-inference": ["Python", "PyTorch", "NumPy", "Deep Learning", "Generative AI"],
}

JOB_SKILLS = {
    "Baker Hughes": [
        "Python", "Machine Learning", "Document AI", "OCR", "React", "TypeScript",
        "C#", ".NET", "REST APIs", "GitHub", "GitHub Actions", "CI/CD",
        "Frontend", "Backend", "SDLC",
    ],
    "123 of AI": [
        "Python", "Machine Learning", "LLMs", "RAG", "NLP", "OCR", "Django",
        "FastAPI", "PostgreSQL", "SQL", "REST APIs", "AWS", "Backend",
    ],
    "Prodigal AI": [
        "Python", "AI Agents", "LangGraph", "Generative AI", "LLMs", "OpenAI",
        "Gemini", "Apache Airflow", "Kafka", "Docker", "AWS", "AWS S3",
        "Redis", "System Design",
    ],
}

# Coursework and team-workflow exposure separate from project/internship work samples.
ADDITIONAL_SKILLS = [
    "C++", "Rust", "Go", "Bash", "Next.js", "Laravel",
    "Alpine.js", "MySQL", "Linux", "Git", "Jenkins", "Kubernetes",
    "Jira", "Agile", "Scrum", "MCP", "MLOps",
]

CORE_SKILL_GROUPS = [
    {
        "label": "AI, ML & Data",
        "items": [
            "Machine Learning", "PyTorch", "LangGraph", "LangChain", "AI Agents",
            "RAG", "LLMs", "OpenAI", "Gemini", "OCR", "Document AI", "OpenCV",
            "ONNX Runtime", "scikit-learn", "LightGBM", "XGBoost", "Pandas",
            "NumPy", "Transformers", "Pinecone", "Chroma",
        ],
    },
    {
        "label": "Backend & APIs",
        "items": [
            "Python", "Django", "Django REST Framework", "FastAPI", "Java", "Spring Boot",
            "C#", ".NET",
            "PostgreSQL", "SQLite", "SQL", "Redis", "Kafka", "Apache Airflow",
            "Node.js", "REST APIs", "Docker", "Postman", "API Testing", "Unit Testing",
            "System Design",
        ],
    },
    {
        "label": "Frontend & Cloud",
        "items": [
            "React", "TypeScript", "JavaScript", "AWS", "AWS S3", "GitHub",
            "GitHub Actions", "CI/CD", "Streamlit", "Leaflet", "HTML", "CSS",
        ],
    },
]
