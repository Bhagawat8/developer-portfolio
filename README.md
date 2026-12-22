# Bhagawat Karhale’s portfolio

A React and TypeScript frontend backed by Django REST Framework and SQLite. Explore Bhagawat’s three internships, browse eleven searchable project case studies, or inspect the live REST endpoints powering the site.

**Live website:** [developer-portfolio-bdyn.onrender.com](https://developer-portfolio-bdyn.onrender.com/)

## Technology stack

- **Frontend:** React, TypeScript, React Router, CSS, Vite and Lucide icons.
- **Backend:** Python, Django and Django REST Framework.
- **Database:** SQLite, populated with project data through Django migrations.
- **Serving and deployment:** Waitress, WhiteNoise, Docker and Render.
- **Development:** OpenAI Codex was used to generate and improve code, implement features and troubleshoot issues.

## Project structure

```text
portfolio/
├── src/                      React pages, components, API client and styles
│   ├── main.tsx              App entry point, routes and page components
│   ├── WorkPage.tsx          Experience and project gallery
│   ├── AboutPage.tsx         Education, certifications and AI tools
│   ├── Shared.tsx            Shared links and interface components
│   ├── Skills.tsx            Skill list component
│   └── api.ts                API types and data-fetching hook
├── public/                   Images, project covers and site icon
├── catalog/                  Django app, project data and API
│   ├── models.py             Project database model
│   ├── views.py              API endpoints and serializers
│   ├── experience.py         Internship details
│   ├── case_studies.py       Featured project contributions
│   ├── skills.py             Skills and work mappings
│   ├── migrations/           Database schema and seed data
│   └── tests.py              Backend tests
├── server/                   Django settings, routes and WSGI entry point
├── manage.py                 Django management commands
├── index.html                Frontend HTML entry point
├── package.json              Frontend dependencies and scripts
├── requirements.txt          Python dependencies
├── Dockerfile                Production container build
└── Procfile                  Web server startup command
```

## Open the local site

Visit [Home](http://127.0.0.1:8195/), [Work](http://127.0.0.1:8195/work), [Experience](http://127.0.0.1:8195/experience), or [About](http://127.0.0.1:8195/about) on this computer. After restarting the computer, open PowerShell in this folder and run the following command. Keep the terminal open while viewing the site.

```powershell
.\.venv\Scripts\waitress-serve.exe --listen=127.0.0.1:8195 server.wsgi:application
```

## Set up a fresh copy

The project was tested with Python 3.14 and Node.js 24. Run these commands from this folder in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npm.cmd ci
npm.cmd run build
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\waitress-serve.exe --listen=127.0.0.1:8195 server.wsgi:application
```

The migrations create and populate the local database. Django and WhiteNoise serve the built React pages and their assets from the same origin as the API.

## Deploy with Docker or a PaaS host

The included [Dockerfile](Dockerfile) and [Procfile](Procfile) build the React bundle, apply migrations to populate SQLite, and launch `waitress-serve` on `$PORT` (default `8195`). Set `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS` in your hosting environment.

```powershell
docker build -t bhagawat-portfolio .
docker run -p 8195:8195 -e DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1" bhagawat-portfolio
```

## Development and testing

For live frontend edits, run Django with `.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000` in one terminal and `npm.cmd run dev` in another. Open Vite’s printed local address. Vite forwards requests under `/api/` to Django.

Run `npm.cmd run build` to type-check and bundle the frontend. Run `.\.venv\Scripts\python.exe manage.py test` for the API tests.

Restart Waitress after a new production build so WhiteNoise picks up the new asset names.

### Check the portfolio in a browser

1. Open **Home** to inspect the above-the-fold contact actions, internship snapshot cards, five featured case studies, and categorized technical skills.
2. Open **Work**, choose **AI & ML**, and search for **Chroma**. Open MyScheme Government Benefits Assistant and select **Back to projects**. Both the search text and topic should be preserved, and **Apex Autonomous Support Agent** and **ATLAS Document Intelligence Platform** should appear under **AI & ML**.
3. Select **Algorithms** with the same search. Use **Reset filters** to restore the tiered project gallery.
4. Open any case study and verify its **System architecture flow**, open **The problem / How it works / Limitations & trade-offs** sections, and bottom **Previous / Next** navigation.
5. Switch the theme and visit Home, Work, Experience, and About at both desktop and mobile widths.

## API endpoints

- `GET /api/profile/` returns bio, contact email, availability, education, certifications, internship history, and categorized skills.
- `GET /api/projects/` (optional `?q=`) returns project summaries with `topics`, `outcome`, `period`, `demo_url`, and `featured` metadata.
- `GET /api/projects/<slug>/` returns the full case study including `highlights` and `pipeline` stages (HTTP 404 for unknown slugs).
- `GET /api/resume/` serves `catalog/Bhagawat-Karhale-Resume.pdf` as an attachment.

## Code and project sources

- `src/` contains the React pages, API client, styles, and interactive 3D canvas (`Surface.tsx`).
- `src/Shared.tsx` and `src/style.css` define the shared controls, typography, illustrated frames, and light and dark palettes.
- [Artwork notes](ARTWORK.md) document the generated illustrations. Project covers follow the naming convention `public/projects/<slug>.webp`.
- `catalog/` contains the data model, API views, serializers, migrations, and tests.
- `server/` contains the Django settings, URL routing, and WSGI entry point.
- Each case study links to its source repository. The case studies describe the projects documented there.
