# SPINLAB API

YouTube Music backend for SPINLAB DJ app. Provides quota-free search, recommendations and metadata using ytmusicapi.

## Endpoints

- `GET /health` — health check
- `GET /search?q=query&limit=8` — search YouTube Music
- `GET /recommendations?videoId=xxx&limit=10` — get recommendations for a track
- `GET /metadata?videoId=xxx` — get track metadata

## Deploy on Render

1. Push this folder to a new GitHub repo called `spinlab-api`
2. Go to render.com → New → Web Service
3. Connect your GitHub repo
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `gunicorn main:app`
6. Click Deploy — takes about 2 minutes
7. Copy the URL (e.g. https://spinlab-api.onrender.com)
8. Paste it into SPINLAB ⚙ Settings → SPINLAB API URL → Save

## Notes

- No API keys required — uses ytmusicapi which reverse-engineers YouTube Music
- Free Render tier spins down after 15 mins inactivity — first request may be slow
- Upgrade to Render paid tier ($7/mo) to keep it always on
