"""Builds /da-lat-superfights/: Zac's next grappling event, February 20, 2027, at Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng.

Facts: Zac (date and venue, Dec 23, 2026), his gym tour (assets/video/ocean-club-tour.mp4), the sign on the gym (coach Trần Đình Biển) and Google Maps (place, 53 km and a little over an hour by car from the middle of Đà Lạt).
Still open: the card, the rules, the start time and tickets. When they're set, add them to the facts, the answers and the Event data below. After the event, put the results here.
Photos: Zac's camera roll, November 27 and 28, 2026. He's happy to have the club's kids in them. No names or ages of anyone under 18.

Sign-up (#join, Zac asked Dec 24, 2026: as easy as it gets, and show who registered). The form posts to /api/dalat/join, the wall reads /api/dalat (netlify/functions/dalat-*.mjs, rules in netlify/lib/dalat.mjs).
Watching asks for a name and a gym. Competing adds weight and a phone number, which only Zac's private list shows. Under 18: a parent signs up, and the wall says "Young grappler" with no name and no weight.
"""
from urllib.parse import quote
from cinema import BOX, JS
from shell import CTA, PLAY, SITE, W, Z, crumbs, day, e_, faq, iso, person, pic, press, render, website

U = f"{SITE}/da-lat-superfights/"
TITLE = "Da Lat Superfights | February 20, 2027, Lâm Đồng, Vietnam"
DESC = "Da Lat Superfights is Zac Crush’s next grappling event: Saturday, February 20, 2027, at Jiu-Jitsu Ocean Club in Tân Hà, outside Đà Lạt. How to get there and how to compete."
UP = "2026-12-23"; DATE = "2027-02-20"; OG = f"{SITE}/assets/og/da-lat-superfights.jpg"
MAP = "https://maps.app.goo.gl/aytCKECHLD6Q6KNk8"; LAT, LNG = 11.7449277, 108.2073105; CID = 0xebfd082b86a481f2
WA = "https://wa.me/15406180904?text="
FIGHT = WA + quote("Hi Zac, I'd like to sign up for Da Lat Superfights on February 20. My name, gym and weight:")
HELP = WA + quote("Hi Zac, I'd like to talk about sponsoring or helping with Da Lat Superfights.")
CLIPS = [
    dict(key="tour", src="/assets/video/ocean-club-tour.mp4", vtt="/assets/video/ocean-club-tour.vtt", secs=97, date="2026-12-10", pic="dl-tour", b="A walk around the gym", line="Mats, bags, bunk beds, kitchen, garden.", len="1:37",
         name="A tour of Jiu-Jitsu Ocean Club with Zac Crush", desc="Zac Crush shows you around Jiu-Jitsu Ocean Club in Tân Hà, Lâm Đồng, the home of Da Lat Superfights."),
    dict(key="seminar", id="MMaup1mS_qs", secs=21, date="2026-12-01", pic="dalat", b="Two days of wrestling", line="The seminar I taught there in November.", len="0:21",
         name="From The Jungle to Da Lat, Vietnam: 2-Day Youth Grappling Highlights!", desc="Highlights of the two-day wrestling seminar Zac Crush taught at Jiu-Jitsu Ocean Club in November 2026."),
    dict(key="road", id="vz1W6jmA-0Q", secs=21, date="2026-11-30", pic="dl-pond", b="The road from Ratanakiri", line="Over the border and up into the hills.", len="0:21",
         name="Hitting the Road From Ratanakiri to Vietnam (2-Day Wrestling Seminar in Da Lat!)", desc="Zac Crush travels from Ratanakiri, Cambodia, to Đà Lạt, Vietnam, to teach a wrestling seminar."),
    dict(key="superfight", id="iDCKg2yT3FY", wide=True, pic="corner", b="What a superfight looks like", line="Me against Michael Cox in Saigon.", len="", name="Zac Crush vs Michael Cox, Thursday Night Superfights"),
]
def card(c):
    src = f'data-id="{c["id"]}"' if "id" in c else f'data-src="{c["src"]}" data-captions-src="{c["vtt"]}"'
    return f'''        <li><button type="button" {src} {"data-wide" if c.get("wide") else "data-tall"} data-title="{e_(c['name'])}"><span class="pic">{pic(c["pic"], "(max-width: 680px) 58vw, 25vw", alt="")}{PLAY}</span><b>{e_(c['b'])}</b><span class="line">{e_(c['line'])}</span>{f'<span class="when">{c["len"]}</span>' if c["len"] else ""}</button></li>'''
