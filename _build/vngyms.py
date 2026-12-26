"""Builds a page for each gym in Vietnam under /gyms/vietnam/ (14 of them). Zac asked on December 26, 2026: "Make pages for all the Vietnam gyms and make each a little unique
and connect socials of coaches and gyms and key members", "and their contributions to Saigon Superfights". Everything on them is in data/vn_gyms.py, which also has the rules about links and results.

Same rules as Ocean Club: Vietnamese and English side by side, always both, no language switch; our own words in Vietnamese first and heavy, English light.
What makes each page its own: the order of the sections (flow), one block nobody else has (own), a drawn band (BANDS) and a look in site.css (g-NAME).
Ocean Club and Liên Phong borrow two blocks from here: follow_block and ssf_block, fed by EXTRA in the same data file.
"""
import json, re, sys
from urllib.parse import quote_plus
from shell import CTA, DATA, PLAY, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from vn_gyms import EXTRA, GYMS, MORE

V, nl, UP = "/assets/video/", "\n", "2026-12-26"
def vi(t, tag="span", cls=""): return f'<{tag} lang="vi"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{e_(t)}</{tag}>'
def en(t, tag="span", cls=""): return f'<{tag} lang="en"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{e_(t)}</{tag}>'
def both(t): return vi(t[0]) + " " + en(t[1]) if t[0] != t[1] else f"<span>{e_(t[0])}</span>"      # a name that is the same in both languages is written once
def out(u): return ' target="_blank" rel="noopener"' if u.startswith("http") else ""
def btn(href, t, cls="btn"): return f'<a class="{cls} two-line" href="{e_(href)}"{out(href)}>{both(t)}</a>'
def facing(i, head, ps, more=""):
    return f'''        <div class="facing">
          <h2 class="duo{' one' if head[0] == head[1] else ''}" id="{i}">{both(head)}</h2>
{nl.join("          " + vi(p[0], "p") + en(p[1], "p") for p in ps)}{more}
        </div>'''

# One drawn band per gym: (width of one repeat, what is drawn in it, 44 px high).
BANDS = {
 "g-arkain": (48, '<g fill="none" stroke="currentColor" stroke-width="5"><circle cx="-12" cy="22" r="15"/><circle cx="12" cy="22" r="15"/><circle cx="36" cy="22" r="15"/><circle cx="60" cy="22" r="15"/></g>'),   # grips
 "g-shark": (96, '<path fill="currentColor" d="M10 44C22 30 40 9 72 5c-11 13-9 28-1 39z"/>'),
 "g-ram": (22, '<g fill="currentColor"><path d="M0 5h22v6H0zM0 19h22v6H0zM0 33h22v6H0z"/></g><path class="cut" d="M4 11l5-6M15 11l5-6M4 25l5-6M15 25l5-6M4 39l5-6M15 39l5-6" stroke-width="1.6"/>'),             # the ropes
 "g-gisdio": (0, '<rect y="8" width="100%" height="28" fill="currentColor"/><path d="M0 14h4000M0 30h4000" class="cut" stroke-width="1" stroke-dasharray="7 5"/><rect x="72%" y="8" width="150" height="28" class="tip"/><g class="stripe"><rect x="72%" y="8" width="8" height="28" transform="translate(24)"/><rect x="72%" y="8" width="8" height="28" transform="translate(44)"/><rect x="72%" y="8" width="8" height="28" transform="translate(64)"/><rect x="72%" y="8" width="8" height="28" transform="translate(84)"/></g>'),
 "g-dragon": (44, '<g fill="none" stroke="currentColor" stroke-width="4"><path d="M0 0a22 22 0 0 0 44 0M-22 20a22 22 0 0 0 44 0a22 22 0 0 0 44 0"/></g>'),                                                      # scales
 "g-soi": (40, '<path fill="currentColor" d="M0 0h40L20 26zM-20 44L0 24l20 20zM20 44l20-20 20 20z"/>'),                                                                                                           # teeth
 "g-thaodien": (64, '<path fill="currentColor" d="M0 0h64v18H48l5 16H11l5-16H0z"/>'),                                                                                                                              # the edge of a puzzle mat
 "g-planet": (170, '<path d="M0 22h170" stroke="currentColor" stroke-width="2"/><g fill="currentColor"><circle cx="22" cy="22" r="6"/><circle cx="62" cy="22" r="13"/><circle cx="100" cy="22" r="4"/><circle cx="138" cy="22" r="10"/></g><ellipse cx="62" cy="22" rx="23" ry="6" fill="none" stroke="currentColor" stroke-width="3"/>'),
 "g-hoian": (84, '<path d="M0 3q42 9 84 0" fill="none" stroke="currentColor" stroke-width="2"/><g fill="currentColor"><path d="M34 11h16v4H34zM36 37h12v3H36zM41 40h2v4h-2z"/><ellipse cx="42" cy="26" rx="19" ry="11"/></g>'),   # lanterns
 "g-renzo": (92, '<path fill="currentColor" d="M0 44C6 14 28 4 46 4s40 10 46 40h-9C77 21 60 12 46 12S15 21 9 44z"/><path d="M0 33h92M27 16v17M46 10v23M65 16v17" stroke="currentColor" stroke-width="3"/>'),                 # bridges
 "g-ronin": (46, '<path fill="currentColor" d="M2 44L26 0h11L13 44z"/>'),
 "g-vtt": (66, '<path fill="currentColor" d="M0 44L33 4l33 40H50L33 23 16 44z"/>'),
 "g-jiboia": (52, '<path fill="currentColor" fill-rule="evenodd" d="M0 22L26 2l26 20-26 20zM14 22l12 9 12-9-12-9z"/>'),
 "g-ssc": (120, '<path fill="currentColor" d="M0 18h22v26H0zM26 6h26v38H26zM56 26h18v18H56zM78 12h16v32H78zM98 20h18v24H98z"/>')}
