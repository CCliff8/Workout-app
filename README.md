# Workout app

Minimal workout timer: pick a workout, press Start, press **Lap** at the end of each round, and the app times the break and starts the next round. Finished workouts are logged to `workout-log.md` and shown in a calendar.

## Run
```
python3 server.py
```
Open the printed `http://<your-mac-ip>:8080` on your phone (same Wi-Fi). Needs only Python 3, no dependencies.

## Security notes
- The server has **no login** and listens on your local network only. Run it on trusted Wi-Fi; don't port-forward it to the internet.
- It serves only `index.html` and `/api/log`. Your log (`workout-log.md`) is git-ignored.

## License
MIT, see [LICENSE](LICENSE).
