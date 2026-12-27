"""Builds /gyms/vietnam/ocean-club/: Jiu-Jitsu Ocean Club in Tân Hà, Lâm Đồng. Zac asked for it on December 25, 2026: the kids and why they like jiu-jitsu, then Christmas Day wrestling practice and wrestling games. On December 26 came the day with Bảo Lộc Sport Club, which now opens the page (data/ocean_club_meet.py).

Vietnamese and English stand side by side everywhere, like facing pages in a bilingual book. The heavy line is what was said (or the Vietnamese), the light one is the translation.
In the player the line being spoken lights up in both languages at once.
Everything on the page is in data/ocean_club.py. The children are in data/ocean_club_kids.py, which is only there once their parents have agreed; without it the page simply leaves that section out.
The children are kept out of the structured data, the sitemap, the llms files and search snippets on purpose.
"""
import json, sys
from shell import CTA, DATA, PLAY, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
from dalat import CID, LAT, LNG, MAP
from vngyms import same_as, two_blocks
sys.path.insert(0, str(DATA))
from ocean_club import ADULTS, AFTER, D, GAMES, MAIN, PRACTICE, QA
import ocean_club_meet as MEET
try: from ocean_club_kids import KIDS
except ImportError: KIDS = []

U, nl = f"{SITE}/gyms/vietnam/ocean-club/", "\n"
TITLE = "Ocean Club Jiu-Jitsu, Lâm Đồng | Filmed by Zac Crush"
DESC = "Jiu-Jitsu Ocean Club in Tân Hà, outside Đà Lạt, in Vietnamese and English: the day Bảo Lộc Sport Club came, with boxing and grappling, and Christmas wrestling practice."
OG = f"{SITE}/assets/og/ocean-club.jpg"
V = "/assets/video/"
def vi(t, tag="span", cls=""): return f'<{tag} lang="vi"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{e_(t)}</{tag}>'
def en(t, tag="span", cls=""): return f'<{tag} lang="en"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{e_(t)}</{tag}>'
def both(t, first="vi"): return vi(t[0]) + " " + en(t[1]) if first == "vi" else en(t[1]) + " " + vi(t[0])
def facing(i, head, *ps, more=""):
    """A heading and a few words, Vietnamese on the left and English on the right. On a phone, one under the other."""
    return f'''        <div class="facing">
          <h2 class="duo" id="{i}">{both(head)}</h2>
{nl.join("          " + vi(p[0], "p") + en(p[1], "p") for p in ps)}{more}
        </div>'''
def btn(href, t, cls="btn", ext=False): return f'<a class="{cls} two-line" href="{e_(href)}"{" target=_blank rel=noopener" if ext else ""}>{both(t)}</a>'.replace("target=_blank rel=noopener", 'target="_blank" rel="noopener"')

# ---------- the people ----------
for p in KIDS: p.update(file=f"ocean-club-{p['n']}", pic=f"oc-{p['n']}", who=p["who"] + ("" if p.get("sure", True) else "?"))      # a question mark on the tape: the spelling still has to be checked
def quote(p):
    """What they said, without the “my name is” part, because the name is on the tape."""
    q = p.get("q", (1, len(p["lines"])) if p in KIDS else (0, len(p["lines"])))
    if isinstance(q[0], str): return q
    if not p["lines"]: return p["note"]
    a = [x[2:] for x in p["lines"][q[0]:q[1]]]; up = lambda s: s[0].upper() + s[1:]
    return up(" ".join(x[0] for x in a)), up(" ".join(x[1] for x in a))
def said(p):
    if not p["lines"]: return f'<p class="heard">{both(p["note"])}</p>'      # our words, not theirs, so nothing here is heavy
    q, s = quote(p), p["s"]; order = [("vi", q[0]), ("en", q[1])] if s == "vi" else [("en", q[1]), ("vi", q[0])]
    return "".join(f'<p class="{c}" lang="{l}">{e_(t)}</p>' for c, (l, t) in zip(("said", "meant"), order))
