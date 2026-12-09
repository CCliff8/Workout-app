# Workout app

Minimal workout timer: pick a workout, press Start, press **Lap** at the end of each round, and the app times the break and starts the next round. Circuit, EMOM and AMRAP modes, exercise photos, and a history calendar.

**Live app: https://ccliff8.github.io/Workout-app/**

## Use it
1. Open the link above in Chrome on your phone, with internet.
2. Chrome menu (⋮) → **Install app** / **Add to Home screen**.
3. Open it once from the new icon. After that it works **offline**, and your computer doesn't need to be on.

The app is hosted by GitHub Pages (served from `main`). Pushing to `main` updates it within a couple of minutes; phones pick up the new version the next time they open it online.

### Workouts
10 ready-made workouts: 8 circuits, 1 EMOM, 1 AMRAP. For circuits you set the rounds and the break; press **Lap** at the end of each round and the app runs the rest timer and starts the next round by itself. Tap an exercise to see a short photo animation of the movement.

- **Filter** the library by Push / Pull / Legs / Core / Full body / EMOM-AMRAP / Mine.
- **Change reps** on any exercise: tap the green reps in a workout (built-in defaults can always be reset).
- **Create your own workout**: pick exercises (with photos) or type your own, set reps, reorder, edit or delete later.

### History and backup
Workouts are saved **on the phone** (browser storage). Clearing the browser's site data deletes them, so export from time to time. In the History tab:
- **Export .md** shares/downloads `workout-log.md` (one line per workout).
- **Import .md** restores or merges a previously exported file. On a laptop you can drag the `.md` file onto the **Import or drag .md here** box (it lights up when you hover). Duplicates are skipped.

Your history, settings and custom workouts live in the browser's storage and are kept when the app is updated.

## Run locally
```
python3 -m http.server 8080
```
then open http://localhost:8080. No dependencies.

## Files
- `index.html` the whole app
- `sw.js`, `manifest.webmanifest`, `icon-*.png` offline + install support (bump `CACHE` in `sw.js` after adding images)
- `img/` exercise photos

## Credits
Exercise photos in `img/` come from [free-exercise-db](https://github.com/yuhonas/free-exercise-db) (public domain / Unlicense).

## License
MIT, see [LICENSE](LICENSE).
