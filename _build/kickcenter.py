"""Builds /gyms/cambodia/kick-center/: The Kick Center in Phnom Penh, where Chris Kennedy teaches. Zac asked for it on December 26, 2026:
a page for every gym in Cambodia in the Ocean Club format, in Khmer and English, with Cambodia's flag and colours used generously, starting with his gym visit with Chris.

Khmer and English stand side by side everywhere, like the Vietnamese and English on Ocean Club. Headings: Khmer first. Spoken lines: the words that were said are heavy, the other language is the translation.
On this page only, blue and red are the flag's own blue and red (body.kh in site.css), and the flag is drawn by FLAG below.
Everything on the page is in data/kick_center.py.
"""
import json, sys
from urllib.parse import quote_plus
from shell import CTA, DATA, PLAY, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from kick_center import BOX, COACH, COMMUNITY, D, GIFTS, LEG, QA, SAID

U, nl = f"{SITE}/gyms/cambodia/kick-center/", "\n"
UP = "2026-12-26"
TITLE = "The Kick Center, Phnom Penh | Chris Kennedy’s Class, with Zac Crush"
DESC = "The Kick Center in Phnom Penh, in Khmer and English: coach Chris Kennedy teaches the Jungle Grind team, breaks down a boxing round and sits down with Zac Crush."
OG = f"{SITE}/assets/og/kick-center.jpg"
V = "/assets/video/"
GEO = "The Kick Center Sorya Center Point Phnom Penh"
MAP = "https://www.google.com/maps/search/?api=1&query=" + quote_plus(GEO)
# Cambodia's flag, 25:16: blue, red, blue, and the temple in white. The temple is simplified to its three front towers.
FLAG = ('<svg class="kh-flag" viewBox="0 0 25 16" role="img" aria-label="ទង់ជាតិកម្ពុជា។ The flag of Cambodia"><path fill="#032ea1" d="M0 0h25v16H0z"/><path fill="#e00025" d="M0 4h25v8H0z"/>'
        '<path fill="#fff" d="M7.6 10.5h9.8v.8H7.6zM8.3 9.7h8.4v.8H8.3zM8.8 8.7h7.4v1H8.8zM12.5 4.8l.85 2.2v1.7h-1.7V7zM10 6.1l.62 1.6v1H9.38v-1zM15 6.1l.62 1.6v1h-1.24v-1z"/></svg>')
BAND = '    <div class="kh-band" aria-hidden="true"></div>\n'
def km(t, tag="span", cls=""): return f'<{tag} lang="km"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{e_(t)}</{tag}>'
def en(t, tag="span", cls=""): return f'<{tag} lang="en"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{e_(t)}</{tag}>'
def both(t, first="km"): return km(t[0]) + " " + en(t[1]) if first == "km" else en(t[1]) + " " + km(t[0])
def facing(i, head, *ps, more=""):
    return f'''        <div class="facing">
          <h2 class="duo" id="{i}">{both(head)}</h2>
{nl.join("          " + km(p[0], "p") + en(p[1], "p") for p in ps)}{more}
        </div>'''
def btn(href, t, cls="btn", ext=False): return f'<a class="{cls} two-line" href="{e_(href)}"' + (' target="_blank" rel="noopener"' if ext else "") + f'>{both(t)}</a>'

def who(p, k):
    name = f'<h3 class="nametape" lang="en">{e_(p["who"])}</h3><p class="is">{both(p["title"])}</p>' if p.get("who") else f'<h3 class="untaped">{both(p["title"])}</h3>'
    label = f"ចាក់វីដេអូ។ Play the video: {p['title'][1]}"
    return f'''        <li class="oc-who" id="{p['key']}"><a class="pic" href="{V}{p['file']}.mp4" data-set="coach" data-at="{k}" aria-label="{e_(label)}">{pic(p["pic"], "(max-width: 760px) 100vw, 50vw", alt="")}{PLAY}</a>{name}<p class="said" lang="en">{e_(p["q"][1])}</p><p class="meant" lang="km">{e_(p["q"][0])}</p><p class="when">{tc(p["secs"])}</p></li>'''