def who(p, k, sizes, h="h3"):
    name = f'<{h} class="nametape" lang="vi">{e_(p["who"])}</{h}>' if p.get("who") else f'<{h} class="untaped">{both(p["title"], p["s"])}</{h}>'
    label = f"Xem video của {p['who']}. Play {p['who']}’s video" if p.get("who") else f"Xem video. Play the video: {p['title'][1]}"
    sub = f'<p class="is">{both(p["title"])}</p>' if p.get("who") and p.get("title") else ""
    if p.get("more"): sub += '<p class="follow">' + "".join(f'<a class="lnk" href="{u}">{both(t)}</a>' for t, u in p["more"]) + "</p>"
    return f'''        <li class="oc-who" id="{p['key']}"><a class="pic" href="{V}{p['file']}.mp4" data-set="people" data-at="{k}" aria-label="{e_(label)}">{pic(p["pic"], sizes, alt="")}{PLAY}</a>{name}{sub}{said(p)}</li>'''
PEOPLE = KIDS + ADULTS
kids = f'''    <section class="oc-kids" id="cac-em" aria-labelledby="h-kids" data-nosnippet>
      <div class="wrap">
{facing("h-kids", ("Vì sao em thích Jiu Jitsu?", "Why do you like jiu-jitsu?"),
        ("Tôi hỏi từng em cùng một câu. Có một từ cứ lặp lại mãi: khỏe.", "I asked every one of them the same question. One word kept coming back: khỏe. It means strong and healthy at the same time."),
        ("Chữ đậm là lời các em nói. Chữ mảnh là bản dịch.", "The heavy words are theirs. The light ones are the translation."))}
      </div>
      <ul class="oc-wall">
{nl.join(who(p, k, "(max-width: 760px) 50vw, 25vw") for k, p in enumerate(KIDS))}
        <li class="oc-who oc-all"><button type="button" data-set="people" data-at="0" data-auto>{both(("Xem tất cả các em", "Watch them all"))}</button></li>
      </ul>
    </section>

''' if KIDS else ""
grown = f'''    <section class="oc-grown{"" if KIDS else " first"}" id="nguoi-lon" aria-labelledby="h-grown">
      <div class="wrap">
{facing("h-grown", ("Người lớn cũng phải trả lời.", "The grown-ups had to answer too.") if KIDS else ("Vì sao bạn thích Jiu Jitsu?", "Why do you like jiu-jitsu?"))}
      </div>
      <ul class="oc-wall big">
{nl.join(who(p, len(KIDS) + k, "(max-width: 760px) 100vw, 50vw") for k, p in enumerate(ADULTS))}
      </ul>
    </section>'''

# ---------- the clips ----------
def card(c, kind, k):
    return f'''        <li><a href="{V}ocean-club-{c['key']}.mp4" data-set="{kind}" data-at="{k}"><span class="pic">{pic("oc-" + c["key"], "(max-width: 680px) 58vw, 25vw", alt="")}{PLAY}</span>{vi(c["t"][0], "b")}{en(c["t"][1], cls="line")}<span class="when">{tc(c["secs"])}</span></a></li>'''
def row(cs, kind, label): return f'''      <ul class="reels four" tabindex="0" aria-label="{e_(label)}">
{nl.join(card(c, kind, k) for k, c in enumerate(cs))}
      </ul>'''
ROWS = [MEET.INTRO, MEET.BOXING, MEET.MOMENTS, *MEET.MATCHES, MEET.OPEN]      # the order the player moves through
SO = {6: ("Sáu", "Six"), 7: ("Bảy", "Seven"), 8: ("Tám", "Eight"), 9: ("Chín", "Nine"), 10: ("Mười", "Ten")}[len(MEET.MATCHES)]
def film(c, i, cls, go, more=""):
    """One of the day's films, as a half-and-half band: picture on one side, both languages on the other."""
    k = ROWS.index(c); a = f'href="{V}oc-{c["key"]}.mp4" data-set="meet" data-at="{k}"'
    return f'''    <section class="half {cls} oc-main oc-day" id="{i}" aria-labelledby="h-{i}">
      <a class="pic" {a} aria-label="{e_(go[0])}. {e_(go[1])}">{pic("oc-" + c["key"], "(max-width: 800px) 100vw, 53vw", "")}{PLAY}</a>
      <div>
        <h2 class="duo" id="h-{i}">{both(c["t"])}</h2>
{nl.join("        " + vi(p[0], "p") + en(p[1], "p") for p in c["p"])}
        <div class="btns"><a class="btn primary two-line" {a}>{both(go)}</a>{more}</div>
      </div>
    </section>'''