def band(look, first=False):
    w, art = BANDS[look]
    if not w: return f'    <svg class="vg-band" width="100%" height="44" aria-hidden="true">{art}</svg>'
    d = f'<defs><pattern id="mep" width="{w}" height="44" patternUnits="userSpaceOnUse">{art}</pattern></defs>' if first else ""
    return f'    <svg class="vg-band" width="100%" height="44" aria-hidden="true">{d}<rect width="100%" height="44" fill="url(#mep)"/></svg>'

# ---------- blocks ----------
def links(ls):
    if not ls: return ""
    return '<p class="vg-links">' + "".join(f'<a href="{e_(u)}"{out(u)}>' + (both(h) if n == MORE or isinstance(h, tuple) else f'<span class="net">{e_(n)}</span> <b>{e_(h)}</b>') + "</a>" for n, h, u in ls) + "</p>"
def crew(g):
    def body(p): return f'<h3 class="nametape" lang="vi">{e_(p["name"])}</h3><p class="is">{both(p["role"])}</p>' + (f'<p class="heard">{both(p["p"])}</p>' if p.get("p") else "") + links(p.get("links"))
    faces = [p for p in g["crew"] if p.get("pic")]; names = [p for p in g["crew"] if not p.get("pic")]
    a = f'''      <ul class="oc-wall big vg-faces{' solo' if len(faces) == 1 else ''}">
{nl.join(f'        <li class="oc-who"><span class="pic">{pic(p["pic"], "(max-width: 760px) 100vw, 50vw")}</span>{body(p)}</li>' for p in faces)}
      </ul>
''' if faces else ""
    b = f'''      <ul class="vg-names">
{nl.join(f'        <li>{body(p)}</li>' for p in names)}
      </ul>
''' if names else ""
    return f'''    <section class="oc-grown vg-crew" id="nguoi" aria-labelledby="h-crew">
      <div class="wrap">
{facing("h-crew", g["crew_head"], g["crew_p"])}
      </div>
{a}{b}    </section>'''
def own(g):
    o = g["own"]; k = o["kind"]; go = f'\n          <div class="btns">{btn(*o["go"], "btn primary")}</div>' if o.get("go") else ""; mark = "h-own"
    if k == "big": return f'''    <section class="{o['cls']} vg-own vg-big" id="rieng" aria-labelledby="{mark}">
      <div class="wrap">
        <p class="huge" lang="vi">{e_(o['big'])}</p>
{facing(mark, o['head'], o['p'], go)}
      </div>
    </section>'''
    if k == "steps":
        li = nl.join(f'          <li><span class="d">{both(d) if isinstance(d, tuple) else e_(d)}</span><h3 class="duo{" one" if h[0] == h[1] else ""}">' + (f'<a href="{u}">{both(h)}</a>' if u else both(h)) + f'</h3><p>{both(t)}</p></li>' for d, h, t, u in o["items"])
        inner = f'''{facing(mark, o['head'], o['p'], go)}
        <ol class="n{len(o['items'])}{'' if any(x[0] for x in o['items']) else ' plain'}">
{li}
        </ol>'''
        if o.get("pic"): inner = f'''        <div class="vg-with">
          <span class="pic">{pic(o["pic"], "(max-width: 900px) 100vw, 40vw")}</span>
          <div>
{inner}
          </div>
        </div>'''
        return f'''    <section class="{o['cls']} vg-own vg-steps" id="rieng" aria-labelledby="{mark}">
      <div class="wrap">
{inner}
      </div>
    </section>'''
    if k == "cols": return f'''    <section class="{o['cls']} vg-own vg-cols" id="rieng" aria-labelledby="{mark}">
      <div class="wrap">
{facing(mark, o['head'], o['p'])}
        <ul>
{nl.join(f'          <li><h3 class="duo{" one" if h[0] == h[1] else ""}">{both(h)}</h3><p>{both(t)}</p></li>' for h, t in o['items'])}
        </ul>
        <div class="btns">{btn(*o['go'], "btn primary")}</div>
      </div>
    </section>'''
    if k == "duel":
        shot = f'\n      <div class="pic">{pic(o["pic"], "100vw")}</div>' if o.get("pic") else ""
        return f'''    <section class="{o['cls']} vg-own vg-duel" id="rieng" aria-labelledby="{mark}">
      <div class="wrap">
{facing(mark, o['head'], o['p'])}
        <ul>
{nl.join(f'          <li><h3 class="duo{" one" if h[0] == h[1] else ""}">{both(h)}</h3><p>{both(t)}</p></li>' for h, t in o['items'])}
        </ul>
        <div class="btns">{btn(*o['go'], "btn primary")}</div>
      </div>{shot}
    </section>'''
    return f'''    <section class="vg-own vg-album" id="rieng" aria-labelledby="{mark}">
      <div class="wrap">
{facing(mark, o['head'], o['p'], go)}
      </div>
      <ul>
{nl.join(f'        <li><figure>{pic(p, "(max-width: 700px) 100vw, 50vw")}<figcaption>{both(t)}</figcaption></figure></li>' for p, t in o['items'])}
      </ul>
    </section>'''