def half(c, k, flip=False):
    return f'''    <section class="half {c['cls']} oc-main kc-half{" flip" if flip else ""}" id="{c['key']}" aria-labelledby="h-{c['key']}">
      <a class="pic" href="{V}kick-center-{c['key']}.mp4" data-set="class" data-at="{k}" aria-label="ចាក់វីដេអូ។ Play the video: {e_(c['t'][1])}">{pic(c["pic"], "(max-width: 800px) 100vw, 47vw")}{PLAY}</a>
      <div>
        <h2 class="duo" id="h-{c['key']}">{both(c["t"])}</h2>
        {km(c["p"][0], "p")}{en(c["p"][1], "p")}
        <div class="btns"><a class="btn primary two-line" href="{V}kick-center-{c['key']}.mp4" data-set="class" data-at="{k}">{both(c["go"])}</a><span class="when">{tc(c["secs"])}</span></div>
      </div>
    </section>'''

main = f'''    <section class="page-hero hero-pic t-blue oc-hero kc-hero" aria-labelledby="h-kc">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">Where to train</a><span aria-hidden="true">/</span><a href="/gyms/cambodia/">Cambodia</a><span aria-hidden="true">/</span><span aria-current="page">The Kick Center</span></nav>
          <p class="kc-place">{FLAG}{km("ភ្នំពេញ កម្ពុជា")}</p>
          <h1 id="h-kc">The Kick Center</h1>
          <p class="oc-pun">{both(("ឡើងទៅជាន់ទី៥ នៃផ្សារទំនើបមួយ។ គ្រូ Chris Kennedy នៅលើកម្រាល កំពុងបង្រៀនអ្នកណាក៏ដោយដែលដើរចូលមក។", "Go up to the fifth floor of a shopping mall. Chris Kennedy is on the mat, teaching whoever walks in."))}</p>
          <div class="btns">{btn("#leg-drag", ("មើលគាត់បង្រៀន", "Watch him teach"), "btn primary")}{btn("#interview", ("ស្តាប់បទសម្ភាសន៍", "Hear the interview"))}</div>
        </div>
        <div class="pic oc-film">{pic("kc-hero", "(max-width: 960px) 100vw, 50vw", "", "eager")}<video muted loop playsinline preload="none" width="864" height="1080" data-src="{V}kick-center-hero.mp4" aria-hidden="true" tabindex="-1"></video><button type="button" class="oc-pause" aria-label="ផ្អាកវីដេអូ។ Pause the video" hidden><svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-pause" d="M3 2h4v12H3zM9 2h4v12H9z" fill="currentColor"/><path class="i-play" d="M3 1l11 7-11 7z" fill="currentColor"/></svg></button></div>
      </div>
    </section>
{BAND}
    <section class="oc-grown first" id="kru" aria-labelledby="h-coach">
      <div class="wrap">
        <p class="arrival" style="--fs:.15"><span>Cambodia</span><b>Phnom Penh</b><time datetime="{D}">{day(D, True)}</time></p>
{facing("h-coach", ("គ្រូដែលផ្តល់ឲ្យអស់ពីចិត្ត", "The coach who gives it all away"),
        ("ក្មេងៗរបស់ខ្ញុំជិះឡានក្រុងចុះមកពីរតនគិរី។ Chris មិនដែលជួបពួកគេពីមុនទេ។ គាត់បង្វឹកពួកគេដូចសិស្សរបស់គាត់ផ្ទាល់ រួចគាត់បង្វឹកខ្ញុំថែមទៀត។", "My guys rode the bus down from Ratanakiri. Chris had never met them. He coached them like they were his own, and then he coached me too."),
        ("អក្សរដិតជាសម្ដីរបស់គាត់។ អក្សរស្រាលជាការបកប្រែ។", "The heavy words are his. The light ones are the translation."))}
      </div>
      <ul class="oc-wall big">
{nl.join(who(p, k) for k, p in enumerate(COACH))}
      </ul>
    </section>

{half(LEG, 0)}

    <section class="t-red kc-gifts" id="gifts" aria-labelledby="h-gifts">
      <div class="wrap">
        <h2 class="duo" id="h-gifts">{both(("អ្វីដែលគាត់ផ្តល់ឲ្យសិស្ស", "What he gives his students"))}</h2>
        <ol>
{nl.join(f'          <li><b class="num" lang="km" aria-hidden="true">{n}</b><h3 class="duo">{both(h)}</h3>{km(p[0], "p")}{en(p[1], "p")}</li>' for n, h, p in GIFTS)}
        </ol>
      </div>
    </section>

{half(BOX, 1, True)}
{BAND}
    <section class="kc-community" id="community" aria-labelledby="h-community">
      <div class="wrap">
{facing("h-community", ("សម្រាប់សហគមន៍ក្បាច់គុនកម្ពុជា", "For Cambodia’s martial arts community"), *COMMUNITY)}
        <blockquote class="kc-said">{FLAG}<p lang="en">{e_(SAID[1])}</p><p lang="km">{e_(SAID[0])}</p><footer>Chris Kennedy</footer></blockquote>
        <div class="btns">{btn("/interviews/chris-kennedy/", ("បទសម្ភាសន៍ទាំងមូល", "The whole interview"), "btn primary")}{btn("/cambodia/", ("ខ្ញុំនៅកម្ពុជា", "Zac Crush in Cambodia"))}</div>
      </div>
    </section>

    <section class="t-mist" id="where" aria-labelledby="h-where">
      <div class="wrap">
{facing("h-where", ("រកក្លឹបនេះនៅឯណា?", "How do you find it?"),
        ("ជាន់ទី៥ នៃ Sorya Center Point ផ្លូវលេខ ៦៣ កណ្តាលរាជធានីភ្នំពេញ។ Chris បង្រៀនចំបាប់នៅទីនេះ ហើយក្លឹបក៏មានការ៉ាតេសម្រាប់កុមារផងដែរ។", "Level 5 of Sorya Center Point, on Street 63 in the middle of Phnom Penh. Chris teaches grappling and wrestling here, and the gym has karate for kids too."),
        more=f"""
          <div class="btns">{btn(MAP, ("មើលផែនទី", "Get directions"), "btn primary", True)}{btn("/gyms/cambodia/", ("ក្លឹបផ្សេងទៀតនៅកម្ពុជា", "More gyms in Cambodia"))}</div>""")}
        <div class="map oc-map"><iframe title="ផែនទី៖ The Kick Center, Sorya Center Point, ភ្នំពេញ។ Map to The Kick Center, Phnom Penh" src="https://maps.google.com/maps?q={quote_plus(GEO)}&amp;z=16&amp;hl=km&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 class="duo" id="h-qa">{both(("សំណួរខ្លី ចម្លើយខ្លី", "Quick answers"))}</h2>
        <div class="answers">
{nl.join(f'          <div><h3 class="duo">{both(q)}</h3>{km(a[0], "p")}{en(a[1], "p")}</div>' for q, a in QA)}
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
CHRIS = {"@type": "Person", "@id": SITE + "/interviews/chris-kennedy/#chris-kennedy", "name": "Chris Kennedy", "jobTitle": "Grappling and wrestling coach", "description": "Grappling and wrestling coach in Phnom Penh, Cambodia.", "workLocation": {"@type": "City", "name": "Phnom Penh"}}
GYM = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#gym", "name": "The Kick Center", "url": U, "description": "Martial arts gym in Phnom Penh, Cambodia, where Chris Kennedy teaches grappling and wrestling. It also has karate for kids.",
       "employee": {"@id": CHRIS["@id"]}, "address": {"@type": "PostalAddress", "streetAddress": "Level 5, Sorya Center Point, Street 63", "addressLocality": "Phnom Penh", "addressCountry": "KH"}, "hasMap": MAP}
def video(c):
    return {"@type": "VideoObject", "@id": f"{U}#{c['key']}-video", "name": f"{c['t'][1].rstrip('.!')} | Chris Kennedy at The Kick Center, Phnom Penh", "description": c["d"], "thumbnailUrl": f"{SITE}{V}kick-center-{c['key']}.jpg", "contentUrl": f"{SITE}{V}kick-center-{c['key']}.mp4", "url": f"{U}#{c['key']}",
            "uploadDate": UP + "T00:00:00+07:00", "dateCreated": D, "duration": iso(c["secs"]), "author": Z, "contentLocation": {"@id": GYM["@id"]}}
vids = [video(LEG), video(BOX)]
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "The Kick Center", "description": DESC, "inLanguage": ["km", "en"], "isPartOf": {"@id": website["@id"]}, "about": [{"@id": GYM["@id"]}, {"@id": CHRIS["@id"]}, Z], "mainEntity": {"@id": GYM["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "video": [{"@id": v["@id"]} for v in vids], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}

# ---------- what the player needs ----------
def entry(p): return {"n": p.get("who", ""), "t": list(p["title"]), "src": f"{V}{p['file']}.mp4", "s": p["s"], "l": [list(x) for x in p["lines"]]}
def clip(c): return {"n": "", "t": list(c["t"]), "src": f"{V}kick-center-{c['key']}.mp4", "s": c["s"], "tall": 1, "l": [list(x) for x in c["lines"]]}
SETS = {"coach": [entry(p) for p in COACH], "class": [clip(LEG), clip(BOX)]}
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
    // One player for every video. The line being spoken lights up in English and Khmer together. Without JavaScript the links open the videos themselves.
    (function () {
      var box = document.querySelector('.oc-box'), sets = __SETS__; if (!box || !box.showModal) return;
      var q = function (s) { return box.querySelector(s); }, v = q('video'), frame = q('.oc-frame'), head = q('h2'), lines = q('.oc-lines'), count = q('.oc-count'), set, at, from, tick;
      function words(el, first, k, e) { (first === 'km' ? ['km', 'en'] : ['en', 'km']).forEach(function (g) { var s = document.createElement('span'); s.lang = g; s.textContent = g === 'km' ? k : e; el.append(s, ' '); }); return el; }
      function show(i) {
        at = (i + set.length) % set.length; var d = set[at];
        frame.classList.toggle('tall', !!d.tall); head.replaceChildren(); head.className = '';
        if (d.n) { head.textContent = d.n; head.lang = 'en'; head.className = 'nametape'; } else { head.removeAttribute('lang'); head.className = 'duo'; words(head, 'km', d.t[0], d.t[1]); }
        lines.className = 'oc-lines' + (d.tall ? ' small' : ''); lines.replaceChildren.apply(lines, d.l.map(function (l) { return words(document.createElement('p'), d.s, l[2], l[3]); }));
        count.textContent = (at + 1) + ' / ' + set.length; v.setAttribute('aria-label', d.n || d.t.join('. ')); v.src = d.src; var p = v.play(); if (p) p.catch(function () {});
      }
      function glow() {
        var d = set[at], t = v.currentTime, on = -1, live = !v.paused && !v.ended;
        d.l.forEach(function (l, i) { if (t >= l[0] - 0.12 && t <= l[1] + 1.5) on = i; });
        [].forEach.call(lines.children, function (p, i) { p.classList.toggle('dim', live && on > -1 && i !== on); });
        tick = v.paused ? 0 : requestAnimationFrame(glow);
      }
      v.addEventListener('play', function () { cancelAnimationFrame(tick); glow(); });
      v.addEventListener('ended', glow);
      lines.addEventListener('click', function (e) { var p = e.target.closest('p'); if (!p) return; v.currentTime = set[at].l[[].indexOf.call(lines.children, p)][0]; v.play(); });   // tap a line to hear it
      document.addEventListener('click', function (e) {
        var a = e.target.closest('[data-set]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault(); from = a; set = sets[a.dataset.set]; if (window.kickLoop) window.kickLoop.pause();
        box.showModal(); show(+a.dataset.at);
      });
      box.addEventListener('click', function (e) { var s = e.target.closest('[data-step]'); if (s) show(at + +s.dataset.step); });
      box.addEventListener('keydown', function (e) { if (e.target === v) return; if (e.key === 'ArrowRight') show(at + 1); if (e.key === 'ArrowLeft') show(at - 1); });
      box.addEventListener('close', function () { cancelAnimationFrame(tick); v.pause(); v.removeAttribute('src'); v.load(); if (from) from.focus(); });
    })();'''.replace("__SETS__", json.dumps(SETS, ensure_ascii=False, separators=(",", ":")))
render("gyms/cambodia/kick-center/index.html", U, TITLE, DESC, "article", OG, "Chris Kennedy teaching a guard pass on the mat at The Kick Center in Phnom Penh",
       [person, website, page, GYM, CHRIS, *vids, faq(U, [(q[1], a[1]) for q, a in QA]), *press, crumbs([("Zac Crush", SITE + "/"), ("Where to train", SITE + "/gyms/"), ("Cambodia", SITE + "/gyms/cambodia/"), ("The Kick Center", U)])], main, SCRIPT, "a-blue kh")
print("built The Kick Center page:", len(COACH) + 2, "videos")
