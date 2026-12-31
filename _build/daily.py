"""One a day (Zac, Dec 31, 2026: "one per day over the next 90 days on youtube and zaccrush.com"): the 90 technique and seminar videos from January 1 to March 31, 2027, a section at the top of /techniques/.

data/daily.json holds the calendar: day, YouTube id, name, length, shape. YouTube publishes each video by itself at 8 pm in Vietnam (13:00 UTC); the page works out in the browser what is out and what is next, so nobody has to build or push. Photos: assets/img/daily/KEY.webp.
To swap two days: change the publish date in YouTube Studio and the day here.
"""
import json
from shell import DATA, PLAY, ROOT, e_, tc
DAYS = json.loads((DATA / "daily.json").read_text())
assert len({x["d"] for x in DAYS}) == len(DAYS) == len({x["id"] for x in DAYS}), "daily.json: a day or a video twice"
for x in DAYS: assert (ROOT / f"assets/img/daily/{x['k']}.webp").exists(), x["k"]
ROWS = json.dumps([[x["d"], x["id"], x["k"], x["n"], x["s"], int(x["wide"])] for x in DAYS], ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
HTML = f'''    <section class="tq-shorts dy" id="daily" aria-labelledby="h-daily">
      <div class="wrap"><h2 id="h-daily">One a day</h2><p class="lede" id="dy-line">A new one every day at 8 pm in Vietnam, January 1 to March 31, 2027.</p></div>
      <ul class="reels four" id="dy-list"></ul>
      <noscript><div class="wrap"><p><a href="https://www.youtube.com/@zac_crush">Every one is on YouTube</a>.</p></div></noscript>
      <div class="wrap dy-after"><button class="btn" type="button" id="dy-more" hidden>Show more</button></div>
    </section>'''
SCRIPT = '''
    // One a day: each video opens ten minutes after YouTube publishes it.
    (function () {
      var ALL = ''' + ROWS + ''', PLAY = ''' + json.dumps(PLAY) + ''', list = document.getElementById('dy-list'), more = document.getElementById('dy-more'), line = document.getElementById('dy-line'), show = 8;
      var q = new URLSearchParams(location.search).get('day'), now = /^2027-\\d\\d-\\d\\d$/.test(q || '') ? Date.parse(q + 'T14:00:00Z') : Date.now();
      function at(x) { return Date.parse(x[0] + 'T13:10:00Z'); }
      function day(x, o) { return new Date(x[0] + 'T12:00:00Z').toLocaleDateString('en-US', Object.assign({ timeZone: 'UTC' }, o)); }
      function el(t, c, s) { var x = document.createElement(t); if (c) x.className = c; if (s) x.textContent = s; return x; }
      function card(x, out) {
        var li = el('li'), b = el(out ? 'button' : 'div', out ? '' : 'dy-soon'), p = el('span', 'pic'), i = el('img');
        i.src = '/assets/img/daily/' + x[2] + '.webp'; i.alt = ''; i.width = 640; i.height = 800; i.loading = 'lazy'; i.decoding = 'async'; p.append(i);
        if (out) { b.type = 'button'; b.dataset.id = x[1]; b.dataset.title = x[3]; b.dataset[x[5] ? 'wide' : 'tall'] = ''; p.insertAdjacentHTML('beforeend', PLAY); }
        else p.append(el('span', 'dy-day', day(x, { weekday: 'long', month: 'short', day: 'numeric' })));
        b.append(p, el('b', '', x[3]), el('span', 'when', out ? day(x, { month: 'long', day: 'numeric' }) + ', ' + Math.floor(x[4] / 60) + ':' + ('0' + x[4] % 60).slice(-2) : 'Coming up')); li.append(b); return li;
      }
      function draw() {
        var out = ALL.filter(function (x) { return at(x) <= now; }).reverse(), next = ALL.filter(function (x) { return at(x) > now; });
        var L = out.slice(0, show).map(function (x) { return card(x, true); }); while (L.length < 4 && next.length) { L.push(card(next.shift(), false)); }
        list.replaceChildren.apply(list, L); more.hidden = out.length <= show;
        if (!ALL.some(function (x) { return at(x) > now; })) line.textContent = 'Ninety videos, one a day, January to March 2027.';
      }
      more.addEventListener('click', function () { show += 12; draw(); }); draw();
    })();
'''
