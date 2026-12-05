# Playlist Shopper backend

FastAPI service that reads a public Spotify playlist for Playlist Shopper. The browser compares that playlist with a rekordbox XML locally. This service does not receive the XML on the normal path.

Agent development rules: [AGENTS.md](AGENTS.md). Product rules: [docs/PROJECT_RULES.md](docs/PROJECT_RULES.md).

## What this service does

- `GET /api/playlist` loads a Spotify playlist with client credentials and returns track metadata.
- Track `duration_ms` is copied only when Spotify sends a positive whole number of milliseconds. Missing, zero, or non-numeric values stay `null`. The service does not invent a duration.
- `GET /health` and `HEAD /health` are the process health checks.
- Apple Music requests are rejected. Apple Music is not part of the current product.

## What the browser does instead

The website fetches playlist JSON, then parses and matches the selected rekordbox XML in the browser. Library states are:

- Not in XML
- Matches XML, or confirmed by the listener
- Needs review
- Not checked

The browser matcher is rules version 5. A missing artist, soundtrack subtitle, explicit version difference, or duration difference greater than 2 seconds (only when both sides have a duration) stays in review. An ISRC match is not changed by duration alone. Duration by itself never confirms ownership. A saved browser result with no duration stays that way if only the XML is checked again. Duration becomes available after the Spotify playlist is fetched again, and only for tracks whose response included it.

## Legacy XML endpoints

These routes are still mounted and are still proxied by the frontend. The current page does not call them.

| Route | Behavior |
| --- | --- |
| `POST /api/playlist-with-rekordbox` | Reads a server-side XML path. Disabled in production. |
| `POST /api/playlist-with-rekordbox-upload` | Accepts an uploaded XML and matches it on the server. |
| `POST /api/match-snapshot-with-xml` | Matches an uploaded XML against a posted playlist snapshot. |

Server matching is rules version 3. It does not apply the browser's version 5 review recovery. The upload ceiling is 3 MiB (`MAX_UPLOAD_SIZE` and `REKORDBOX_MAX_XML_MB` cannot raise it). In production the backend rejects `/api/*` unless `x-backend-token` matches `BACKEND_PROXY_TOKEN`. The frontend proxy adds that header from its own environment. The browser does not send the token.

Do not point the shopping flow at these routes. Removing them, or porting version 5 onto them, needs a separate compatibility decision.

## Local development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
export SPOTIFY_CLIENT_ID="your_id"
export SPOTIFY_CLIENT_SECRET="your_secret"
uvicorn app:app --host 127.0.0.1 --port 8000
```

Tests:

```bash
python -m pytest
```

Set Spotify credentials in the Render dashboard, not in the repository. `SPOTIFY_MARKET` defaults to `JP,US,GB`.

## Deployment

Render starts `uvicorn app:app`. The public website is https://www.playlistshopper.com/. The frontend proxies playlist requests to this API.
