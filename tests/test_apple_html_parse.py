import json

from core import _parse_apple_html_payload, build_store_links


def test_apple_html_extracts_embedded_json_without_css_selectors():
    payload = {
        "playlistName": "Night",
        "items": [
            {
                "name": "Original Mix",
                "artistName": "Ada",
                "albumName": "Club",
            }
        ],
    }
    html = (
        "<html><head><title>Ignored</title>"
        '<template><p class="decoy">Hidden</p></template>'
        '<script id="__NEXT_DATA__" type="application/json">'
        f"{json.dumps(payload)}</script></head><body></body></html>"
    )
    parsed = _parse_apple_html_payload(html, "https://music.apple.com/playlist/demo")
    assert parsed is not None
    assert parsed["playlist"]["name"] == "Night"
    assert parsed["items"][0]["track"]["name"] == "Original Mix"
    assert parsed["items"][0]["track"]["artists"][0]["name"] == "Ada"


def test_store_links_are_search_urls():
    links = build_store_links("Original Mix", "Ada", isrc="USAAA0000001")
    assert links["beatport"].startswith("https://www.beatport.com/search?q=")
    assert "Original+Mix" in links["beatport"]
    assert links["bandcamp"].startswith("https://bandcamp.com/search?q=")
    assert "Original+Mix" in links["bandcamp"]
    assert "USAAA0000001" in links["itunes"]
