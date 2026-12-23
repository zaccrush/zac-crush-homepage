"""Builds /the-jungle-grind/bam/: BAM Media, The Jungle Grind's media partner, and their TikToks about the gym.

New BAM video: add it to VIDEOS (newest first), with a still in data/images.json, then build. The cards open on TikTok, because TikTok
stopped playing its videos inside other sites (Dec 2026). View counts were read on COUNTED (the four older ones a day earlier). Bam Bam is the fighter's name here, always.
"""
from shell import CTA, PLAY, SITE, Z, crumbs, day, e_, person, pic, press, render, website
from nav import BAM_LINKS

U = f"{SITE}/the-jungle-grind/bam/"
COUNTED = "2026-12-23"
VIDEOS = [
    ("7722067051187047688", "2026-12-22", 23800, "bam-back", "Bam Bam is back", "BAM tells Cambodia about his fight at Road to Vortex."),
    ("7715680908908465426", "2026-12-05", 177900, "bam-team", "Everyone get behind Bam Bam", "Before his first grappling match, at Kiri Super Fights in Phnom Penh."),
    ("7709097214387211538", "2026-11-18", 97200, "bam-host", "A chance to become a champion", "The studio tells Cambodia about wrestling in Ratanakiri."),
    ("7705297504111185159", "2026-11-07", 1697, "bam-river", "Follow him for the adventures", "Zip lines, a lake and a match on a sandbank."),
    ("7703800689700572423", "2026-11-03", 529200, "bam-coffee", "Follow Zac to see Ratanakiri", "Coffee, red dirt and the first big push. More than half a million views."),
]
TITLE = "BAM Media x The Jungle Grind | Zac Crush"
DESC = "BAM Media, the Khmer-language media company in Phnom Penh, is The Jungle Grind’s media partner. Watch the videos BAM made about Zac Crush, Bam Bam and the gym."
total = sum(v[2] for v in VIDEOS); assert total > 800000
def card(v):
    i, d, n, img, t, line = v
    return f'''        <li><a href="https://www.tiktok.com/@bamkhmer01/video/{i}" target="_blank" rel="noopener"><span class="pic">{pic(img, "(max-width: 680px) 58vw, 25vw", alt="")}{PLAY}</span><b>{e_(t)}</b><span class="line">{e_(line)}</span><span class="when"><time datetime="{d}">{day(d, True)}</time><span>{n:,} views</span></span></a></li>'''
CIR = "https://cambodiainvestmentreview.com/"
READ = [("2026/06/10/bam-media-expands-into-live-sports-with-exclusive-local-broadcasting-partnership-for-kf-arenas-kun-khmer-debut-on-june-24/", "BAM Media moves into live sports with KF Arena", "June 2026"),
        ("2026/01/21/bam-media-doubles-down-on-long-form-content-with-podcast-launch-to-deepen-global-khmer-engagement/", "BAM Media launches a Khmer-language podcast", "January 2026"),
        ("2025/10/01/bam-media-sets-sights-on-global-khmer-audience-with-advertising-driven-growth/", "BAM Media wants every Khmer speaker in the world", "October 2025")]
