# Bhagawat Karhale’s portfolio

A React and TypeScript frontend backed by Django REST Framework and SQLite. Explore Bhagawat’s three internships, browse ten searchable project case studies, or send requests through the API Lab.

## Open the local site

Visit [Home](http://127.0.0.1:8195/), [Work](http://127.0.0.1:8195/work) or [About](http://127.0.0.1:8195/about) on this computer. After restarting the computer, open PowerShell in this folder and run the following command. Keep the terminal open while viewing the site.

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

## Development and testing

For live frontend edits, run Django with `.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000` in one terminal and `npm.cmd run dev` in another. Open Vite’s printed local address. Vite forwards requests under `/api/` to Django.

Run `npm.cmd run build` to type-check and bundle the frontend. Run `.\.venv\Scripts\python.exe manage.py test` for the API tests.

Restart Waitress after a new production build so WhiteNoise picks up the new asset names.

### Check the portfolio in a browser

1. Open Work and expand an internship to see its location and contributions. Select **Full experience** to compare all three roles.
2. Select **Browse projects**, choose **AI & ML** and search for **Chroma**. Open MyScheme Government Benefits Assistant and select **Back to projects**. Both the search text and topic should be preserved.
3. Select **Algorithms** with the same search. Use **Reset filters** to restore all ten projects.
4. Switch the theme and visit Home and About. Each illustration should change with the theme. On Home, change **Rotate form** to redraw the 3D knot.
5. Repeat at a phone width and check that the gallery fits one column and the navigation stays visible.

## Follow a request through the stack

1. Open **API Lab**, select **Projects**, enter **Chroma**, and click **Run request**.
2. The browser requests `GET /api/projects/?q=Chroma`. Django searches the project title, category, summary, and stack in SQLite.
3. The serializer returns the matching MyScheme Government Benefits Assistant summary as JSON. The lab displays the actual HTTP status, elapsed time, and response body.
4. Open **Work** and search for the same term. The project index uses the same endpoint. Selecting its card loads the longer case study from `GET /api/projects/scheme-search/`.

The profile endpoint is `GET /api/profile/`. The project endpoints are read-only. Unknown slugs return HTTP 404, and a search with no matches returns an empty array.

## Code and project sources

- `src/` contains the React pages, API client, styles, and interactive canvas.
- `src/Shared.tsx` and `src/style.css` define the shared controls, typography, illustrated frames and light and dark palettes.
- [Artwork notes](ARTWORK.md) document the generated illustrations. Project covers follow the naming convention `public/projects/<slug>.webp`.
- `catalog/` contains the data model, API views, serializers, migrations, and tests.
- `server/` contains the Django settings, URL routing, and WSGI entry point.
- Each case study links to its source repository. The case studies describe the projects documented there. The API Lab runs this portfolio’s Django API.

OpenAI Codex was used to build the interface and backend, turn repository documentation into case studies, test the endpoints and browser flows, and refine the mobile layout.
