# Bhagawat Karhale — Developer Portfolio

[![CI](https://github.com/Bhagawat8/developer-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/Bhagawat8/developer-portfolio/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Live Site](https://img.shields.io/badge/Live_Site-Render-2563EB?logo=render&logoColor=white)](https://developer-portfolio-bdyn.onrender.com/)

A full-stack portfolio built with **React, TypeScript, Vite, Django 5.2, Django REST Framework, SQLite, WhiteNoise, and Waitress**. Explore three internships, **12 searchable engineering case studies** (including live demos and architecture flows), categorized technical skills, and a downloadable PDF resume served directly from the API.

![Portfolio Desktop View](docs/screenshots/home_desktop.png)

## Live Demo

- **Website:** [https://developer-portfolio-bdyn.onrender.com/](https://developer-portfolio-bdyn.onrender.com/)
- **Resume PDF:** [https://developer-portfolio-bdyn.onrender.com/api/resume/](https://developer-portfolio-bdyn.onrender.com/api/resume/)

*(Free-tier Render hosting may take ~30–45 seconds to wake after idle.)*

## Technology Stack

- **Frontend:** React, TypeScript, React Router, CSS, Vite, Lucide icons, interactive 3D canvas (`Surface.tsx`)
- **Backend:** Python, Django 5.2, Django REST Framework, typed serializers/views
- **Database:** SQLite seeded reproducibly through Django migrations (`0001`–`0007`)
- **Production & CI:** Waitress, WhiteNoise, multi-stage non-root Docker image with `/api/health/` check, Render, and GitHub Actions CI

## Project Structure

```text
developer-portfolio/
├── .github/workflows/ci.yml  CI: frontend type-check/build + Django check/migrate/test
├── src/                      React pages, components, API client, and styles
│   ├── main.tsx              App entry point, routes, and page components
│   ├── WorkPage.tsx          Experience and searchable project gallery
│   ├── AboutPage.tsx         Education, certifications, and tools
│   ├── Shared.tsx            Shared links and UI primitives
│   ├── Skills.tsx            Categorized skill list component
│   ├── Surface.tsx           Interactive 3D hero canvas
│   └── api.ts                API types and data-fetching hook
├── public/projects/          Project cover thumbnails (`<slug>.webp`)
├── docs/screenshots/         Desktop & mobile screenshots
├── catalog/                  Django app, project seed migrations, resume PDF, and API
│   ├── models.py             Project database model
│   ├── views.py              Typed REST API views, serializers, and health probe
│   ├── experience.py         Internship details
│   ├── case_studies.py       Featured project contributions & verification notes
│   ├── skills.py             Skills and work mappings
│   ├── migrations/           Schema and seed data (`0001`–`0007`)
│   └── tests.py              Backend API & catalog-integrity test suite
├── server/                   Django settings, URLs, and WSGI entry point
├── Dockerfile                Multi-stage production build (Node 24 + Python 3.14)
├── Procfile                  Web server startup command
├── requirements.txt          Pinned Python dependencies
└── LICENSE                   MIT License
```

## Quick Start

Tested with **Python 3.12+** (deployed on 3.14) and **Node.js 24**.

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
npm ci
npm run build
python manage.py migrate --noinput
waitress-serve --listen=127.0.0.1:8195 server.wsgi:application
```

Open `http://127.0.0.1:8195/`. Django and WhiteNoise serve the built React app and REST API from the same origin.

### Docker

```bash
docker build -t developer-portfolio .
docker run --rm -p 8195:8195 \
  -e DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')" \
  -e DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1" \
  developer-portfolio
```

### Local Development & Testing

```bash
# Terminal 1 — Django API
python manage.py runserver 127.0.0.1:8000

# Terminal 2 — Vite dev server (proxies /api/* to Django)
npm run dev

# Verification
npm run build
python manage.py check
python manage.py test
```

## REST API Endpoints

| Method & Path | Description |
| :--- | :--- |
| `GET /api/health/` | Liveness probe returning `{"status": "ok", "service": "developer-portfolio"}`. |
| `GET /api/profile/` | Bio, contact email, availability, education, certifications, internships, and skills. |
| `GET /api/projects/` | Project summaries (optional `?q=` search across title, stack, skills, category, and outcome). |
| `GET /api/projects/<slug>/` | Full case study including `highlights`, `pipeline`, and contribution notes (`404` if missing). |
| `GET /api/resume/` | Serves `catalog/Bhagawat-Karhale-Resume.pdf` as an attachment. |

## Mobile Preview

<p align="center">
  <img src="docs/screenshots/home_mobile.png" alt="Portfolio Mobile View" width="320" />
</p>

## Artwork & Credits

See [ARTWORK.md](ARTWORK.md) for cover artwork notes. Each case study links directly to its corresponding source repository.

## License

Licensed under the [MIT License](LICENSE).