def match(c): return f'''        <li><a href="{V}oc-{c['key']}.mp4" data-set="meet" data-at="{ROWS.index(c)}"><span class="pic">{pic("oc-" + c["key"], "(max-width: 680px) 58vw, 33vw", alt="")}{PLAY}</span>{vi(c["t"][0], "b")}{en(c["t"][1], cls="line")}<span class="when">{tc(c["secs"])}</span></a></li>'''
meet = f'''    <section class="fresh oc-clips oc-meet" id="giao-luu" aria-labelledby="h-meet">
      <div class="wrap">
        <p class="arrival" style="--fs:.185"><span>Vietnam</span><b>Tân Hà</b><time datetime="{MEET.DAY}">{day(MEET.DAY, True)}</time></p>
{facing("h-meet", ("Ocean Club gặp Bảo Lộc Sport Club", "Ocean Club meets Bảo Lộc Sport Club"),
        ("Người từ khắp Lâm Đồng về Tân Hà. Trẻ em, phụ nữ, võ sĩ quyền anh, hai đội, cùng một tấm thảm.", "People came to Tân Hà from all over Lâm Đồng. Kids, women, boxers, two teams, one mat."),
        ("Cả ngày toàn tiếng Việt, và tiếng hò reo.", "It was all in Vietnamese, and there was a lot of excitement."),
        more=f'{nl}          <p lang="vi"><a class="lnk" href="{MEET.CLUB}" target="_blank" rel="noopener">Bảo Lộc Sport Club trên Facebook</a></p><p lang="en"><a class="lnk" href="{MEET.CLUB}" target="_blank" rel="noopener">Bảo Lộc Sport Club on Facebook</a></p>')}
      </div>
    </section>

{film(MEET.INTRO, "giao-luu-phim", "t-blue", ("Xem phim mở đầu", "Watch the introduction"))}

{film(MEET.BOXING, "quyen-anh", "flip t-red", ("Xem hai trận đấu", "Watch the boxing"))}

{film(MEET.MOMENTS, "khoanh-khac", "t-deep", ("Bật tiếng lên", "Turn it up"))}

    <section class="fresh oc-clips" id="tung-tran" aria-labelledby="h-each">
      <div class="wrap">
{facing("h-each", ("Từng trận một", "The matches, one by one"),
        (f"Thầy Biển làm trọng tài. {SO[0]} trận, theo đúng thứ tự trong ngày.", f"Coach Biển was the referee. {SO[1]} matches, in the order they happened."))}
      </div>
      <ul class="reels three oc-six" tabindex="0" aria-label="Từng trận một. The matches, one by one">
{nl.join(match(c) for c in MEET.MATCHES)}
      </ul>
    </section>

{film(MEET.OPEN, "mo-tham", "flip t-mist", ("Xem open mat", "Watch the open mat"))}'''
main = f'''    <section class="page-hero hero-pic t-deep oc-hero" aria-labelledby="h-oc">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">Where to train</a><span aria-hidden="true">/</span><a href="/gyms/vietnam/">Vietnam</a><span aria-hidden="true">/</span><span aria-current="page">Ocean Club</span></nav>
          <h1 id="h-oc">Ocean Club</h1>
          <p class="oc-pun">{both(("Trên này không có biển. Chỉ có thầy Biển.", "There’s no sea up here in the hills. Just a coach named Biển, and biển means sea."))}</p>
          <div class="btns">{btn("#giao-luu", ("Ngày gặp Bảo Lộc", "The day Bảo Lộc came"), "btn primary")}{btn("#cac-em", ("Gặp các em", "Meet the kids")) if KIDS else btn("#buoi-tap", ("Buổi tập Giáng Sinh", "Christmas practice"))}</div>
        </div>
        <div class="pic oc-film">{pic("oc-hero", "(max-width: 960px) 100vw, 50vw", "", "eager")}<video muted loop playsinline preload="none" width="864" height="1080" data-src="{V}ocean-club-hero.mp4" aria-hidden="true" tabindex="-1"></video><button type="button" class="oc-pause" aria-label="Dừng video. Pause the video" hidden><svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-pause" d="M3 2h4v12H3zM9 2h4v12H9z" fill="currentColor"/><path class="i-play" d="M3 1l11 7-11 7z" fill="currentColor"/></svg></button></div>
      </div>
    </section>

{meet}

{kids}{grown}

    <section class="fresh t-deep oc-clips" id="buoi-tap" aria-labelledby="h-practice">
      <div class="wrap">
        <p class="arrival" style="--fs:.185"><span>Vietnam</span><b>Tân Hà</b><time datetime="{D}">{day(D, True)}</time></p>
{facing("h-practice", ("Buổi tập vật ngày Giáng Sinh", "Christmas Day wrestling practice"),
        ("Chúng tôi bắt đầu khi nắng chiều còn vàng trên thảm. Bài hôm nay: vào bên hông, hông sát hông, rồi nhấc.", "We started while the sun was still gold on the mat. The lesson: get to the side, hip to hip, then lift."),
        more=f'{nl}          <p lang="vi"><a class="lnk" href="/where-is-zac/#{D}">Xem cả ngày Giáng Sinh của tôi</a></p><p lang="en"><a class="lnk" href="/where-is-zac/#{D}">See my whole Christmas Day</a></p>')}
      </div>
{row(PRACTICE, "practice", "Buổi tập vật ngày Giáng Sinh. Christmas Day wrestling practice")}
    </section>

    <section class="fresh oc-clips" id="dau-vat" aria-labelledby="h-games">
      <div class="wrap">
{facing("h-games", ("Trò chơi đấu vật", "Wrestling games"),
        ("Tập xong, cả lớp ngồi quanh thảm. Từng cặp bước vào giữa, thầy Biển làm trọng tài.", "After practice everybody sat down around the mat. Two at a time went in, and Coach Biển was the referee."))}
      </div>
{row(GAMES, "games", "Trò chơi đấu vật. Wrestling games")}
    </section>

    <section class="half t-red oc-main" id="tran-chinh" aria-labelledby="h-main">
      <a class="pic" href="{V}ocean-club-{MAIN['key']}.mp4" data-set="games" data-at="{len(GAMES)}" aria-label="Xem trận chính. Play the main event">{pic("oc-main-event", "(max-width: 800px) 100vw, 47vw")}{PLAY}</a>
      <div>
        <h2 class="duo" id="h-main">{both(MAIN["t"])}</h2>
        {vi(MAIN["p"][0], "p")}{en(MAIN["p"][1], "p")}
        <div class="btns"><a class="btn primary two-line" href="{V}ocean-club-{MAIN['key']}.mp4" data-set="games" data-at="{len(GAMES)}">{both(("Xem trận đấu", "Watch the match"))}</a></div>
      </div>
    </section>

    <section class="fresh oc-clips" id="tap-xong" aria-labelledby="h-after">
      <div class="wrap">
{facing("h-after", ("Tập xong. Giờ thì chụp hình.", "Practice is over. Photo time."),
        ("Cả lớp chụp hình, cúi chào và bắt tay nhau. Rồi Mirko và tôi gồng cơ cùng các em.", "The class took a photo, bowed and shook hands. Then Mirko and I flexed with them."))}
      </div>
{row(AFTER, "after", "Sau buổi tập. After practice")}
    </section>

    <section class="t-mist" id="o-dau" aria-labelledby="h-where">
      <div class="wrap">
{facing("h-where", ("Có gì khi bạn lên tới nơi?", "What’s waiting when you get there?"),
        ("Một tấm thảm rất rộng, một hàng bao cát và cả gia đình cùng tập. Tân Hà cách trung tâm Đà Lạt khoảng 53 km, hơn một tiếng đi ô tô.", "A huge mat, a row of heavy bags and whole families training together. Tân Hà is about 53 km from the middle of Đà Lạt, a little over an hour by car."),
        ("Ngày 20 tháng 2, 2027, Da Lat Superfights diễn ra ngay trên thảm này.", "On February 20, 2027, Da Lat Superfights happens on this same mat."),
        more=f"""
          <div class="btns">{btn("/da-lat-superfights/", ("Da Lat Superfights", "Call your shot"), "btn primary")}{btn("/da-lat-superfights/#videos", ("Tham quan phòng tập", "Take the tour"))}{btn(MAP, ("Chỉ đường", "Get directions"), ext=True)}</div>""")}
        <div class="map oc-map"><iframe title="Bản đồ: Jiu-Jitsu Ocean Club, Tân Hà Lâm Hà, Lâm Đồng. Map to Jiu-Jitsu Ocean Club" src="https://maps.google.com/maps?cid={CID}&amp;z=13&amp;hl=vi&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
      </div>
    </section>

{two_blocks("ocean-club", "Ocean Club")}

    <section class="air" aria-label="Cả nhà Ocean Club. The Ocean Club family">
      <figure class="team">{pic("dl-group", "100vw")}<figcaption>{both(("Cả nhà Ocean Club, 28 tháng 11, 2026", "The Ocean Club family, November 28, 2026"))}</figcaption></figure>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 class="duo" id="h-qa">{both(("Hỏi nhanh, đáp gọn", "Quick answers"))}</h2>
        <div class="answers">
{nl.join(f'          <div><h3 class="duo">{both(q)}</h3>{vi(a[0], "p")}{en(a[1], "p")}</div>' for q, a in QA)}
        </div>
      </div>
    </section>

{CTA}
    <dialog class="oc-box" aria-labelledby="oc-now">
      <div class="oc-stage">
        <div class="oc-frame"><video controls playsinline preload="none"></video></div>
        <div class="oc-side">
          <h2 id="oc-now" tabindex="-1"></h2>
          <div class="oc-lines"></div>
          <div class="oc-nav"><button type="button" class="btn two-line" data-step="-1">{both(("Trước", "Previous"))}</button><button type="button" class="btn two-line" data-step="1">{both(("Tiếp theo", "Next"))}</button><span class="oc-count"></span></div>
        </div>
      </div>
      <form method="dialog"><button class="btn oc-close" type="submit">{both(("Đóng", "Close"))}</button></form>
    </dialog>'''