EV = {"i": ("I", "/saigon-superfights/i/", "4/5/2024", "May 4, 2024"), "ii": ("II", "/saigon-superfights/ii/", "21/9/2024", "September 21, 2024"), "iii": ("III", "/saigon-superfights/iii/", "16/3/2025", "March 16, 2025"),
      "iv": ("IV", "/saigon-superfights/iv/", "15/6/2025", "June 15, 2025"), "v": ("V", "/saigon-superfights/v/", "9/11/2025", "November 9, 2025"),
      "vgi": ("2025", "/vietnam-grappling-invitational/", "22/6/2025, Vietnam Grappling Invitational", "June 22, 2025"), "dalat": ("2027", "/da-lat-superfights/", "Da Lat Superfights", "Da Lat Superfights")}
def ssf_block(g, name):
    rows = nl.join(f'            <li><a class="n" href="{EV[k][1]}">{EV[k][0]}</a><div><p class="d">{both(EV[k][2:])}</p><p class="t">{both(t)}</p></div></li>' for k, t in g["ssf"])
    end = f'<p class="t open">{both(g["ssf_open"])}</p>' if g.get("ssf_open") else ""
    list_ = f'''          <ol>
{rows}
          </ol>''' if rows else ""
    return f'''    <section class="t-viet vg-ssf" id="superfights" aria-labelledby="h-ssf">
      <div class="pic">{pic(g["ssf_pic"], "(max-width: 900px) 100vw, 42vw")}</div>
      <div class="in">
        <span class="star" aria-hidden="true"></span>
        <h2 class="duo" id="h-ssf">{both(g.get("ssf_label", (f"{name} và Saigon Superfights", f"{name} and Saigon Superfights")))}</h2>
        <div class="lead">{vi(g["ssf_p"][0], "p")}{en(g["ssf_p"][1], "p")}</div>
{list_}
        {end}
        <div class="btns">{btn("/saigon-superfights/", ("Tất cả các sự kiện", "Every Saigon Superfights"), "btn primary")}</div>
      </div>
    </section>'''
