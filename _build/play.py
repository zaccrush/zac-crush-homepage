"""Builds /play/: Bam Bam's story and Zac's own, as games you play in the browser (Zac, Dec 27, 2026: "put it on the site on its own page. games, a zac crush story. oh yes, make the story of bam bam").

- The games are in _build/play/ (kit.js: the drawing kit; game.js: buttons and chapters; bam.js and zac.js: the stories; sound.js). After a change there: sh _build/play/bundle.sh, then this build.
- The pictures are taken out of the games by _build/play/pics.py.
- Only true things happen in the stories. Bam Bam's stops at the cage door; the card after it gives the result (Zac, Dec 29, 2026: three rounds, lost the decision).
- Nothing 3D loads until somebody presses Play.
"""
import hashlib
from cinema import JS
from shell import CTA, HERE, PLAY, ROOT, SITE, Z, crumbs, e_, faq, person, pic, press, render, website

U, UP, nl, V = f"{SITE}/play/", "2026-12-27", "\n", "/assets/video/"
TITLE = "Bam Bam’s Story: Play a Cambodian MMA Fighter’s Rise | Zac Crush"
DESC = "Two free browser games. Climb the palm, swim the river and walk to the cage with Bam Bam, a coconut farmer turned MMA fighter in Cambodia. Then play Zac Crush’s own story."
ver = lambda p: f"/{p}?v={hashlib.sha1((ROOT / p).read_bytes()).hexdigest()[:8]}"
BAM = [("No rope", "Climb the palm, left hand, right hand. It’s how he used to go to work."), ("The deal", "Swim to the island with me. Mind the logs."), ("Stay on your feet", "I go for your legs. Tap in time."), ("The first match", "Kiri Super Fights, December 11, 2026. You can’t win this one."),
       ("The night bus", "Nothing to press. Just sit."), ("The island", "Ten kilometers by kayak, then a Krav Maga black belt."), ("Across and back", "800 meters over the lake, 800 home."), ("The cage door", "The weigh-in, the crossbow, and the last few steps.")]
ZAC = [("The first fifty", "I lost nearly all of them. Tap to get up."), ("The Army", "The shortest chapter in the game."), ("Seventeen golds", "Saigon to Hà Giang by motorbike. Miss the buffalo."), ("The microphone", "Give it to whoever has something to say."), ("The end of the road", "Red dirt, chickens and a gym.")]
def tiles(story, key, rows):
    return nl.join(f'''        <li><button type="button" data-play="{story}" data-from="{i}"><span class="pic">{pic(f"play-{key}{i + 1}", "(max-width: 680px) 50vw, 25vw", alt="")}<i>{i + 1}</i></span><b>{e_(n)}</b><span class="line">{e_(t)}</span></button></li>''' for i, (n, t) in enumerate(rows))
def big(story, key, name, head, line, n, mins):
    return f'''          <div class="pl-card" id="{story}">
            <button class="pl-go" type="button" data-play="{story}" data-from="0" aria-label="Play {e_(name)}’s story"><span class="pic">{pic(key, "(max-width: 700px) 100vw, 50vw", "", "eager", alt="")}{PLAY}</span><span class="nametape">{e_(name)}</span></button>
            <h2>{head}</h2>
            <p>{line}</p>
            <p class="pl-meta"><span>{n} chapters</span><span>About {mins} minutes</span></p>
            <div class="btns"><button class="btn primary" type="button" data-play="{story}" data-from="0"><span>Play</span></button><button class="btn" type="button" data-play="{story}" data-carry hidden><span></span></button></div>
          </div>'''
