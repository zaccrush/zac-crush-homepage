"""Builds a page each for Cambodian Top Team, Kiri Jiu Jitsu, Mekong Grappling Club and Coach Jackson under /gyms/cambodia/. Zac asked on December 26, 2026:
these three after The Kick Center, each tailored to the gym's own culture and style, with links to its social pages. Everything on them is in data/kh_gyms.py.

Same rules as The Kick Center (kickcenter.py): Khmer and English side by side, the flag's own blue and red (body.kh), the flag and the striped band drawn in code.
Each page has a look of its own (g-ctt: the fight team, ink and red, bricks; g-kiri: the mountain, pale and open; g-mekong: the river, blue with a wave; g-jackson: his own posters, charcoal and gold with his eagle), set in site.css.
"""
import json, sys
from urllib.parse import quote_plus
from shell import CTA, DATA, PLAY, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from kh_gyms import GYMS
from kickcenter import BAND, FLAG, both, btn, en, facing, km

V, nl = "/assets/video/", "\n"
WAVE = '<svg class="kh-wave" viewBox="0 0 1200 40" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 22c100-30 200-30 300 0s200 30 300 0 200-30 300 0 200 30 300 0v18H0z"/></svg>'
LOOKS = {"Instagram": "Instagram", "Facebook": "Facebook", "TikTok": "TikTok", "Telegram": "Telegram", "Website": "គេហទំព័រ", "FightBook MMA": "FightBook MMA"}

def seal(cls=""):   # his eagle; the two gold rings are drawn in site.css
    return f'<span class="cj-seal{cls}"><img src="/assets/img/coach-jackson-eagle.webp" alt="" width="720" height="720" decoding="async"></span>'
def posters(g):
    x = g["posters"]
    return f'''
    <section class="cj-week" id="week" aria-labelledby="h-week">
      <div class="wrap">
        <h2 class="duo" id="h-week">{both(x["head"])}</h2>
        <p class="duo-p">{both(x["p"])}</p>
        <ul>
{nl.join(f'          <li>{seal()}<span class="cj-team" lang="en">Team Jackson</span><h3 lang="en">{t}</h3><p class="gold" lang="en">{e_(a)}<br>{e_(b)}</p><p lang="km"><b>{e_(k[0])}</b> {e_(k[1])}</p></li>' for t, a, b, k in x["all"])}
        </ul>
      </div>
    </section>
'''
def message(g):
    x = g["message"]
    return f'''    <section class="cj-write" id="message" aria-labelledby="h-message">
      <div class="wrap">
        {seal(" big")}
        <h2 class="duo" id="h-message">{both(x["head"])}</h2>
        <p class="duo-p">{both(x["p"])}</p>
        <ul>
{nl.join(f'          <li><a href="{u}" target="_blank" rel="noopener"><span class="net">{n}</span><b>{e_(h)}</b><span>{both(t)}</span></a></li>' for n, h, u, t in x["ways"])}
        </ul>
        <p class="cj-pages">{km("ទំព័ររបស់គាត់៖")} {en("His pages:")} {" ".join(f'<a class="lnk" href="{u}" target="_blank" rel="noopener">{e_(n)}</a>' for n, h, u in g["follow"])}</p>
      </div>
    </section>'''

def card(g, p, k, big):
    name = f'<h3 class="nametape" lang="en">{e_(p["who"])}</h3><p class="is">{both(p["title"])}</p>' if p.get("who") else f'<h3 class="untaped">{both(p["title"])}</h3>'
    q = p["q"]; words = (f'<p class="heard">{km(q[0])} {en(q[1])}</p>' if p.get("ours") else f'<p class="said" lang="en">{e_(q[1])}</p><p class="meant" lang="km">{e_(q[0])}</p>')
    if p.get("href"): a = f'<a class="pic" href="{p["href"]}" aria-label="{e_(p["title"][1])}">'
    else: a = f'<a class="pic" href="{V}{p["file"]}.mp4" data-set="coach" data-at="{k}" aria-label="ចាក់វីដេអូ។ Play the video: {e_(p["title"][1])}">'
    when = f'<p class="when">{tc(p["secs"])}</p>' if p.get("secs") else f'<p class="when"><a class="lnk" href="{p["href"]}">{both(("បើកទំព័រ", "Open the page"))}</a></p>'
    return f'''        <li class="oc-who" id="{p['key']}">{a}{pic(p["pic"], "(max-width: 760px) 100vw, 50vw" if big else "(max-width: 760px) 100vw, 34vw", alt="")}{PLAY if p.get("file") else ""}</a>{name}{words}{when}</li>'''