FACTS = [("When", "Saturday, February 20, 2027"), ("Where", "Jiu-Jitsu Ocean Club, Tân Hà Lâm Hà, Lâm Đồng, Vietnam"), ("What", "Grappling superfights"), ("Created by", "Zac Crush, who also made Saigon Superfights"),
         ("Gym coach", "Trần Đình Biển"), ("Still to come", "The card, the rules, the start time and tickets. They’ll go up on this page.")]
QA = [("When is Da Lat Superfights?", "Saturday, February 20, 2027. The start time isn’t set yet."),
      ("Where is it?", "At Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng, in Vietnam’s Central Highlands."),
      ("Is that in the city of Đà Lạt?", "No, it’s in the hills outside it. From the middle of Đà Lạt it’s about 53 km, a little over an hour by car, so plan your ride and your hotel around that."),
      ("Can I compete?", "Yes. Sign up on this page with your name, your gym, your weight and a phone number. The card isn’t set yet."),
      ("Who can come?", "Everyone. Adults, children and every gym in Vietnam are invited. For anyone under 18, a parent signs up."),
      ("Can I just come and watch?", "Yes, come. Say hello to Zac and the jungle team. If you have a story, he’ll have a microphone."),
      ("Who’s behind it?", "Zac Crush. He created Saigon Superfights, which ran five times between 2024 and 2025, and Phnom Penh Superfights in Cambodia.")]
