# Project state
Last updated: 2026-12-30, Claude (built from README, git history and journal, not from past chats)

## What it is
Workout timer, installable web app in a single `index.html`, served by GitHub Pages.

## Decisions (and why)
- Data stays in the phone's browser storage; export to Markdown is the backup.
- Pushing to `main` updates the live app; bump `CACHE` in `sw.js` after adding images.

## Done and working
- Circuit, EMOM and AMRAP, 10 workouts plus custom ones, history calendar, import/export, illustrations.

## In progress / known problems
- No automatic backup: clearing site data loses the history.

## Next step
Not defined by the owner.
