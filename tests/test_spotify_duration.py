"""Public playlist responses keep a Spotify duration only when the provider sent one."""

from __future__ import annotations

import os
from unittest.mock import Mock, patch

from fastapi.testclient import TestClient

import app as app_module
import core

PLAYLIST_ID = "DuraTionTestPlaylist01"


def _track(name: str, duration: object | None = None) -> dict:
    track = {
        "name": name,
        "artists": [{"name": "Artist"}],
        "album": {"name": "Album"},
        "is_local": False,
    }
    if duration is not None:
        track["duration_ms"] = duration
    return {"track": track}


def test_public_playlist_keeps_only_a_supplied_positive_duration():
    client = Mock()
    client.playlist.return_value = {
        "id": PLAYLIST_ID,
        "name": "Public",
        "external_urls": {
            "spotify": f"https://open.spotify.com/playlist/{PLAYLIST_ID}"
        },
        "owner": {"id": "someone"},
    }
    client.playlist_tracks.return_value = {
        "total": 5,
        "next": None,
        "items": [
            _track("Long", 240000),
            _track("Missing"),
            _track("Zero", 0),
            _track("Text", "180000"),
            _track("Flag", True),
        ],
    }
    with (
        patch.object(core, "get_spotify_client", return_value=client),
        patch.dict(os.environ, {"APP_ENV": "test", "BACKEND_PROXY_TOKEN": ""}),
    ):
        response = TestClient(app_module.app).get(
            "/api/playlist", params={"url": PLAYLIST_ID}
        )

    assert response.status_code == 200
    fields = client.playlist_tracks.call_args.kwargs["fields"]
    assert "duration_ms" in fields
    by_title = {
        track["title"]: track["duration_ms"] for track in response.json()["tracks"]
    }
    assert by_title == {
        "Long": 240000,
        "Missing": None,
        "Zero": None,
        "Text": None,
        "Flag": None,
    }
    assert 180000 not in by_title.values()