nl = "\n"
main = f'''    <section class="page-hero hero-pic t-viet" aria-labelledby="h-dl">
      <div class="wrap">
        <div>
          <span class="star" aria-hidden="true"></span>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/schedule/">Schedule</a><span aria-hidden="true">/</span><span aria-current="page">Da Lat Superfights</span></nav>
          <h1 id="h-dl">Da Lat Superfights</h1>
          <p class="lede">Grappling goes up into the hills. Come and compete, or come and watch.</p>
          <div class="meta"><time datetime="{DATE}">Saturday, February 20, 2027</time><span>Jiu-Jitsu Ocean Club, Lâm Đồng</span></div>
          <div class="btns"><a class="btn primary" href="#join">Sign up</a><a class="btn" href="#map">How to get there</a></div>
        </div>
        {pic("dl-coach", "(max-width: 960px) 100vw, 50vw", "tall", "eager")}
      </div>
    </section>

    <section class="t-deep" id="join" aria-labelledby="h-join" data-closes="2027-02-21T00:00:00+07:00">
      <div class="wrap split joining">
        <div>
          <h2 id="h-join">Are you in?</h2>
          <p class="lede">Adults, kids and every gym in Vietnam. <span lang="vi">Người lớn, trẻ em và mọi phòng tập đều được mời.</span></p>
          <form class="req join" novalidate aria-labelledby="h-join" hidden>
            <fieldset class="wide"><legend class="sr-only">What are you coming to do?</legend>
              <label><input type="radio" name="kind" value="compete" checked><span>Compete <span lang="vi">Thi đấu</span></span></label>
              <label><input type="radio" name="kind" value="watch"><span>Watch <span lang="vi">Đến xem</span></span></label>
            </fieldset>
            <div><label for="jn-name"><span data-adult>Your name <span lang="vi">Tên</span></span><span data-minor hidden>Parent’s name <span lang="vi">Tên phụ huynh</span></span></label><input id="jn-name" name="name" type="text" autocomplete="name" maxlength="40" enterkeyhint="next" aria-describedby="jn-name-e" required><small class="err" id="jn-name-e"></small></div>
            <div><label for="jn-gym">Gym <span lang="vi">Phòng tập</span></label><input id="jn-gym" name="gym" type="text" autocomplete="organization" maxlength="50" enterkeyhint="next" placeholder="No gym? Leave it empty" aria-describedby="jn-gym-e"><small class="err" id="jn-gym-e"></small></div>
            <div data-compete><label for="jn-weight">Weight in kg <span lang="vi">Cân nặng</span></label><input id="jn-weight" name="weight" type="text" inputmode="decimal" autocomplete="off" maxlength="8" enterkeyhint="next" aria-describedby="jn-weight-e"><small class="err" id="jn-weight-e"></small></div>
            <div data-compete><label for="jn-phone"><span data-adult>Phone or Zalo <span lang="vi">Số điện thoại</span></span><span data-minor hidden>Parent’s phone <span lang="vi">SĐT phụ huynh</span></span></label><input id="jn-phone" name="phone" type="text" inputmode="tel" autocomplete="tel" maxlength="24" enterkeyhint="done" aria-describedby="jn-phone-e jn-note" required><small class="err" id="jn-phone-e"></small></div>
            <div class="wide over"><label><input type="checkbox" name="minor" value="yes"><span>For someone under 18 <span lang="vi">Dưới 18 tuổi</span></span></label></div>
            <div class="trap" aria-hidden="true"><label for="jn-website">Leave this empty</label><input id="jn-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
            <div class="wide"><button class="btn primary" type="submit">I’m in <span lang="vi">Đăng ký</span></button><p class="oops" role="alert" hidden></p>
              <small id="jn-note"><span data-adult>Your name, gym and weight go on the wall. Your phone number doesn’t. Only the organisers see it, and it’s deleted 30 days after the event. <span lang="vi">Tên, phòng tập và cân nặng sẽ hiện công khai. Số điện thoại thì không.</span></span><span data-minor hidden>The wall only says “Young grappler” and the gym. No names and no phone numbers. Only the organisers see those, and the phone number is deleted 30 days after the event. <span lang="vi">Tên và số điện thoại sẽ không hiện công khai.</span></span></small></div>
          </form>
          <div class="joined" tabindex="-1" hidden><h3></h3><p>See you in the hills on Saturday, February 20. I’ll put the start time on this page.</p><div class="btns"><button class="btn primary" type="button" data-share>Tell your gym</button><button class="btn" type="button" data-more>Sign up someone else</button></div></div>
          <p class="nojs">The form needs JavaScript. You can also <a class="lnk" href="{e_(FIGHT)}" target="_blank" rel="noopener">sign up on WhatsApp</a>.</p>
        </div>
        <div class="whos">
          <h3 id="h-whos">Who’s in</h3>
          <p class="tally" role="status">Loading the list</p>
          <ul class="tapes" aria-labelledby="h-whos"></ul>
          <button class="btn" type="button" data-all hidden></button>
        </div>
      </div>
    </section>

    <section aria-labelledby="h-gym">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-gym">In November I came to teach. In February I’m back with matches.</h2>
          <p>Jiu-Jitsu Ocean Club has a huge open mat, a row of heavy bags and whole families who train together. I taught two days of wrestling there.</p>
          <p>There’s a kitchen, a garden for the barbecue and three bunk rooms where fighters can stay. It gets cool up there at night, so bring a hoodie.</p>
        </div>
        <dl class="facts">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in FACTS)}
        </dl>
      </div>
    </section>

    <section class="air" aria-label="The team at Ocean Club">
      <figure class="team">{pic("dl-group", "100vw")}<figcaption>Ocean Club’s very serious team photo, November 28, 2026</figcaption></figure>
    </section>

    <section class="fresh" id="videos" aria-labelledby="h-vids">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-vids">See the place first</h2>
          <p>Tap one and it plays right here.</p>
        </div>
      </div>
      <ul class="reels four" tabindex="0" aria-label="Videos about Da Lat Superfights and Ocean Club">
{nl.join(card(c) for c in CLIPS)}
      </ul>
    </section>

    <section id="map" class="t-mist" aria-labelledby="h-map">
      <div class="wrap split media-left">
        <div class="map">
          <iframe title="Map: Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng, the home of Da Lat Superfights"
            src="https://maps.google.com/maps?cid={CID}&amp;z=14&amp;hl=en&amp;output=embed"
            loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
        </div>
        <div>
          <h2 id="h-map">It’s not in the city. That’s the good part.</h2>
          <p class="lede">Ocean Club is in Tân Hà, in the hills of Lâm Đồng. From the middle of Đà Lạt it’s about 53 km, a little over an hour by car.</p>
          <div class="btns"><a class="btn primary" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps</a><a class="btn" href="{e_(HELP)}" target="_blank" rel="noopener">Sponsor or help out</a></div>
        </div>
      </div>
    </section>

    <section aria-labelledby="h-before">
      <div class="wrap">
        <div class="head-row"><h2 id="h-before">Where it comes from</h2><p>FightBook wrote <a class="lnk" href="https://www.fightbookmma.com/zac-crush-saigon-superfights-vietnam/" target="_blank" rel="noopener">the whole story</a>. Or see <a class="lnk" href="/schedule/">where I’ll be next</a>.</p></div>
        <div class="eps-grid">
          <a class="epc" href="/saigon-superfights/">
            <span class="pic">{pic("mcring", "(max-width: 960px) 100vw, 33vw", alt="")}</span>
            <span class="top"><span>2024 to 2025</span><span>Saigon</span></span>
            <h3>Saigon Superfights</h3>
            <p>Five events, with every card and video.</p>
          </a>
          <a class="epc" href="/vietnam-grappling-invitational/">
            <span class="pic">{pic("hoian", "(max-width: 960px) 100vw, 33vw", alt="")}</span>
            <span class="top"><span>June 22, 2025</span><span>Hội An</span></span>
            <h3>Vietnam Grappling Invitational</h3>
            <p>Six matches in a bamboo ring.</p>
          </a>
          <a class="epc" href="/cambodia/">
            <span class="pic">{pic("pp-laugh", "(max-width: 960px) 100vw, 33vw", alt="")}</span>
            <span class="top"><span>Cambodia</span><span>Phnom Penh</span></span>
            <h3>Phnom Penh Superfights</h3>
            <p>The same idea, across the border.</p>
          </a>
        </div>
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
{BOX}'''

