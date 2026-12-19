"""Skills tied to work samples, separate from each project's core stack."""

PROJECT_SKILLS = {
    "support-agent": ["Python", "Backend", "FastAPI", "LangGraph", "LangChain", "AI Agents",
                      "LLMs", "Generative AI", "React", "CSS", "Node.js", "Docker", "System Design"],
    "label-reader": ["Python", "Pandas", "NumPy", "Machine Learning", "Deep Learning", "NLP"],
    "fuel-route": ["Python", "Backend", "Django", "REST APIs", "NumPy", "HTML", "JavaScript",
                   "Postman", "Unit Testing", "API Testing", "GitHub", "Docker"],
    "scheme-search": ["Python", "LangChain", "RAG", "NLP", "LLMs", "Generative AI",
                      "Pandas", "NumPy", "PyTorch"],
    "freight-rates": ["Python", "Pandas", "NumPy", "Machine Learning", "EDA"],
    "atlas": ["Python", "FastAPI", "Backend", "Frontend", "TypeScript", "React", "CSS",
              "RAG", "LLMs", "Docker", "System Design"],
    "conveyor-monitor": ["Python", "OpenCV", "FastAPI", "HTML", "JavaScript", "GitHub"],
    "property-finder": ["Python", "scikit-learn", "Machine Learning", "EDA"],
    "cube-solver": ["Python"],
    "diffusion-inference": ["Python", "PyTorch", "NumPy", "Deep Learning", "Generative AI"],
}

JOB_SKILLS = {
    "Baker Hughes": ["React", "TypeScript", "C#", ".NET", "REST APIs", "GitHub", "CI/CD",
                     "Frontend", "Backend", "SDLC"],
    "123 of AI": ["Python", "SQL", "Django", "FastAPI", "REST APIs", "AWS", "LLMs", "NLP", "RAG", "Backend"],
    "Prodigal AI": ["AI Agents", "LangGraph", "Generative AI", "LLMs", "Docker", "AWS", "System Design"],
}

# Do not infer job or project experience from a general skills list.
ADDITIONAL_SKILLS = [
    "C++", "Java", "Rust", "Go", "Bash", "Spring Boot", "Next.js", "MySQL", "MCP",
    "Git", "JUnit", "Jenkins", "Kubernetes", "Jira", "Power BI",
]
