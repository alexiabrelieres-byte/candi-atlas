# The Candi Atlas

thecandiatlas.org — a bilingual (EN/ID) atlas of ancient Indonesian temples.

- `src/` — source page and the Indonesian translation build (`src/i18n/build.py`).
- `site/` — the built site that Netlify publishes (run `BASE=https://thecandiatlas.org python3 src/i18n/build.py`).
- `netlify/functions/` — visitor photo posts: share (`/api/visits`), list, photo, report and the owner's manage page.

Needs the environment variable `VISITS_ADMIN_KEY` (Functions scope) on Netlify.