def reel(c, k):
    return f'''        <li><a href="{V}{c['key']}.mp4" data-set="clips" data-at="{k}"><span class="pic">{pic(c["pic"], "(max-width: 680px) 58vw, 33vw", alt="")}{PLAY}</span>{km(c["t"][0], "b")}{en(c["t"][1], cls="line")}<span class="when">{tc(c["secs"])}</span></a></li>'''
def follow(g):
    rows = nl.join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener"><span class="net">{e_(n)}</span><b>{e_(h)}</b></a></li>' for n, h, u in g["follow"])
    return f'''    <section class="kh-follow t-deep" id="follow" aria-labelledby="h-follow">
      <div class="wrap">
        <h2 class="duo" id="h-follow">{both(("តាមដានពួកគេ", "Follow them"))}</h2>
        <p class="duo-p">{km("ទំព័រផ្លូវការរបស់ក្លឹប និងគ្រូ។ ចុចមួយ អ្នកនឹងទៅដល់ពួកគេ។")} {en("The gym’s and the coach’s own pages. One tap and you’re with them.")}</p>
        <ul>
{rows}
        </ul>
      </div>
    </section>'''

for g in GYMS:
    U = f"{SITE}/gyms/cambodia/{g['key']}/"; OG = f"{SITE}/assets/og/{g.get('og', g['key'])}.jpg"; MAP = "https://www.google.com/maps/search/?api=1&query=" + quote_plus(g["geo"]) if g["geo"] else None
    files = [p for p in g["cards"] if p.get("file")]; clips = g.get("clips", [])
    idx = {id(p): k for k, p in enumerate(files)}
    story = g.get("story")
    MAPBOX = f'''        <div class="map oc-map"><iframe title="ផែនទី៖ {e_(g['name'])}, ភ្នំពេញ។ Map to {e_(g['name'])}, Phnom Penh" src="https://maps.google.com/maps?q={quote_plus(g['geo'])}&amp;z=16&amp;hl=km&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
''' if MAP else ""
    stamp = f'        <p class="arrival" style="--fs:.15"><span>Cambodia</span><b>Phnom Penh</b><time datetime="{g["visit"]}">{day(g["visit"], True)}</time></p>' if g["visit"] else ""
    main = f'''    <section class="page-hero hero-pic {g['hero']} oc-hero kc-hero" aria-labelledby="h-gym">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">Where to train</a><span aria-hidden="true">/</span><a href="/gyms/cambodia/">Cambodia</a><span aria-hidden="true">/</span><span aria-current="page">{e_(g['name'])}</span></nav>
          <p class="kc-place">{FLAG}{km(g['place'])}</p>{seal(" top") if g.get("seal") else ""}
          <h1 id="h-gym">{e_(g['h1'])}</h1>
          <p class="oc-pun">{both(g['pun'])}</p>
          <div class="btns">{btn(g['btns'][0][0], g['btns'][0][1], "btn primary", g['btns'][0][0].startswith("http"))}{btn(g['btns'][1][0], g['btns'][1][1])}</div>
        </div>
        <div class="pic oc-film">{pic(g['pic'], "(max-width: 960px) 100vw, 50vw", "", "eager")}<video muted loop playsinline preload="none" width="864" height="1080" data-src="{V}{g['film']}.mp4" aria-hidden="true" tabindex="-1"></video><button type="button" class="oc-pause" aria-label="ផ្អាកវីដេអូ។ Pause the video" hidden><svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-pause" d="M3 2h4v12H3zM9 2h4v12H9z" fill="currentColor"/><path class="i-play" d="M3 1l11 7-11 7z" fill="currentColor"/></svg></button></div>
      </div>
    </section>
{WAVE if g['look'] == 'g-mekong' else ''}{BAND}
    <section class="oc-grown first" id="kru" aria-labelledby="h-coach">
      <div class="wrap">
{stamp}
{facing("h-coach", g['head'], *g['intro'])}
      </div>
      <ul class="oc-wall big{' solo' if len(g['cards']) == 1 else ''}">
{nl.join(card(g, p, idx.get(id(p), 0), True) for p in g['cards'])}
      </ul>
    </section>
''' + (posters(g) if g.get("posters") else "") + (f'''
    <section class="fresh t-deep oc-clips" id="on-the-mat" aria-labelledby="h-clips">
      <div class="wrap">
{facing("h-clips", g['clips_head'], g['clips_p'])}
      </div>
      <ul class="reels four three" tabindex="0" aria-label="{e_(g['clips_head'][1])}">
{nl.join(reel(c, k) for k, c in enumerate(clips))}
      </ul>
    </section>
''' if clips else "") + (f'''
    <section class="t-red kh-story" id="story" aria-labelledby="h-story">
      <div class="wrap">
        <h2 class="duo" id="h-story">{both(story['head'])}</h2>
        {km(story['p'][0], "p")}{en(story['p'][1], "p")}
        <div class="btns">{btn(story['go'][0], story['go'][1], "btn primary", True)}</div>
      </div>
    </section>
''' if story else "") + f'''
    <section class="{g['gifts_cls']} kc-gifts" id="gifts" aria-labelledby="h-gifts">
      <div class="wrap">
        <h2 class="duo" id="h-gifts">{both(g['gifts_head'])}</h2>
        <ol>
{nl.join(f'          <li><b class="num" lang="km" aria-hidden="true">{n}</b><h3 class="duo">{both(h)}</h3>{km(p[0], "p")}{en(p[1], "p")}</li>' for n, h, p in g['gifts'])}
        </ol>
      </div>
    </section>
{BAND}''' + (f'''
    <section class="kc-community" id="community" aria-labelledby="h-community">
      <div class="wrap">
{facing("h-community", g['com_head'], *g['com'])}
''' + (f'''        <blockquote class="kc-said">{FLAG}<p lang="en">{e_(g['said'][1])}</p><p lang="km">{e_(g['said'][0])}</p><footer>{e_(g['said'][2])}</footer></blockquote>
''' if g['said'] else "") + f'''        <div class="btns">{btn(g['com_btns'][0][0], g['com_btns'][0][1], "btn primary")}{btn(g['com_btns'][1][0], g['com_btns'][1][1])}</div>
      </div>
    </section>
''' if g['com_head'] else "") + f'''
{message(g) if g.get('message') else follow(g)}

    <section class="t-mist" id="where" aria-labelledby="h-where">
      <div class="wrap">
{facing("h-where", g['where_head'], g['where'], more=f"""
          <div class="btns">{btn(MAP, ("មើលផែនទី", "Get directions"), "btn primary", True) if MAP else btn("#message", ("ផ្ញើសារទៅគាត់", "Message him"), "btn primary")}{btn("/gyms/cambodia/", ("ក្លឹបផ្សេងទៀតនៅកម្ពុជា", "More gyms in Cambodia"))}</div>""")}
{MAPBOX}      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 class="duo" id="h-qa">{both(("សំណួរខ្លី ចម្លើយខ្លី", "Quick answers"))}</h2>
        <div class="answers">
{nl.join(f'          <div><h3 class="duo">{both(q)}</h3>{km(a[0], "p")}{en(a[1], "p")}</div>' for q, a in g['qa'])}
        </div>
      </div>
    </section>
{BAND}
{CTA}
    <dialog class="oc-box" aria-labelledby="oc-now">
      <div class="oc-stage">
        <div class="oc-frame"><video controls playsinline preload="none"></video></div>
        <div class="oc-side">
          <h2 id="oc-now" tabindex="-1"></h2>
          <div class="oc-lines"></div>
          <div class="oc-nav"><button type="button" class="btn two-line" data-step="-1">{both(("មុន", "Previous"))}</button><button type="button" class="btn two-line" data-step="1">{both(("បន្ទាប់", "Next"))}</button><span class="oc-count"></span></div>
        </div>
      </div>
      <form method="dialog"><button class="btn oc-close" type="submit">{both(("បិទ", "Close"))}</button></form>
    </dialog>'''
    # ---------- structured data ----------
    GYM = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#gym", "name": g["name"], "url": U, "description": g["does"], "sameAs": [u for n, h, u in g["follow"] if n != "FightBook MMA"],
           "address": {"@type": "PostalAddress", **({"streetAddress": g["street"]} if g["street"] else {}), "addressLocality": "Phnom Penh", "addressCountry": "KH"}, **({"hasMap": MAP} if MAP else {})}
    if g.get("seal"): GYM |= {"alternateName": "Team Jackson", "logo": SITE + "/assets/img/coach-jackson-eagle.webp"}
    if g["boss"]: GYM["employee"] = {"@type": "Person", "name": g["boss"][0], "jobTitle": g["boss"][1]}
    def video(key, t, d, secs, sec):
        return {"@type": "VideoObject", "@id": f"{U}#{key}-video", "name": f"{t.strip('“”.!')} | {g['name']}, Phnom Penh", "description": d, "thumbnailUrl": f"{SITE}{V}{key}.jpg", "contentUrl": f"{SITE}{V}{key}.mp4", "url": f"{U}#{sec}",
                "uploadDate": g["up"] + "T00:00:00+07:00", "duration": iso(secs), "author": Z, "contentLocation": {"@id": GYM["@id"]}}
    vids = [video(p["file"], p["title"][1], p["d"], p["secs"], p["key"]) for p in files if p.get("new")] + [video(c["key"], c["t"][1], c["d"], c["secs"], "on-the-mat") for c in clips]
    page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": g["title"], "headline": g["name"], "description": g["desc"], "inLanguage": ["km", "en"], "isPartOf": {"@id": website["@id"]}, "about": [{"@id": GYM["@id"]}, Z], "mainEntity": {"@id": GYM["@id"]}, "author": Z,
            "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": g["up"], "dateModified": g["up"], "video": [{"@id": v["@id"]} for v in vids], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
    # ---------- the player ----------
    def entry(p): return {"n": p.get("who", ""), "t": list(p["title"]), "src": f"{V}{p['file']}.mp4", "s": p["s"], "tall": p.get("tall", 0), "wide": p.get("wide", 0), "l": [list(x) for x in p.get("lines", [])] or [[None, None, *p["q"]]]}
    def clip(c): return {"n": "", "t": list(c["t"]), "src": f"{V}{c['key']}.mp4", "s": "km", "tall": 1, "wide": 0, "l": []}
    SETS = {"coach": [entry(p) for p in files], "clips": [clip(c) for c in clips]}
    SCRIPT = '''    // The opening loop plays only while it's on screen. With Reduce Motion or data saver the picture stays still until someone presses play.
    (function () {
      var film = document.querySelector('.oc-film'), v = film.querySelector('video'), b = film.querySelector('.oc-pause');
      var calm = matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData), held = calm;
      function go() { if (!v.src) v.src = v.dataset.src; v.muted = true; var p = v.play(); if (p) p.catch(function () {}); }
      function mark() { film.classList.toggle('held', v.paused); b.setAttribute('aria-label', v.paused ? 'ចាក់វីដេអូ។ Play the video' : 'ផ្អាកវីដេអូ។ Pause the video'); }
      v.addEventListener('playing', function () { film.classList.add('on'); }); v.addEventListener('play', mark); v.addEventListener('pause', mark);
      b.hidden = false; mark(); b.addEventListener('click', function () { held = !v.paused; if (held) v.pause(); else go(); });
      if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { if (es[0].isIntersecting && !held) go(); else v.pause(); }, { threshold: 0.15 }).observe(film);
      else if (!calm) go();
      window.kickLoop = v;
    })();
    // One player for every video. The line being spoken lights up in both languages. Without JavaScript the links open the videos themselves.
    (function () {
      var box = document.querySelector('.oc-box'), sets = __SETS__; if (!box || !box.showModal) return;
      var q = function (s) { return box.querySelector(s); }, v = q('video'), frame = q('.oc-frame'), head = q('h2'), lines = q('.oc-lines'), count = q('.oc-count'), set, at, from, tick;
      function words(el, first, k, e) { (first === 'km' ? ['km', 'en'] : ['en', 'km']).forEach(function (g) { var s = document.createElement('span'); s.lang = g; s.textContent = g === 'km' ? k : e; el.append(s, ' '); }); return el; }
      function show(i) {
        at = (i + set.length) % set.length; var d = set[at];
        frame.classList.toggle('tall', !!d.tall); frame.classList.toggle('wide', !!d.wide); box.classList.toggle('is-wide', !!d.wide); head.replaceChildren(); head.className = '';
        if (d.n) { head.textContent = d.n; head.lang = 'en'; head.className = 'nametape'; } else { head.removeAttribute('lang'); head.className = 'duo'; words(head, 'km', d.t[0], d.t[1]); }
        lines.className = 'oc-lines' + (d.tall ? ' small' : ''); lines.replaceChildren.apply(lines, d.l.map(function (l) { var p = document.createElement('p'); if (l[0] === null) p.className = 'note'; return words(p, l[0] === null ? 'km' : d.s, l[2], l[3]); }));
        count.textContent = set.length > 1 ? (at + 1) + ' / ' + set.length : ''; box.classList.toggle('one', set.length < 2);
        v.setAttribute('aria-label', d.n || d.t.join('. ')); v.src = d.src; var p = v.play(); if (p) p.catch(function () {});
      }
      function glow() {
        var d = set[at], t = v.currentTime, on = -1, live = !v.paused && !v.ended;
        d.l.forEach(function (l, i) { if (l[0] !== null && t >= l[0] - 0.12 && t <= l[1] + 1.5) on = i; });
        [].forEach.call(lines.children, function (p, i) { p.classList.toggle('dim', live && on > -1 && i !== on); });
        tick = v.paused ? 0 : requestAnimationFrame(glow);
      }
      v.addEventListener('play', function () { cancelAnimationFrame(tick); glow(); });
      v.addEventListener('ended', glow);
      lines.addEventListener('click', function (e) { var p = e.target.closest('p'); if (!p) return; var l = set[at].l[[].indexOf.call(lines.children, p)]; if (l[0] === null) return; v.currentTime = l[0]; v.play(); });   // tap a line to hear it
      document.addEventListener('click', function (e) {
        var a = e.target.closest('[data-set]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault(); from = a; set = sets[a.dataset.set]; if (window.kickLoop) window.kickLoop.pause();
        box.showModal(); show(+a.dataset.at);
      });
      box.addEventListener('click', function (e) { var s = e.target.closest('[data-step]'); if (s) show(at + +s.dataset.step); });
      box.addEventListener('keydown', function (e) { if (e.target === v) return; if (e.key === 'ArrowRight') show(at + 1); if (e.key === 'ArrowLeft') show(at - 1); });
      box.addEventListener('close', function () { cancelAnimationFrame(tick); v.pause(); v.removeAttribute('src'); v.load(); if (from) from.focus(); });
    })();'''.replace("__SETS__", json.dumps(SETS, ensure_ascii=False, separators=(",", ":")))
    render(f"gyms/cambodia/{g['key']}/index.html", U, g["title"], g["desc"], "article", OG, g["ogalt"],
           [person, website, page, GYM, *vids, faq(U, [(q[1], a[1]) for q, a in g["qa"]]), *press, crumbs([("Zac Crush", SITE + "/"), ("Where to train", SITE + "/gyms/"), ("Cambodia", SITE + "/gyms/cambodia/"), (g["name"], U)])], main, SCRIPT, f"a-blue kh {g['look']}")
print("built", len(GYMS), "more Cambodian gym pages:", ", ".join(g["name"] for g in GYMS))