# ---------- structured data: the gym and the clips, never the children by name ----------
GYM = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": SITE + "/da-lat-superfights/#ocean-club", "name": "Jiu-Jitsu Ocean Club", "alternateName": ["Ocean Club", "Ocean Jiujitsu Club", "BJJ Ocean Club"], "url": U, "description": "Jiu-jitsu, boxing, wrestling and MMA gym in Tân Hà Lâm Hà, Lâm Đồng, Vietnam, owned and coached by Trần Đình Biển.",
       "employee": {"@type": "Person", "name": "Trần Đình Biển", "jobTitle": "Owner and coach"}, "address": {"@type": "PostalAddress", "addressLocality": "Tân Hà Lâm Hà", "addressRegion": "Lâm Đồng", "addressCountry": "VN"}, "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG}, "hasMap": MAP, "sameAs": same_as("ocean-club")}
def video(c, sec):
    return {"@type": "VideoObject", "@id": f"{U}#{c['key']}-video", "name": f"{c['t'][1].rstrip('.!')} | Ocean Club, Christmas Day 2026", "description": c["d"], "thumbnailUrl": f"{SITE}{V}ocean-club-{c['key']}.jpg", "contentUrl": f"{SITE}{V}ocean-club-{c['key']}.mp4", "url": f"{U}#{sec}",
            "uploadDate": D + "T00:00:00+07:00", "dateCreated": D, "duration": iso(c["secs"]), "author": Z, "contentLocation": {"@id": GYM["@id"]}}
