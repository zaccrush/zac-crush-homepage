# CLAUDE.md

Personal site for **Zac Crush** — combat sports broadcaster, storyteller, host. Deployed at zaccrush.com from this repo via Netlify (push to `main` ships). No build step.

## What's here
- `index.html` — homepage: header (Signal Box mark + name + tabs), the brand reel, footer (socials, Crush Combat, East ≠ West). All CSS/JS inline, system fonts, no frameworks.
- `the-jungle-grind/index.html` — tab **02 The Jungle Grind**: hero + trailer, feature film, "Play all" (uploads playlist `UUSsgHh7QJRJZFD9Rp3LqFVQ`, auto-updates), map of Banlung (13.7428125, 106.9898125), every Short in a filterable grid with a lightbox player, follow links. Share card: `assets/og/the-jungle-grind-og.png`.
- Header tabs live in BOTH pages (`<nav class="tabs">`) — change them together; `aria-current="page"` marks the active tab.
- `assets/video/zac-crush-brand-reel.mp4` + `-poster.jpg` — the reel. The page shows a branded "Signal incoming" slate if the MP4 is missing or can't play.
- `assets/og/zac-crush-og.png` — 1200×630 share card.
- `favicon.svg` / `favicon.ico` / `apple-touch-icon.png` / `icon-192.png` / `icon-512.png` — from logo **02 Tally App Badge**.
- `robots.txt`, `sitemap.xml` (with video extension), `site.webmanifest`, `_redirects` (old Crush Combat Agency pages → `/` 301), `_headers`, `404.html`.

## Brand tokens (01 — SIGNAL suite)
Pitch Black `#050505` · Signal Gold `#E5B84B` · Tally Red `#EE2B2B` · Warm Cream `#F5F0E6`. Heavy sans for the name, monospace caps for HUD labels.

## Swapping the reel
Encode for web, then replace the two files (keep the names, or update index.html, sitemap.xml and the JSON-LD together):

    ffmpeg -i reel.mp4 -c:v libx264 -preset slow -crf 23 -profile:v high -pix_fmt yuv420p -vf scale=1920:-2 -c:a aac -b:a 128k -movflags +faststart assets/video/zac-crush-brand-reel.mp4
    ffmpeg -ss 3 -i reel.mp4 -frames:v 1 -q:v 3 assets/video/zac-crush-brand-reel-poster.jpg

If the duration changes, update `PT24S` in the JSON-LD, `video:duration` in sitemap.xml and the `00:24` label.

## Adding a new Jungle Grind short
Copy the first `<li>` in `#grid` on `the-jungle-grind/index.html`, swap the video ID (3 places: href, data-id, thumbnail URL), title, `data-tag` (`team` | `life` | `road`) and the episode number, then bump the counts (chips, kicker, stats, og/twitter description, ItemList in the JSON-LD). The "Play all" player picks up new uploads on its own.