nl = "\n"
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-bam">
      <div class="wrap">
        <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/the-jungle-grind/">The Jungle Grind</a><span aria-hidden="true">/</span><span aria-current="page">BAM</span></nav>
        <h1 id="h-bam">BAM has our back.</h1>
        <p class="lede">BAM Media is The Jungle Grind’s media partner. I tell this story in English. They tell it in Khmer, to the people it’s about.</p>
        <div class="meta"><span>Phnom Penh</span><span>In Khmer</span><span>183K on Facebook</span><span>50K on TikTok</span></div>
        <div class="btns"><a class="btn primary" href="{BAM_LINKS[0][1]}" target="_blank" rel="noopener">Follow BAM on TikTok</a><a class="btn" href="{BAM_LINKS[1][1]}" target="_blank" rel="noopener">Facebook</a></div>
        </div>
        {pic("bam-zip", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="fresh" id="videos" aria-labelledby="h-vids">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-vids">What BAM tells Cambodia about us</h2>
          <p>Five videos, more than 800,000 views. They open on TikTok.</p>
        </div>
      </div>
      <ul class="reels four five" tabindex="0" aria-label="BAM videos about The Jungle Grind">
{nl.join(card(v) for v in VIDEOS)}
      </ul>
    </section>

    <section class="half t-deep" id="kf-arena" aria-labelledby="h-kf">
      <div class="pic">{pic("rooftop", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-kf">It started with a fight night.</h2>
        <p class="lede">On June 26, 2026, BAM showed KF Arena 01: Day One live in Cambodia. It was their first live sport. When I moved to Ratanakiri to build a gym, they kept following the story.</p>
        <div class="btns"><a class="btn" href="/work/#kf-arena">KF Arena</a><a class="btn" href="/cambodia/">Zac Crush in Cambodia</a></div>
      </div>
    </section>

    <section id="who" aria-labelledby="h-who">
      <div class="wrap split">
        <div>
          <h2 id="h-who">Who BAM is</h2>
          <div class="prose">
            <p>BAM is a media company in Phnom Penh, founded in 2025 by Brett Goulding and Hugues Morel. It makes short videos in Khmer about pop culture, news and sport, for Khmer speakers in Cambodia and abroad.</p>
            <p>One thing to keep straight: BAM is the media company. Bam Bam is our fighter. He wears their name on his shirt, which doesn’t help.</p>
          </div>
          <p class="note">Follower and view counts from December 22 and 23, 2026.</p>
        </div>
        <div>
          <h3 class="find">Find BAM</h3>
          <ul class="qlist">
{nl.join(f'            <li><a href="{u}" target="_blank" rel="noopener">{e_(n)}</a></li>' for n, u in BAM_LINKS)}
          </ul>
        </div>
      </div>
    </section>

    <section id="read" aria-labelledby="h-read">
      <div class="wrap">
        <h2 id="h-read">Read about BAM</h2>
        <div class="press">
          <a href="https://www.fightbookmma.com/bam-media-bam-bam-cambodia-mma-story/" target="_blank" rel="noopener"><span class="src">FightBook MMA</span><span class="hl">One Fighter, Two Languages: The Media Team Making Cambodia Care About a Coconut Farmer</span><span class="by">December 2026</span></a>
{nl.join(f'          <a href="{CIR}{u}" target="_blank" rel="noopener"><span class="src">Cambodia Investment Review</span><span class="hl">{e_(t)}</span><span class="by">{d}</span></a>' for u, t, d in READ)}
        </div>
      </div>
    </section>

{CTA}'''
org = {"@type": "Organization", "@id": U + "#bam", "name": "BAM Media", "alternateName": ["BAM", "Bam Khmer", "BAM Cambodia"], "description": "Khmer-language media company in Phnom Penh, Cambodia, and media partner of The Jungle Grind.",
       "foundingDate": "2025", "founder": [{"@type": "Person", "name": "Brett Goulding"}, {"@type": "Person", "name": "Hugues Morel"}],
       "address": {"@type": "PostalAddress", "addressLocality": "Phnom Penh", "addressCountry": "KH"}, "url": "https://www.bamcambodia.com/", "sameAs": [u for _, u in BAM_LINKS if "bamcambodia.com" not in u]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [{"@id": U + "#bam"}, {"@id": "https://thejunglegrind.com/#org"}],
        "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "dateModified": COUNTED, "mainEntity": {"@id": U + "#list"}}
items = {"@type": "ItemList", "@id": U + "#list", "name": "BAM’s videos about The Jungle Grind", "itemListElement": [{"@type": "ListItem", "position": k, "name": v[4], "url": f"https://www.tiktok.com/@bamkhmer01/video/{v[0]}"} for k, v in enumerate(VIDEOS, 1)]}
from shell import g as ABOUT
tjg = [n for n in ABOUT if n.get("@id") == "https://thejunglegrind.com/#org"]
nodes = [person, website, page, org, items, *tjg, crumbs([("Home", SITE + "/"), ("The Jungle Grind", SITE + "/the-jungle-grind/"), ("BAM", U)])]
SCRIPT = ""
render("the-jungle-grind/bam/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/bam-media.jpg", "Zac Crush laughing on a zip line over a lake in Ratanakiri, in a BAM video", nodes, main, SCRIPT, "a-blue")
print("built the BAM page")
