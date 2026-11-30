# Workout app

Minimal workout timer: pick a workout, press Start, press **Lap** at the end of each round, and the app times the break and starts the next round. Circuit, EMOM and AMRAP modes, exercise photos, and a history calendar.

## Use it
Open the GitHub Pages link on your phone and choose "Install app" / "Add to Home screen". After the first visit it works **offline**.

Workouts are saved **on the phone** (browser storage). In the History tab:
- **Export .md** shares/downloads `workout-log.md` (one line per workout).
- **Import .md** restores or merges a previously exported file.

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