# the real thing: our own clips, then two from The Jungle Grind's YouTube
REAL = [("bam-bam-coconut", 720, 1280, 1, "One coconut in his teeth", "32 seconds"), ("bam-bam-the-deal", 720, 1280, 1, "The day we met", "49 seconds"), ("bLT-2HqB4fI", 0, 0, 0, "What went wrong in his first match", "On YouTube"), ("BRkm3U8KRhk", 0, 0, 0, "By kayak to the island fight", "49 seconds"), ("bam-bam-swim", 720, 1280, 1, "His morning swim", "31 seconds"), ("vortex-bam-bam-walks-in", 720, 1280, 0, "He walks in with a crossbow", "23 seconds")]
def real(x):
    k, w, h, cc, t, n = x
    if w: return f'''        <li><button type="button" data-src="{V}{k}.mp4"{f' data-captions-src="{V}{k}.vtt"' if cc else ""} data-tall data-title="{e_(t)}"><span class="pic"><img src="{V}{k}.jpg" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">{PLAY}</span><b>{e_(t)}</b><span class="when"><span>{n}</span></span></button></li>'''
    return f'''        <li><button type="button" data-id="{k}" data-tall data-title="{e_(t)}"><span class="pic"><img src="https://i.ytimg.com/vi/{k}/oar2.jpg" alt="" width="720" height="1280" loading="lazy" decoding="async">{PLAY}</span><b>{e_(t)}</b><span class="when"><span>{n}</span></span></button></li>'''
QA = [("Is the story of Bam Bam true?", "Yes. Bam Bam was a coconut farmer in Ratanakiri, Cambodia, who had never trained. He swam to an island with Zac Crush for a chance to become a fighter, lost his first grappling match on December 11, 2026, and won a fight on an island in the Sesan River a week later. The logs and the ring of taps are the game’s own idea."),
      ("Who is Bam Bam?", "Bam Bam is a Tampuon fighter from Ratanakiri in northeast Cambodia. He was the first fighter to train with Zac Crush at The Jungle Grind in Banlung. BAM Media sponsors him. His first professional MMA fight was on December 28, 2026, at Road to Vortex in Phnom Penh. He went all three rounds and lost the decision."),
      ("How do you play the games?", "With one thumb. Tap left and right, tap when two rings meet, or press and hold. On a computer, use the arrow keys and the space bar. You can’t get stuck, and you can start from any chapter."),
      ("Do the games cost anything?", "No. They’re free, there are no ads in them, and you don’t need an app or an account. They run in the browser on a phone or a computer."),
      ("Can you win Bam Bam’s first match in the game?", "No. He lost it in real life, so everybody loses it here too. The next chapter is the bus ride home.")]
