# Playpost

Every daily game. One stop. A directory of free daily games, live at
https://dharmeshtal85-blip.github.io/playpost/

## Add a game

1. Add one entry to `games.json` (name, slug, url, category, description, how,
   minutes, phone, free). Write the description in your own words.
2. Verify the URL resolves: `curl -I -L <url>`
3. Rebuild: `python3 build.py`
4. Commit and push to `main`. GitHub Pages serves the new version in about a minute.

Categories live in `CAT_COLORS` / `CAT_BLURB` in `build.py` — add a new category
there first if a game needs one. Mark a game `"pick": true` for Editor's picks,
`"ours": true` for our own game (Milepost).
