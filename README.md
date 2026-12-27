# podcast-feeds

Podcast feeds for HJU Radio Classics, Couch Command and There Are Four Hosts!

Audio is stored on Archive.org. Each show has a `show.json` and a cover; `build_feed.py` turns them into `feed.xml`.

Each episode has a `release` time. A small job (`.github/workflows/release.yml`) runs every morning and puts out any episode whose time has passed. `"release": null` means the episode is waiting for a date.