main = f'''    <section class="page-hero t-deep pl-top" aria-labelledby="h-play">
      <div class="wrap">
        <div class="head-row"><h1 id="h-play">Play Bam Bam’s story. Then play mine.</h1><p>Two true stories you play with one thumb. When a chapter ends, you can watch it happen for real.</p></div>
        <div class="pl-two">
{big("bam-bam", "play-bam", "Bam Bam", "From the palm to the cage", "He was a coconut farmer in Cambodia. I offered him a deal.", 8, 4)}
{big("zac-crush", "play-zac", "Zac Crush", "From the mat to the end of the road", "I started by losing. A lot.", 5, 3)}
        </div>
        <p class="pl-oops" role="alert" hidden></p>
      </div>
    </section>

    <section class="fresh" id="chapters" aria-labelledby="h-ch">
      <div class="wrap"><div class="head-row"><h2 id="h-ch">Bam Bam, chapter by chapter</h2><p>Start anywhere. All of it happened, in two months, at the end of 2026.</p></div></div>
      <ul class="reels four pl-tiles" tabindex="0" aria-label="Bam Bam’s eight chapters">
{tiles("bam-bam", "b", BAM)}
      </ul>
    </section>

    <section class="fresh t-mist" id="real" aria-labelledby="h-real">
      <div class="wrap"><div class="head-row"><h2 id="h-real">The real ones</h2><p>This is how it looked when it happened.</p></div></div>
      <ul class="reels" tabindex="0" aria-label="Real videos of Bam Bam">
{nl.join(real(x) for x in REAL)}
      </ul>
      <div class="wrap pl-after"><div class="btns"><a class="btn primary" href="/road-to-vortex/"><span>His first pro fight</span></a><a class="btn" href="/the-jungle-grind/"><span>The gym he trains at</span></a></div></div>
    </section>

    <section class="fresh" id="mine" aria-labelledby="h-mine">
      <div class="wrap"><div class="head-row"><h2 id="h-mine">Mine, in five</h2><p>Fifty losses, a motorbike and a microphone. <a class="lnk" href="/story/">The long version is here</a>.</p></div></div>
      <ul class="reels five pl-tiles" tabindex="0" aria-label="Zac Crush’s five chapters">
{tiles("zac-crush", "z", ZAC)}
      </ul>
    </section>

    <section class="half t-blue" id="coconuts" aria-labelledby="h-nuts">
      <div class="pic">{pic("play-b1", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-nuts">Got 30 seconds?</h2>
        <p class="lede">There’s a third game. Catch as many coconuts as you can and stay away from the mushrooms. Then leave Bam Bam a message.</p>
        <div class="btns"><a class="btn primary" href="/road-to-vortex/#bam-corner"><span>Catch like Bam Bam</span></a></div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in QA)}
        </div>
      </div>
    </section>

{CTA}
    <dialog class="pg" id="pg" aria-label="The story"><canvas tabindex="0" role="img" aria-label="The game. Use the arrow keys and the space bar."></canvas>
      <div class="pg-top"><div><p class="pg-ch"></p><div class="pg-dots" aria-hidden="true"></div></div><p class="pg-count" hidden></p><button type="button" class="pg-snd" aria-pressed="true" aria-label="Sound"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9Z" fill="currentColor"/><path class="on" d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.500 8.500 0 0 1 0 12"/><path class="off" d="M17 9l5 6M22 9l-5 6"/></svg></button><button type="button" class="pg-x">Close</button></div>
      <p class="pg-load" hidden>One second. He’s getting ready.</p><p class="pg-say" role="status" hidden></p><div class="pg-ctl"></div><section class="pg-card" hidden></section><div class="pg-film" hidden></div></dialog>'''
SCRIPT = JS + '''
    // The games: nothing is loaded until somebody presses Play. Where they stopped is remembered on their own phone.
    (function () {
      var dlg = document.getElementById('pg'), oops = document.querySelector('.pl-oops'), snd = dlg.querySelector('.pg-snd'), load = dlg.querySelector('.pg-load'), now = null, busy = false, from = null, mod = null, NAMES = __NAMES__;
      function get() { return mod || (mod = import('__SRC__').catch(function (e) { mod = null; throw e; })); }
      function mem(k, v) { try { if (v === undefined) return +(localStorage.getItem('pl-' + k) || 0); localStorage.setItem('pl-' + k, v); } catch (e) { return 0; } }
      function carry() { document.querySelectorAll('[data-carry]').forEach(function (b) { var n = mem(b.dataset.play); b.hidden = !(n > 0 && NAMES[b.dataset.play][n]); if (!b.hidden) { b.dataset.from = n; b.firstChild.textContent = 'Carry on: ' + NAMES[b.dataset.play][n]; } }); }
      function sorry(t) { oops.textContent = t; oops.hidden = false; oops.scrollIntoView({ block: 'center' }); }
      function able() { try { var c = document.createElement('canvas'), g = c.getContext('webgl2'); if (!g) return false; var x = g.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); return true; } catch (e) { return false; } }
      function open(story, at) {
        if (busy) return; busy = true; oops.hidden = true; var ctx = null; try { ctx = new (window.AudioContext || window.webkitAudioContext)(); if (ctx.resume) ctx.resume(); } catch (e) {}
        document.documentElement.classList.add('pl-wait'); load.hidden = false;
        if (!dlg.open) { dlg.showModal(); document.documentElement.classList.add('pl-on'); history.pushState({ pl: 1 }, ''); }
        get().then(function (m) { return new Promise(function (ok) { requestAnimationFrame(function () { setTimeout(function () { ok(m); }, 30); }); }); }).then(function (m) {
          if (!dlg.open) { if (ctx) ctx.close(); return; }
          now = m.open(dlg, story, at, { ctx: ctx, onChapter: function (n) { mem(story, n); }, other: function (s) { now = null; if (ctx) ctx.close(); open(s, 0); }, oops: function () { shut(); sorry('Something went wrong with the picture. Press Play to try again, or watch the real videos below.'); } });
          now.ctx = ctx; now.mute(snd.getAttribute('aria-pressed') !== 'true'); dlg.querySelector('canvas').focus({ preventScroll: true }); requestAnimationFrame(function () { requestAnimationFrame(function () { load.hidden = true; }); });
        }).catch(function () { shut(); sorry('The game didn’t load. Check your connection and press Play again.'); }).then(function () { busy = false; document.documentElement.classList.remove('pl-wait'); });
      }
      function shut() { load.hidden = true; if (now) { var c = now.ctx; now.shut(); if (c) setTimeout(function () { c.close(); }, 700); now = null; } document.documentElement.classList.remove('pl-on'); if (dlg.open) dlg.close(); carry(); if (from) from.focus({ preventScroll: true }); }
      document.querySelectorAll('[data-play]').forEach(function (b) {
        b.addEventListener('pointerenter', function () { get().catch(function () {}); }, { once: true });
        b.addEventListener('click', function (e) { e.stopPropagation(); from = b; if (!able()) { sorry('This browser can’t draw the game. The real videos are right here on the page.'); return; } open(b.dataset.play, +b.dataset.from || 0); });
      });
      dlg.addEventListener('close', function () { if (now) { shut(); } if (history.state && history.state.pl) history.back(); });
      addEventListener('popstate', function () { if (dlg.open) shut(); });
      dlg.querySelector('.pg-x').addEventListener('click', function () { dlg.close(); });
      snd.addEventListener('click', function () { var on = snd.getAttribute('aria-pressed') !== 'true'; snd.setAttribute('aria-pressed', on); if (now) now.mute(!on); });
      dlg.addEventListener('contextmenu', function (e) { if (!e.target.closest('video')) e.preventDefault(); });
      carry();
    })();'''