def meet_video(c, sec):
    return {"@type": "VideoObject", "@id": f"{U}#{c['key']}-video", "name": f"{c['t'][1].rstrip('.!')} | Ocean Club and Bảo Lộc Sport Club, December 26, 2026", "description": c["d"], "thumbnailUrl": f"{SITE}{V}oc-{c['key']}.jpg", "contentUrl": f"{SITE}{V}oc-{c['key']}.mp4", "url": f"{U}#{sec}",
            "uploadDate": MEET.DAY + "T18:00:00+07:00", "dateCreated": MEET.DAY, "duration": iso(c["secs"]), "author": Z, "contentLocation": {"@id": GYM["@id"]}}
SEC = {"meet-intro": "giao-luu-phim", "meet-boxing": "quyen-anh", "meet-moments": "khoanh-khac", "meet-openmat": "mo-tham"}
vids = [meet_video(c, SEC.get(c["key"], "tung-tran")) for c in ROWS] + [video(c, "buoi-tap") for c in PRACTICE] + [video(c, "dau-vat") for c in GAMES] + [video(MAIN, "tran-chinh")] + [video(c, "tap-xong") for c in AFTER]
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Ocean Club", "description": DESC, "inLanguage": ["vi", "en"], "isPartOf": {"@id": website["@id"]}, "about": [{"@id": GYM["@id"]}, Z], "mainEntity": {"@id": GYM["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": D, "dateModified": MEET.DAY, "video": [{"@id": v["@id"]} for v in vids], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}

