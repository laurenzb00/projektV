# projektV / energyhub

Du entwickelst am PC → GitHub → Raspberry Pi macht nur `git pull` + Install-Skript.

## Secrets / Tokens
Passwörter, Spotify Client Secret, Hue App Key usw. gehören NICHT ins Repo.
Lege auf dem Pi eine `.env` Datei an (siehe `.env.example`).

Wenn du bisher einen Spotify-Cache hast: kopiere die Datei `.cache-spotify`
auf den Pi an den Pfad aus `SPOTIFY_CACHE_PATH`.

## Pi3 (Collector + API + Dashboard)
Pfad: `/home/laurenz2/Projekt`

```bash
cd /home/laurenz2/Projekt
cp .env.example .env
nano .env
chmod +x scripts/install_pi3.sh
./scripts/install_pi3.sh
```

## Viewer-Pi (nur Anzeige)
Pfad: `/home/laurenz/projektV`

```bash
cd /home/laurenz/projektV
chmod +x scripts/install_viewer.sh
./scripts/install_viewer.sh
sudo reboot
```

Dashboard: `http://<PI3-IP>:5000/dashboard`