def follow_block(g):
    p = g.get("follow_p") or ("Trang của chính phòng tập. Chạm một cái là tới.", "The gym’s own pages. One tap and you’re there.")
    rows = nl.join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener"><span class="net">{e_(n)}</span><b>{e_(h)}</b></a></li>' for n, h, u in g["follow"])
    lst = f'''        <ul>
{rows}
        </ul>''' if g["follow"] else f'''        <div class="btns">{btn("/book/", ("Nhắn cho tôi", "Message me"), "btn primary")}</div>'''
    return f'''    <section class="{"kh-follow " if g["follow"] else ""}vg-follow t-deep" id="follow" aria-labelledby="h-follow">
      <div class="wrap">
        <h2 class="duo" id="h-follow">{both(("Theo dõi họ", "Follow them") if g["follow"] else ("Trang của họ?", "Their page?"))}</h2>
        <p class="duo-p">{both(p)}</p>
{lst}
      </div>
    </section>'''
def watch(g, idx):
    def card(p):
        ext = p.get("href", "").startswith("http")
        a = f'<a class="pic" href="{e_(p["href"])}"{out(p["href"])} aria-label="{e_(p["t"][1])}">' if p.get("href") else f'<a class="pic" href="{V}{p["file"]}.mp4" data-at="{idx[p["file"]]}" aria-label="Xem video. Play the video: {e_(p["t"][1])}">'
        when = f'<p class="when">{tc(p["secs"])}</p>' if p.get("secs") else f'<p class="when"><a class="lnk" href="{e_(p["href"])}"{out(p["href"])}>{both(("Xem trên YouTube", "Watch on YouTube") if ext else ("Mở trang", "Open the page"))}</a></p>'
        return f'        <li class="oc-who">{a}{pic(p["pic"], "(max-width: 760px) 100vw, 50vw", alt="")}{PLAY if p.get("file") or ext else ""}</a><h3 class="untaped{" one" if p["t"][0] == p["t"][1] else ""}">{both(p["t"])}</h3><p class="heard">{both(p["q"])}</p>{when}</li>'
    return f'''    <section class="oc-grown vg-watch" id="xem" aria-labelledby="h-watch">
      <div class="wrap">
{facing("h-watch", g["watch_head"], [])}
      </div>
      <ul class="oc-wall big n{len(g['cards'])}{' solo' if len(g['cards']) == 1 else ''}">
{nl.join(card(p) for p in g["cards"])}
      </ul>
    </section>'''

def two_blocks(key, name, english=False):
    """Their part in Superfights and their own pages, for the two gyms whose pages came first. Liên Phong's page is in English only."""
    h = ssf_block(EXTRA[key], name) + nl * 2 + follow_block(EXTRA[key])
    return re.sub(r'<(span|p) lang="vi"[^>]*>.*?</\1> ?', "", h, flags=re.S) if english else h
def same_as(key): return [u for n, h, u in EXTRA[key]["follow"]]

LOOP = '''    // The opening loop plays only while it's on screen. With Reduce Motion or data saver the picture stays still until someone presses play.
    (function () {
      var film = document.querySelector('.oc-film'), v = film.querySelector('video'), b = film.querySelector('.oc-pause');
      var calm = matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData), held = calm;
      function go() { if (!v.src) v.src = v.dataset.src; v.muted = true; var p = v.play(); if (p) p.catch(function () {}); }
      function mark() { film.classList.toggle('held', v.paused); b.setAttribute('aria-label', v.paused ? 'Phát video. Play the video' : 'Dừng video. Pause the video'); }
      v.addEventListener('playing', function () { film.classList.add('on'); }); v.addEventListener('play', mark); v.addEventListener('pause', mark);
      b.hidden = false; mark(); b.addEventListener('click', function () { held = !v.paused; if (held) v.pause(); else go(); });
      if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { if (es[0].isIntersecting && !held) go(); else v.pause(); }, { threshold: 0.15 }).observe(film);
      else if (!calm) go();
      window.gymLoop = v;
    })();'''
