"""Builds /techniques/: wrestling and grappling lessons from Zac's own seminars, with his matches as the proof (he asked for the page on Dec 27, 2026). Everything on it is in data/techniques_data.py.

Two long lessons with chapters, one-move shorts that play in their cards (cinema.py), the moves written down, and the competition loops from /highlights/. Captions are there but off, because Zac likes a clean picture.
"""
import hashlib, re, sys
from cinema import JS
from shell import CTA, DATA, PLAY, ROOT, SITE, Z, crumbs, e_, faq, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from techniques_data import DATE, FROM_DRAGON, LONG, MOVES, OTHERS, PROOF, QA, SEMINARS, SHORTS

import daily
from seminars_data import SHORTS as DRAGON
from seminars_data import MOVES as DRAGON_MOVES
MORE = [next(x for x in DRAGON if x[0] == k) for k in FROM_DRAGON]
MOVES = MOVES + [m for m in DRAGON_MOVES if m[0] in ("The pancake", "The go-behind")]
U, nl, V = f"{SITE}/techniques/", "\n", "/assets/video/"
TITLE = "Wrestling Techniques for BJJ and No-Gi | Zac Crush"
DESC = "Free wrestling and grappling lessons by Zac Crush for jiu-jitsu and no-gi: takedowns, the front headlock, the anaconda and leg locks, with two full seminars."
OG = f"{SITE}/assets/og/techniques.jpg"
def ver(name):
    f = ROOT / "assets/video" / name; return f"{V}{name}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}" if f.exists() else V + name
def lesson(l, k):
    ch = nl.join(f'            <li><a href="{ver(l["key"] + ".mp4")}#t={t}" data-at="{t}"><b>{tc(t)}</b> {e_(n)}</a></li>' for t, n in l["chapters"])
    return f'''    <section class="t-deep film-room tq-lesson" id="{l['key'].split('-', 1)[1]}" aria-labelledby="h-{l['key']}">
      <div class="wrap">
        <div class="screen talk"><button class="facade" type="button" data-src="{ver(l['key'] + '.mp4')}" data-captions-src="{ver(l['key'] + '.vtt')}" data-title="{e_(l['name'])}, a lesson by Zac Crush" aria-label="Play {e_(l['name'])}">{pic(l["pic"], "(min-width: 1500px) 1400px, 100vw", "", "" if k else "eager")}{PLAY}</button></div>
        <div class="billing">
          <div><h2 id="h-{l['key']}">{e_(l['name'])}</h2><p class="lede">{e_(l["who"]) + ": " if l.get("who") else ""}“{e_(l['line'])}”</p></div>
          <ol class="tq-ch" aria-label="Chapters of {e_(l['name'])}">
{ch}
          </ol>
        </div>
      </div>
    </section>'''
def short(s):
    key, name, secs, p, alt = s
    return f'''        <li><button type="button" data-src="{ver(key + '.mp4')}" data-tall data-captions-src="{ver(key + '.vtt')}" data-title="{e_(name)}"><span class="pic">{pic(p, "(max-width: 680px) 50vw, 25vw")}{PLAY}</span><b>{e_(name)}</b><span class="when">{tc(secs)}</span></button></li>'''
def written(m):
    name, steps, watch = m
    return f'''          <li><h3>{e_(name)}</h3><ol>{"".join(f"<li>{e_(x)}</li>" for x in steps)}</ol><p>{e_(watch)}</p></li>'''
def loop(p):
    key, name, where, alt = p
    return f'''          <li><figure><video muted loop playsinline preload="none" loading="lazy" width="720" height="900" poster="{ver(key + ".jpg")}" data-src="{ver(key + ".mp4")}" aria-label="{e_(alt)}"></video>
            <figcaption><b>{e_(name)}</b><span>{e_(where)}</span></figcaption></figure></li>'''