# ---------- what the player needs ----------
def entry(p): return {"n": p.get("who", ""), "t": list(p["title"]) if p.get("title") else [], "src": f"{V}{p['file']}.mp4", "s": p["s"], "l": [list(x) for x in p["lines"]] or [[None, None, *p["note"]]]}
def clip(c): return {"n": "", "t": list(c["t"]), "src": f"{V}ocean-club-{c['key']}.mp4", "s": c.get("s", "vi"), "tall": c.get("tall", 1), "l": [list(x) for x in c.get("lines", [])]}
def meet_clip(c): return {"n": "", "t": list(c["t"]), "src": f"{V}oc-{c['key']}.mp4", "s": "vi", "l": [[None, None, *p] for p in c.get("p", [])]}
SETS = {"meet": [meet_clip(c) for c in ROWS], "people": [entry(p) for p in PEOPLE], "practice": [clip(c) for c in PRACTICE], "games": [clip(c) for c in [*GAMES, MAIN]], "after": [clip(c) for c in AFTER]}
SCRIPT = '''    // The opening loop plays only while it's on screen. With Reduce Motion or data saver the picture stays still until someone presses play.
    (function () {
      var film = document.querySelector('.oc-film'), v = film.querySelector('video'), b = film.querySelector('.oc-pause');
      var calm = matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData), held = calm;
      function go() { if (!v.src) v.src = v.dataset.src; v.muted = true; var p = v.play(); if (p) p.catch(function () {}); }
      function mark() { film.classList.toggle('held', v.paused); b.setAttribute('aria-label', v.paused ? 'Phát video. Play the video' : 'Dừng video. Pause the video'); }
      v.addEventListener('playing', function () { film.classList.add('on'); }); v.addEventListener('play', mark); v.addEventListener('pause', mark);
      b.hidden = false; mark(); b.addEventListener('click', function () { held = !v.paused; if (held) v.pause(); else go(); });
      if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { if (es[0].isIntersecting && !held) go(); else v.pause(); }, { threshold: 0.15 }).observe(film);
      else if (!calm) go();
      window.oceanLoop = v;
    })();
    // One player for the people and the clips. The line being spoken lights up in Vietnamese and English together. Without JavaScript the links open the videos themselves.
    (function () {
      var box = document.querySelector('.oc-box'), sets = __SETS__; if (!box || !box.showModal) return;
      var q = function (s) { return box.querySelector(s); }, v = q('video'), frame = q('.oc-frame'), head = q('h2'), lines = q('.oc-lines'), count = q('.oc-count'), set, at, auto, from, tick, wait;
      function words(el, d, vi, en) { (d.s === 'vi' ? ['vi', 'en'] : ['en', 'vi']).forEach(function (g) { var s = document.createElement('span'); s.lang = g; s.textContent = g === 'vi' ? vi : en; el.append(s, ' '); }); return el; }
      function show(i) {
        clearTimeout(wait); at = (i + set.length) % set.length; var d = set[at];
        frame.classList.toggle('tall', !!d.tall); head.replaceChildren(); head.className = '';
        if (d.n) { head.textContent = d.n; head.lang = 'vi'; head.className = 'nametape'; } else { head.removeAttribute('lang'); head.className = 'duo'; words(head, { s: 'vi' }, d.t[0], d.t[1]); }
        lines.className = 'oc-lines' + (d.tall ? ' small' : ''); lines.replaceChildren.apply(lines, d.l.map(function (l) { var p = document.createElement('p'); if (l[0] === null) p.className = 'note'; return words(p, d, l[2], l[3]); }));
        count.textContent = (at + 1) + ' / ' + set.length; v.setAttribute('aria-label', d.n || d.t.join('. ')); v.src = d.src; var p = v.play(); if (p) p.catch(function () {});
      }
      function glow() {
        var d = set[at], t = v.currentTime, on = -1, live = !v.paused && !v.ended && d.l.length > 1;
        d.l.forEach(function (l, i) { if (l[0] !== null && t >= l[0] - 0.12 && (!d.tall || t <= l[1])) on = i; });
        [].forEach.call(lines.children, function (p, i) { p.classList.toggle('dim', live && (d.tall ? on > -1 && i !== on : i !== Math.max(on, 0))); });
        tick = v.paused ? 0 : requestAnimationFrame(glow);
      }
      v.addEventListener('play', function () { cancelAnimationFrame(tick); glow(); });
      v.addEventListener('ended', function () { glow(); if (auto && at < set.length - 1) wait = setTimeout(function () { show(at + 1); }, 700); });
      document.addEventListener('click', function (e) {
        var a = e.target.closest('[data-set]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault(); from = a; auto = 'auto' in a.dataset; set = sets[a.dataset.set]; if (window.oceanLoop) window.oceanLoop.pause();
        box.showModal(); show(+a.dataset.at);
      });
      box.addEventListener('click', function (e) { var s = e.target.closest('[data-step]'); if (s) show(at + +s.dataset.step); });
      box.addEventListener('keydown', function (e) { if (e.target === v) return; if (e.key === 'ArrowRight') show(at + 1); if (e.key === 'ArrowLeft') show(at - 1); });
      box.addEventListener('close', function () { clearTimeout(wait); cancelAnimationFrame(tick); auto = false; v.pause(); v.removeAttribute('src'); v.load(); if (from) from.focus(); });   // letting go of the video frees the connection for the next one
    })();'''.replace("__SETS__", json.dumps(SETS, ensure_ascii=False, separators=(",", ":")))
render("gyms/vietnam/ocean-club/index.html", U, TITLE, DESC, "article", OG, "Coach Biển smiling in the evening sun at Jiu-Jitsu Ocean Club",
       [person, website, page, GYM, *vids, faq(U, [(q[1], a[1]) for q, a in QA]), *press, crumbs([("Zac Crush", SITE + "/"), ("Where to train", SITE + "/gyms/"), ("Vietnam", SITE + "/gyms/vietnam/"), ("Ocean Club", U)])], main, SCRIPT, "a-blue")
print("built the Ocean Club page:", len(KIDS), "children,", len(ADULTS), "grown-ups,", len(PRACTICE) + len(GAMES) + 1 + len(AFTER), "clips,", len(ROWS), "films from the day with Bảo Lộc")
