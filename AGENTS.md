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

## Sessions
- At start, read `STATE.md`.
- After each significant task, and on `end-sesh`, rewrite `STATE.md`: the whole current state, not a log.
- For a non-trivial feature, write a spec first (`write-feature-spec`, saved in `specs/`) and code only after approval.
- If an idea is approved but not built now, add it to `BACKLOG.md` (template in `myskills/templates/`). Before building a backlog item, check its status, the commits (`git log --grep <ID>`) and the code. When done, set it to `fatta` and put the ID in the commit message.

## Checks
Run before saying a task is done: `node --check sw.js` (no tests; check `index.html` in a browser); lint: `npx --yes oxlint@1.100.0 -D correctness -A no-useless-escape -A no-unused-expressions -A no-useless-spread sw.js`.

## Safety
- Never force-push.
- Never delete anything outside this project.
- Never commit or print secrets (`.env`, tokens, credential files, personal data).