main = f'''    <section class="t-deep film-top" aria-labelledby="h-tq">
      <div class="wrap">
        <div class="head-row">
          <h1 id="h-tq">Wrestling for BJJ</h1>
          <p>A few simple things that work, taught on a real mat and then used in real matches. Got more time? There are <a href="#seminars">whole seminars</a>, too.</p>
        </div>
      </div>
    </section>

{daily.HTML}

{lesson(LONG[0], 0)}

    <section class="tq-shorts" id="shorts" aria-labelledby="h-shorts">
      <div class="wrap"><h2 id="h-shorts">One move at a time.</h2><p class="lede">Twelve short ones, all under forty seconds. Watch one, then go and try it.</p></div>
      <ul class="reels four">
{nl.join(short(s) for s in SHORTS + MORE)}
      </ul>
    </section>

{lesson(LONG[1], 1)}

    <section class="tq-shorts" id="seminars" aria-labelledby="h-sem">
      <div class="wrap"><h2 id="h-sem">Whole seminars.</h2><p class="lede">These have their own pages, with the full films, the short ones and the steps.</p></div>
      <ul class="reels three wide">
{nl.join(f'        <li><a href="{h}"><span class="pic">{pic(p, "(max-width: 680px) 100vw, 33vw", alt="")}</span><b>{e_(t)}</b><span class="line">{e_(x)}</span><span class="when">{e_(w)}</span></a></li>' for h, p, t, x, w in SEMINARS)}
      </ul>
    </section>

    <section id="written" aria-labelledby="h-written">
      <div class="wrap">
        <h2 id="h-written">Written down.</h2>
        <ol class="tq-moves">
{nl.join(written(m) for m in MOVES)}
        </ol>
      </div>
    </section>

    <section class="t-deep hl-moves" id="proof" aria-labelledby="h-proof">
      <div class="wrap"><h2 id="h-proof">With somebody fighting back.</h2><p class="lede">Slower on the mat in Kuching, faster in Phuket and Bangkok. <a href="/highlights/">All my highlights</a> are on their own page.</p>
        <ul class="hl-loops">
{nl.join(loop(p) for p in PROOF)}
        </ul>
      </div>
    </section>

    <section class="tq-shorts" id="others" aria-labelledby="h-others">
      <div class="wrap"><h2 id="h-others">What other coaches showed me.</h2><p class="lede">I film the people I train with, too. These are on their own pages.</p></div>
      <ul class="reels four">
{nl.join(f'        <li><a href="{h}"><span class="pic">{pic(p, "(max-width: 680px) 50vw, 25vw")}</span><b>{e_(t)}</b><span class="when">{e_(w)}</span></a></li>' for h, p, t, w in OTHERS)}
      </ul>
    </section>

    <section class="t-mist" id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in QA)}
        </div>
        <p class="note">Read next: <a href="/articles/wrestling-takedowns-for-bjj/">the five takedowns to learn first for jiu-jitsu</a>. Want this at your gym? <a href="/book/">Book a seminar</a>. The lessons were filmed at <a href="/malaysia/#sbg-borneo">SBG Borneo in Kuching</a>, and three of the short ones at <a href="/techniques/front-headlock-seminar/">Dragon MMA in Saigon</a>. Thanks to everyone on both mats. Music: “The Complex” and “Killers” by Kevin MacLeod (<a href="https://incompetech.com/" rel="noopener">incompetech.com</a>), <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener license">CC BY 4.0</a>.</p>
      </div>
    </section>

{CTA}'''
def node(key, name, secs, desc, anchor, chapters=(), U=U):
    n = {"@type": "VideoObject", "@id": f"{U}#{key}-video", "name": name, "description": desc, "thumbnailUrl": f"{SITE}{V}{key}.jpg", "contentUrl": f"{SITE}{V}{key}.mp4", "url": f"{U}#{anchor}",
         "uploadDate": DATE + "T00:00:00+07:00", "datePublished": DATE, "duration": iso(secs), "inLanguage": "en", "genre": ["Sports", "Instructional"], "creator": Z, "author": Z, "actor": Z, "isFamilyFriendly": True}
    if chapters:
        ends = [t for t, _ in chapters[1:]] + [secs]
        n["hasPart"] = [{"@type": "Clip", "name": c, "startOffset": t, "endOffset": z, "url": f"{U}?lesson={key.split("-", 1)[1]}&t={t}"} for (t, c), z in zip(chapters, ends)]
    return n
vids = [node(l["key"], f"{l['name']}: wrestling for BJJ with Zac Crush", l["secs"], l["desc"], l["key"].split("-", 1)[1], l["chapters"]) for l in LONG] + [node(k, n, s, a, "shorts") for k, n, s, _, a in SHORTS]
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Wrestling techniques for jiu-jitsu and no-gi", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": ["Wrestling", "Grappling", "Brazilian jiu-jitsu", "Takedown"],
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": DATE, "dateModified": DATE, "primaryImageOfPage": OG, "video": [{"@id": v["@id"]} for v in vids], "hasPart": {"@id": U + "#answers"}}
LOOPS = re.search(r"    // The loops play only while.*?\n    \}\)\(\);", (ROOT / "_build/highlights.py").read_text(), re.S).group(0)   # one script for the loops, kept in highlights.py
SCRIPT = JS + '''
    // A lesson loads when someone presses play or picks a chapter. Shared links: ?lesson=takedowns&t=64
    (function () {
      function start(room, at) {
        var v = room.querySelector('video');
        if (!v) {
          var b = room.querySelector('.facade'), d = b.dataset, k = document.createElement('track'); v = document.createElement('video');
          v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title); v.src = d.src + (at ? '#t=' + at : '');
          k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = d.captionsSrc; v.appendChild(k);
          v.addEventListener('timeupdate', function () { var on; room.querySelectorAll('[data-at]').forEach(function (a) { if (+a.dataset.at <= v.currentTime + .2) on = a; a.removeAttribute('aria-current'); }); if (on) on.setAttribute('aria-current', 'true'); });
          b.replaceWith(v); v.focus({ preventScroll: true });
        } else v.currentTime = at || 0;
        var p = v.play(); if (p) p.catch(function () {});
      }
      document.querySelectorAll('.tq-lesson').forEach(function (room) {
        room.querySelector('.facade').addEventListener('click', function () { start(room, 0); });
        room.querySelectorAll('[data-at]').forEach(function (a) { a.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); start(room, +a.dataset.at);
          room.querySelector('.screen').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' });
        }); });
      });
      document.addEventListener('play', function (e) { if (!e.target.muted) document.querySelectorAll('.film-room video').forEach(function (o) { if (o !== e.target) o.pause(); }); }, true);   // a Short in the pop-up stops the lesson
      var q = new URLSearchParams(location.search), r = q.get('lesson') && /^[a-z-]+$/.test(q.get('lesson')) && document.getElementById(q.get('lesson'));
      if (r && r.classList.contains('tq-lesson')) { r.scrollIntoView(); start(r, parseInt(q.get('t'), 10) || 0); }
    })();
''' + daily.SCRIPT + LOOPS
render("techniques/index.html", U, TITLE, DESC, "website", OG, "Zac Crush teaching a front headlock at SBG Borneo in Kuching, Malaysia", [person, website, page, *vids, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Techniques", U)])], main, SCRIPT, "a-blue")
print("built Techniques:", len(LONG), "lessons,", len(SHORTS), "shorts")