BOX = f'''
    <dialog class="oc-box one" aria-labelledby="oc-now">
      <div class="oc-stage">
        <div class="oc-frame wide"><video controls playsinline preload="none"></video></div>
        <div class="oc-side"><h2 id="oc-now" class="duo" tabindex="-1"></h2><div class="oc-lines"></div></div>
      </div>
      <form method="dialog"><button class="btn oc-close" type="submit">{both(("Đóng", "Close"))}</button></form>
    </dialog>'''
PLAYER = '''    // One player. Without JavaScript the link opens the video itself.
    (function () {
      var box = document.querySelector('.oc-box'), set = __SET__, from; if (!box || !box.showModal) return;
      var v = box.querySelector('video'), head = box.querySelector('h2'), lines = box.querySelector('.oc-lines');
      function words(el, t) { t.forEach(function (x, i) { var s = document.createElement('span'); s.lang = i ? 'en' : 'vi'; s.textContent = x; el.append(s, ' '); }); return el; }
      document.addEventListener('click', function (e) {
        var a = e.target.closest('[data-at]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault(); from = a; var d = set[+a.dataset.at]; if (window.gymLoop) window.gymLoop.pause();
        box.classList.add('is-wide'); head.replaceChildren(); words(head, d.t); var p = document.createElement('p'); p.className = 'note'; lines.replaceChildren(words(p, d.q));
        box.showModal(); v.setAttribute('aria-label', d.t.join('. ')); v.src = d.src; var r = v.play(); if (r) r.catch(function () {});
      });
      box.addEventListener('close', function () { v.pause(); v.removeAttribute('src'); v.load(); if (from) from.focus(); });
    })();'''

