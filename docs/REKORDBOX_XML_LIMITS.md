# Rekordbox XML limits

The shopping page does not upload XML. These are the limits that the code enforces.

## Browser

- Original file: 50 MiB (`MAX_XML_BYTES` in the frontend).
- Library entries: 100,000.
- Playlist tracks per match: 10,000.
- Matching time budget: 20 seconds. Worker lifetime: 30 seconds.
- Parsing runs on the main thread before matching moves to the worker. A large file can pause the page.
- XML text, file paths, and cue points stay on the device.

## Legacy server upload

- Hard cap: 3 MiB.
- `REKORDBOX_MAX_XML_MB` is clamped to 1–3. Setting it to 50 or 75 does not raise the cap.
- `MAX_UPLOAD_SIZE` is also capped at 3 MiB.
- Parser: `lib/rekordbox/parser.py`. Upload route: `app.py`.
- Matching rules version on this path: 3. The browser path uses rules version 5.

An upload over the cap is rejected before the Spotify fetch.