import json
SCRIPT = SCRIPT.replace("__SRC__", ver("assets/play/story.js")).replace("__NAMES__", json.dumps({"bam-bam": [n for n, _ in BAM], "zac-crush": [n for n, _ in ZAC]}, ensure_ascii=False))
for f, rows in (("bam", BAM), ("zac", ZAC)):            # the page and the game must use the same chapter names, in the same order
    src = (HERE / f"play/{f}.js").read_text(); at = [src.index(f"{{ name: '{n}'") for n, _ in rows]; assert at == sorted(at), f
OG = f"{SITE}/assets/og/play.jpg"
def game(story, name, desc, img): return {"@type": ["VideoGame", "WebApplication"], "@id": f"{U}#{story}-game", "name": name, "description": desc, "url": f"{U}#{story}", "image": f"{SITE}/assets/img/z/{img}-1200.webp", "genre": "Interactive story", "gamePlatform": "Web browser", "applicationCategory": "GameApplication", "operatingSystem": "Any", "playMode": "https://schema.org/SinglePlayer", "inLanguage": "en", "isAccessibleForFree": True,
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": Z, "publisher": Z, "datePublished": UP}
games = [game("bam-bam", "The story of Bam Bam", "A free browser game in eight chapters about Bam Bam, a Tampuon coconut farmer from Ratanakiri, Cambodia, who became an MMA fighter.", "play-bam"), game("zac-crush", "The story of Zac Crush", "A free browser game in five chapters about Zac Crush: fifty losses, the U.S. Army, a motorbike through Vietnam, the microphone and a gym in Ratanakiri.", "play-zac")]
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "primaryImageOfPage": OG, "hasPart": [{"@id": g["@id"]} for g in games] + [{"@id": U + "#answers"}]}
render("play/index.html", U, TITLE, DESC, "website", OG, "Bam Bam as a 3D figure in a red headband, with a crossbow over his shoulder", [person, website, page, *games, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Play", U)])], main, SCRIPT, "a-blue")
print("built Play:", len(BAM), "+", len(ZAC), "chapters")
