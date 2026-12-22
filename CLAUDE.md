# CLAUDE.md

Personal site for **Zac Crush** — combat sports broadcaster, storyteller, host. Deployed at zaccrush.com from this repo via Netlify (push to `main` ships). No build step.

## What's here
- `index.html` — homepage: header (Signal Box mark + name + tabs), first screen = H1 headline block (`.intro`: name, "Combat sports broadcaster & host in Southeast Asia", lede, Book/Work buttons, proof line; the page's only H1, marked speakable in JSON-LD) beside the brand reel on wide screens and above it on phones/tablets, then a scrolling showcase: 02 The record (stat strip), 03 The work (6 cards → /work/ anchors), 04 Watch (click-to-load Jungle Grind upload playlist + platform links), 05 Press & partners, 06 Bookings. Footer (socials, Crush Combat, East ≠ West). All CSS/JS inline, system fonts, no frameworks.
- `work/index.html` — tab **02 Work**: every project as a numbered case file (`#competitor`, `#vietnam-grappling-podcast`, `#superfights`, `#gods-of-martial-arts`, `#on-the-mic`, `#kf-arena`, `#the-jungle-grind`, `#next`), press, worked-with grid, booking CTA. JSON-LD: CollectionPage + ItemList of the projects (PodcastSeries, EventSeries, SportsEvent, Project) + press nodes. Share card: `assets/og/zac-crush-work-og.png`. Add new projects here first, then the homepage cards, llms.txt and llms-full.txt. The GMA case embeds Beyond The Fight Ep. 7 and Ep. 10 (`#beyond-the-fight`) from the GMA Origins Archive channel, because the copies on @GMAFightingChampionship have embedding disabled. Sov Men is a Cambodian-French fight team manager and entrepreneur, not a fighter.
- `beyond-the-fight/index.html` — hub for all 13 episodes of **GMA Beyond The Fight** (not a header tab; linked from every footer, Work GMA case, homepage record + Watch, Story, Cambodia). One page per episode at `beyond-the-fight/<guest-slug>/index.html`: hero player that starts where the show starts, tappable chapters and timestamps (`data-t`, also `?t=SECONDS` links), why it matters, ideas, one short quote, quick answers, sources, prev/next. JSON-LD: PodcastEpisode (`#episode`), VideoObject with Clip chapters (`#video`), FAQPage (`#answers`), guest Person; the series node keeps the id `https://zaccrush.com/work/#gma-beyond-the-fight`. Share cards `assets/og/beyond-the-fight-NN.jpg`. **Ep. 1 is age-restricted by GMA on YouTube, so it can't be embedded**: its page links out and has no chapters. If GMA lifts that, add the player and chapters. Videos play from the GMA Origins Archive channel because the copies on @GMAFightingChampionship have embedding disabled. Rules for these pages: summarize in our own words, one quote under 15 words per page, attribute claims to the speaker, leave out guests' health, family and private details.
- `story/index.html` — **My story**: 9 first-person chapters (`#the-mat` … `#now`), sticky chapter list, Article JSON-LD. Narration: drop MP3s at `assets/audio/story-NN-<slug>.mp3` (e.g. `story-01-the-mat.mp3`); the page HEAD-checks each and shows a player only when the file exists, with Play-all chaining chapters. After adding audio, re-run the story build so AudioObject + transcript JSON-LD is added, and switch the homepage/About buttons from "Read my story" to "▶ Hear my story". Chapter text is Zac's to edit.
- Homepage hero also has a **Now** line (`.now`, links to /the-jungle-grind/) — update it when Zac's main focus changes — and the record section has a 6-line credential list (`.creds`).
- `cambodia/index.html` — **Zac Crush in Cambodia** landing page (target query "Zac Crush Cambodia"; not a header tab — linked from every footer as "Zac Crush in Cambodia" and in context from home lede, About "Based in", Work KF Arena/Jungle Grind cases, Jungle Grind map, FAQ). Built by a script from shared About CSS/header/footer: hero + quick facts, Why Cambodia (GMA Beyond The Fight ep. 7, June 2025), Phnom Penh Superfights / KF Arena / The Jungle Grind, trailer, Banlung map, 8-question FAQ (FAQPage JSON-LD, deep links `/cambodia/#slug`), CTA. JSON-LD also has AboutPage, Jungle Grind MMA gym (ExerciseGym + geo), Cambodia/Ratanakiri/Banlung/Phnom Penh/Kun Khmer places with Wikipedia sameAs. Share card `assets/og/zac-crush-cambodia-og.png`. Aliases in `_redirects`: /kh, /zac-crush-cambodia, /ratanakiri.
- `the-jungle-grind/index.html` — tab **03 The Jungle Grind**: hero + trailer, a live YouTube playlist player (same method as thejunglegrind.com/videos) with All uploads `UUSsgHh7QJRJZFD9Rp3LqFVQ` / Shorts `UUSHSsgHh7QJRJZFD9Rp3LqFVQ` / Long-form `UULFSsgHh7QJRJZFD9Rp3LqFVQ` switches, map of Banlung (13.7428125, 106.9898125), follow links. Share card: `assets/og/the-jungle-grind-og.png`.
- `about/index.html` — canonical profile (ProfilePage + the full `Person` node `https://zaccrush.com/#zac`, which kf-arena.com and thejunglegrind.com also point to), quick facts, career timeline, media kit (short/medium/long bios, headshot `assets/img/zac-crush.jpg|webp`, brand colours).
- `faq/index.html` — 81 Q&As merged from thejunglegrind.com/faq and kf-arena.com/faq (duplicates combined), FAQPage JSON-LD, every question deep-linkable at `/faq/#question-slug`.
- `book/index.html` — bookings: six services (Service + OfferCatalog JSON-LD), how to book, booking FAQ.
- `llms.txt` / `llms-full.txt` — plain-text summary and full text (bios + every FAQ answer) for AI assistants. Regenerate when facts change.
- `robots.txt` explicitly allows search engines and AI crawlers. `1d07c0cfc9f61d96ac8af60080f973a7.txt` is the IndexNow key; `.github/workflows/indexnow.yml` pings IndexNow after each push to main. Don't delete the key file.
- Header tabs (01 Home · 02 Work · 03 The Jungle Grind · 04 About · 05 FAQ) and the footer "Site pages" nav live in EVERY page — change them together; `aria-current="page"` marks the active tab.
- Facts must match across zaccrush.com, thejunglegrind.com and kf-arena.com (same Person `@id`, same wording for titles, dates, medal count, location).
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

## The Jungle Grind videos
Nothing to update by hand: the player embeds the channel's own upload playlists, so every new short or video appears there automatically, newest first. To change the trailer, swap the video ID in the hero `.facade` (data-id + thumbnail URL) and the trailer entry in sitemap.xml.

## Press
Press links live in three places: `/work/#press`, the homepage press row, and `llms.txt`/`llms-full.txt`. The `Person` node's `subjectOf` and the KF Arena node's `subjectOf` point to the press nodes (`https://zaccrush.com/work/#press-*`), which are repeated in each page's graph that references them.

## Crush Combat links (temporary, Dec 2026)
crushcombat.com is showing a GoDaddy parking page, so every Crush Combat link (footer on every page, homepage Watch button, Work `#next` button and its JSON-LD `url`) points to https://www.linkedin.com/company/crush-combat-agency/ for now. When the domain is back, switch them all to https://crushcombat.com/ and rename the Work button back to "crushcombat.com".