gym = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#ocean-club", "name": "Jiu-Jitsu Ocean Club", "description": "Jiu-jitsu, boxing, wrestling and MMA gym in Tân Hà Lâm Hà, Lâm Đồng, Vietnam.",
       "address": {"@type": "PostalAddress", "addressLocality": "Tân Hà Lâm Hà", "addressRegion": "Lâm Đồng", "addressCountry": "VN"}, "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG}, "hasMap": MAP}
event = {"@type": "SportsEvent", "@id": U + "#event", "name": "Da Lat Superfights", "alternateName": "Đà Lạt Superfights", "url": U, "sport": "Grappling", "startDate": DATE, "endDate": DATE, "location": gym, "organizer": Z, "inLanguage": "en",
         "description": "Grappling superfights in the hills outside Đà Lạt, Vietnam, created by Zac Crush.", "image": [OG, f"{SITE}/assets/img/z/dl-coach-1600.webp"],
         "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode"}
def video(c):
    n = {"@type": "VideoObject", "@id": f"{U}#{c['key']}-video", "name": c["name"], "description": c["desc"], "url": U + "#videos", "uploadDate": (UP if "src" in c else c["date"]) + "T00:00:00+07:00", "duration": iso(c["secs"]), "actor": Z, "inLanguage": "en"}
    if "id" in c: return {**n, "thumbnailUrl": f"https://i.ytimg.com/vi/{c['id']}/oar2.jpg", "embedUrl": f"https://www.youtube.com/embed/{c['id']}"}
    return {**n, "thumbnailUrl": f"{SITE}/assets/video/ocean-club-tour.jpg", "contentUrl": SITE + c["src"]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Da Lat Superfights, February 20, 2027", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": event["@id"]}, "mainEntity": {"@id": event["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "video": [{"@id": f"{U}#{c['key']}-video"} for c in CLIPS if "desc" in c], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
JOIN = '''
    // Sign-up and the wall of names. What the server sends is only ever written as text.
    (function () {
      var s = document.getElementById('join'), f = s.querySelector('form'), done = s.querySelector('.joined'), wall = s.querySelector('.tapes'), tally = s.querySelector('.tally'), all = s.querySelector('[data-all]'), oops = s.querySelector('.oops'), btn = f.querySelector('[type=submit]');
      var FIRST = 24, people = [], open = false, closed = Date.now() > Date.parse(s.dataset.closes), going = false;
      function el(t, x, c) { var n = document.createElement(t); if (x) n.textContent = x; if (c) n.className = c; return n; }
      function count(n, one, many) { return n + ' ' + (n === 1 ? one : many); }
      function draw(mine) {
        var fight = people.filter(function (p) { return p.kind === 'compete'; }), gyms = {}, list = people.slice().reverse();
        people.forEach(function (p) { if (p.gym) gyms[p.gym.toLocaleLowerCase()] = 1; });
        var g = Object.keys(gyms).length, w = people.length - fight.length;
        tally.textContent = !people.length ? (closed ? 'Sign-up is closed.' : 'Nobody yet. Be the first name up here.') : [fight.length ? count(fight.length, 'person competing', 'people competing') : '', w ? w + ' coming to watch' : '', g ? count(g, 'gym', 'gyms') : ''].filter(Boolean).join(', ');
        wall.replaceChildren.apply(wall, (open ? list : list.slice(0, FIRST)).map(function (p, i) {
          var li = el('li', '', mine && i === 0 ? 'new' : ''), name = p.young ? (p.kind === 'compete' ? 'Young grappler' : 'Young fan') : p.name;
          li.append(el('b', name, 'nametape'), el('span', [p.gym, p.weight ? p.weight + ' kg' : '', p.kind === 'compete' ? '' : 'watching'].filter(Boolean).join(', ') || 'competing'));
          return li;
        }));
        all.hidden = open || list.length <= FIRST; all.textContent = 'Show all ' + list.length;
      }
      function load() {
        fetch('/api/dalat', { cache: 'no-store' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { if (!going) { people = d.people; draw(); } })
          .catch(function () { if (!people.length) tally.textContent = 'The list isn’t loading right now. You can still sign up.'; });
      }
      function mode() {
        var c = f.elements.kind.value === 'compete', m = f.elements.minor.checked;
        f.querySelectorAll('[data-compete]').forEach(function (n) { n.hidden = !c; });
        f.querySelectorAll('[data-adult]').forEach(function (n) { n.hidden = m; }); f.querySelectorAll('[data-minor]').forEach(function (n) { n.hidden = !m; });
      }
      function wrong(field, words) {
        var i = f.elements[field]; if (!i) { oops.textContent = words; oops.hidden = false; return; }
        i.setAttribute('aria-invalid', 'true'); document.getElementById(i.id + '-e').textContent = words;
      }
      function clear(i) { i.removeAttribute('aria-invalid'); var e = document.getElementById(i.id + '-e'); if (e) e.textContent = ''; }
      s.querySelector('.nojs').hidden = true; f.hidden = closed; f.addEventListener('change', mode); mode();
      f.addEventListener('input', function (e) { clear(e.target); oops.hidden = true; });
      f.addEventListener('submit', function (e) {
        e.preventDefault(); if (going) return;
        var v = f.elements, c = v.kind.value === 'compete', m = v.minor.checked, d = { kind: v.kind.value, name: v.name.value.trim(), gym: v.gym.value.trim(), minor: m, website: v.website.value };
        ['name', 'gym', 'weight', 'phone'].forEach(function (k) { clear(v[k]); }); oops.hidden = true;
        if (c) { d.weight = v.weight.value.trim(); d.phone = v.phone.value.trim(); }
        if (d.name.length < 2) wrong('name', 'Please type a name.');
        if (c && d.phone.replace(/\\D/g, '').length < 8) wrong('phone', 'Please type a phone number.');
        var bad = f.querySelector('[aria-invalid]'); if (bad) { bad.focus(); return; }
        going = true; btn.setAttribute('aria-disabled', 'true'); btn.firstChild.data = 'One second ';
        fetch('/api/dalat/join', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) })
          .then(function (r) { return r.json().catch(function () { return {}; }).then(function (a) { if (!r.ok) throw a; return a; }); })
          .then(function (a) {
            people = a.people; draw(true); done.querySelector('h3').textContent = m ? 'They’re in.' : 'You’re in, ' + d.name + '.';
            f.hidden = true; done.hidden = false; done.focus({ preventScroll: true }); done.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
          })
          .catch(function (a) { wrong(a && a.field, a && a.error || 'That didn’t go through. Check your connection and tap again.'); var b = f.querySelector('[aria-invalid]'); if (b) b.focus(); })
          .then(function () { going = false; btn.removeAttribute('aria-disabled'); btn.firstChild.data = 'I’m in '; });
      });
      s.querySelector('[data-more]').addEventListener('click', function () { var gym = f.elements.gym.value; f.reset(); f.elements.gym.value = gym; mode(); done.hidden = true; f.hidden = false; f.elements.name.focus(); });
      s.querySelector('[data-share]').addEventListener('click', function (e) {
        var b = e.currentTarget, link = location.origin + '/da-lat-superfights/#join', words = 'I’m in for Da Lat Superfights on February 20. Kids, adults and all gyms are invited. Are you in?';
        if (navigator.share) navigator.share({ title: 'Da Lat Superfights', text: words, url: link }).catch(function () {});
        else if (navigator.clipboard) navigator.clipboard.writeText(words + ' ' + link).then(function () { b.textContent = 'Copied. Paste it anywhere'; });
        else open_(link);
      });
      function open_(u) { prompt('Copy this link', u); }
      all.addEventListener('click', function () { open = true; draw(); wall.tabIndex = -1; wall.focus({ preventScroll: true }); });
      load();
    })();'''
nodes = [person, website, page, event, *(video(c) for c in CLIPS if "desc" in c), faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Schedule", SITE + "/schedule/"), ("Da Lat Superfights", U)])]
render("da-lat-superfights/index.html", U, TITLE, DESC, "website", OG, "Da Lat Superfights, February 20, 2027, with Zac Crush and the coach of Jiu-Jitsu Ocean Club", nodes, main, JS + JOIN, "a-viet")
print("built the Da Lat Superfights page")