for g in GYMS:
    U = f"{SITE}/gyms/vietnam/{g['key']}/"; OG = f"{SITE}/assets/og/{g['key']}.jpg"; MAP = "https://www.google.com/maps/search/?api=1&query=" + quote_plus(g["geo"])
    MAP2 = "https://www.google.com/maps/search/?api=1&query=" + quote_plus(g["geo2"]) if g.get("geo2") else ""      # a gym with two addresses
    files = [c for c in g.get("cards", []) if c.get("file")]; idx = {c["file"]: k for k, c in enumerate(files)}
    make = {"own": lambda: own(g), "crew": lambda: crew(g), "ssf": lambda: ssf_block(g, g["name"]), "watch": lambda: watch(g, idx), "follow": lambda: follow_block(g)}
    first = next(k for k in g["flow"]); JUMP = {"own": ("#rieng", ("Câu chuyện", "Their story")), "crew": ("#nguoi", ("Gặp họ", "Meet them")), "watch": ("#xem", ("Xem", "Watch")), "ssf": ("#superfights", ("Ở Superfights", "At Superfights"))}
    second = JUMP["ssf"] if first != "ssf" else JUMP["own"]
    film = f'<video muted loop playsinline preload="none" width="864" height="1080" data-src="{V}{g["film"]}.mp4" aria-hidden="true" tabindex="-1"></video><button type="button" class="oc-pause" aria-label="Dừng video. Pause the video" hidden><svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-pause" d="M3 2h4v12H3zM9 2h4v12H9z" fill="currentColor"/><path class="i-play" d="M3 1l11 7-11 7z" fill="currentColor"/></svg></button>' if g.get("film") else ""
    main = f'''    <section class="page-hero hero-pic {g['hero']} oc-hero vg-hero" aria-labelledby="h-gym">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">Where to train</a><span aria-hidden="true">/</span><a href="/gyms/vietnam/">Vietnam</a><span aria-hidden="true">/</span><span aria-current="page">{e_(g['name'])}</span></nav>
          <h1 id="h-gym" lang="vi">{e_(g.get('h1', g['name']))}</h1>
          <p class="vg-place">{both(g['place'])}</p>
          <p class="oc-pun">{both(g['pun'])}</p>
          <div class="btns">{btn(*JUMP[first], "btn primary")}{btn(*second)}</div>
        </div>
        <div class="pic oc-film">{pic(g['pic'], "(max-width: 960px) 100vw, 50vw", "", "eager")}{film}</div>
      </div>
    </section>
{band(g['look'], True)}
{(nl * 2).join(make[k]() for k in g['flow'])}

    <section class="t-mist" id="where" aria-labelledby="h-where">
      <div class="wrap">
{facing("h-where", ("Đến đó thế nào?", "How do you find it?"), [g['where']], more=f"""
          <div class="btns">{btn(MAP, ("Địa chỉ 1", "First address") if MAP2 else ("Chỉ đường", "Get directions"), "btn primary")}{btn(MAP2, ("Địa chỉ 2", "Second address"), "btn primary") if MAP2 else ""}{btn("/gyms/vietnam/", ("Phòng tập khác ở Việt Nam", "More gyms in Vietnam"))}</div>""")}
        <div class="map oc-map"><iframe title="Bản đồ tới {e_(g['name'])}. Map to {e_(g['name'])}, {e_(g['city'])}" src="https://maps.google.com/maps?q={quote_plus(g['geo'])}&amp;z=16&amp;hl=vi&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 class="duo" id="h-qa">{both(("Hỏi nhanh, đáp nhanh", "Quick answers"))}</h2>
        <div class="answers">
{nl.join(f'          <div><h3 class="duo">{both(q)}</h3>{vi(a[0], "p")}{en(a[1], "p")}</div>' for q, a in g['qa'])}
        </div>
      </div>
    </section>
{band(g['look'])}
{CTA}{BOX if files else ""}'''
    # ---------- structured data ----------
    GYM = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#gym", "name": g["name"], "url": U, "description": g["does"], "sameAs": [u for n, h, u in g["follow"]],
           "address": {"@type": "PostalAddress", "streetAddress": g["street"], "addressLocality": g["city"], "addressCountry": "VN"}, "hasMap": MAP}
    if g.get("street2"): GYM["address"] = [GYM["address"], {**GYM["address"], "streetAddress": g["street2"]}]
    if not GYM["sameAs"]: del GYM["sameAs"]
    staff = [p for p in g.get("crew", []) if re.search(r"coach|founder|instructor|runs|boxing|women", p["role"][1], re.I) and not re.search(r"C88 days|Oakland|partner", p["role"][1])]
    if staff: GYM["employee"] = [{"@type": "Person", "name": p["name"], "jobTitle": p["role"][1], **({"sameAs": s} if (s := [u for n, h, u in p.get("links", []) if u.startswith("http") and n in ("Instagram", "LinkedIn", "YouTube")]) else {})} for p in staff]
    vids = [{"@type": "VideoObject", "@id": f"{U}#{c['file']}-video", "name": f"{c['t'][1].split(',')[0]} | {g['name']}, {g['city']}", "description": c["d"], "thumbnailUrl": f"{SITE}{V}{c['file']}.jpg", "contentUrl": f"{SITE}{V}{c['file']}.mp4", "url": f"{U}#xem",
             "uploadDate": UP + "T00:00:00+07:00", "duration": iso(c["secs"]), "author": Z, "contentLocation": {"@id": GYM["@id"]}} for c in files]
    page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": g["title"], "headline": g["name"], "description": g["desc"], "inLanguage": ["vi", "en"], "isPartOf": {"@id": website["@id"]}, "about": [{"@id": GYM["@id"]}, Z], "mainEntity": {"@id": GYM["@id"]}, "author": Z,
            "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG, **({"video": [{"@id": v["@id"]} for v in vids]} if vids else {})}
    script = nl.join(filter(None, [LOOP if g.get("film") else "", PLAYER.replace("__SET__", json.dumps([{"t": list(c["t"]), "q": list(c["q"]), "src": f"{V}{c['file']}.mp4"} for c in files], ensure_ascii=False, separators=(",", ":"))) if files else ""]))
    render(f"gyms/vietnam/{g['key']}/index.html", U, g["title"], g["desc"], "article", OG, g["ogalt"],
           [person, website, page, GYM, *vids, faq(U, [(q[1], a[1]) for q, a in g["qa"]]), *press, crumbs([("Zac Crush", SITE + "/"), ("Where to train", SITE + "/gyms/"), ("Vietnam", SITE + "/gyms/vietnam/"), (g["name"], U)])], main, script, f"a-blue vg {g['look']}")
print("built", len(GYMS), "Vietnamese gym pages")
