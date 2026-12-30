# Project state
Last updated: 2026-12-30, Claude (from the project's chat history, README and git log)

## What it is
Workout timer web app (single `index.html`), installable, served by GitHub Pages at https://ccliff8.github.io/Workout-app/. Public repo.

## How the owner wants to work here
- Simple and effective; phone is Android.
- Push directly to GitHub when a change is accepted.
- Never lose the history saved on the phone.

## Decisions (and why)
- GitHub Pages so it works with the Mac off.
- Own mannequin illustrations (`tools/figures.py`): copying another app's images would break copyright.
- Images are static until tapped.
- Image identifiers kept stable so saved history and custom workouts survive updates.
- Google sign-in and sync: not implemented for now.

## Done and working
- Circuit, EMOM, AMRAP; 29 illustrated exercises; filters; custom workouts; editable reps; history calendar; export and drag-and-drop import of `workout-log.md`.

## In progress / known problems
- Data lives only in the browser: export from time to time.
- Bump `CACHE` in `sw.js` when assets change, or the phone shows the old copy.

## Next step
No open request. Possible: sync or automatic backup.
