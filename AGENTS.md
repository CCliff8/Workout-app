# Workout app

Workout timer (installable web app) served by GitHub Pages.

## Layout
- `index.html`: the whole app
- `sw.js`, `manifest.webmanifest`: offline and install support
- `img/`: illustrations, drawn by `tools/figures.py`

## Run
- `python3 -m http.server 8080`

## Rules
- Pushing to `main` updates the live app
- Bump `CACHE` in `sw.js` after adding images

See `README.md` for details.
