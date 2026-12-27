"""Two homepage blocks Zac asked for on Dec 27, 2026, after looking at Jason Cavness's site: the count so far (`reach`) and In their words (`voices`).

The numbers are ones the site already states elsewhere: change them there first, then here.
In their words shows only real, published words about Zac (one short quote per source, with a link), and a box where a guest, student or sponsor can leave a sentence.
What people write waits for his yes on /comments-desk, like every comment (day key KEY, which no video may use). Never write a testimonial for anybody.
"""
from shell import e_

KEY = "2024-05-04-9"
KPIS = [("250+", "matches of my own, in wrestling, jiu-jitsu and grappling"), ("67", "episodes hosted: 54 of the Vietnam Grappling Podcast and 13 of GMA Beyond The Fight"),
        ("1M+", "views on The Jungle Grind since late October 2026"), ("100+", "videos on my YouTube channel")]
SAID = [("a pivotal figure in uniting Vietnam’s grappling community", "The Jason Cavness Experience, show notes", "/jason-cavness/", False),
        ("He Lost Nearly All of His First 50 Matches. Then He Built a Stage for Everyone Else.", "FightBook MMA, headline", "https://www.fightbookmma.com/zac-crush-saigon-superfights-vietnam/", True)]
def reach(): return f'''    <section id="reach" aria-labelledby="h-reach">
      <div class="wrap">
        <h2 id="h-reach">The count so far.</h2>
        <ul class="sp-kpis" style="margin-top:clamp(26px,3vw,46px)">
{chr(10).join(f"          <li><b>{e_(a)}</b><span>{e_(b)}</span></li>" for a, b in KPIS)}
        </ul>
      </div>
    </section>'''
def voices():
    q = "\n".join(f'          <figure><blockquote><p>“{e_(t)}”</p></blockquote><figcaption><a class="lnk" href="{u}"{" target=_blank rel=noopener" if out else ""}>{e_(w)}</a></figcaption></figure>' for t, w, u, out in SAID)
    return f'''    <section class="t-deep voices" id="voices" aria-labelledby="h-voices" data-key="{KEY}" data-nosnippet>
      <div class="wrap vo-two">
        <div>
          <h2 id="h-voices">In their words.</h2>
{q}
          <div class="vo-heard" hidden><ol></ol></div>
        </div>
        <div class="vo-talk">
          <h3>Sat across from me? Say so.</h3>
          <p>If I’ve interviewed you, coached you, matched you or worked with you, leave one sentence about it.</p>
          <form class="vo-form" novalidate>
            <div><label for="vo-text">Your sentence</label><textarea id="vo-text" name="text" rows="3" maxlength="500"></textarea></div>
            <div><label for="vo-name">Your name, and where I know you from</label><input id="vo-name" name="name" type="text" maxlength="30" autocomplete="name" placeholder="Liam, Ep. 6"></div>
            <div class="sr-only" aria-hidden="true"><label>Website<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
            <p class="oops" role="alert" hidden></p>
            <button class="btn primary" type="submit"><span>Send it</span></button>
            <p class="fine">No account and no email. I read each one first, and then it goes up here.</p>
          </form>
          <div class="vo-sent" tabindex="-1" hidden><p class="vo-big">Got it. Thank you.</p><blockquote></blockquote></div>
        </div>
      </div>
    </section>'''
JS = '''    // In their words: a sentence from somebody Zac has worked with. It waits for his yes, like every comment on the site.
    (function () {
      var root = document.getElementById('voices'); if (!root) return;
      var key = root.dataset.key, f = root.querySelector('.vo-form'), text = f.elements.text, name = f.elements.name, oops = f.querySelector('.oops'), send = f.querySelector('[type="submit"]'), sent = root.querySelector('.vo-sent'), heard = root.querySelector('.vo-heard');
      function bad(m, field) { oops.textContent = m; oops.hidden = !m; [text, name].forEach(function (i) { i.toggleAttribute('aria-invalid', !!m && i.name === field); }); if (m && f.elements[field]) f.elements[field].focus(); }
      text.addEventListener('input', function () { bad(''); }); name.addEventListener('input', function () { bad(''); });
      f.addEventListener('submit', function (e) {
        e.preventDefault(); if (send.disabled) return; var t = text.value.trim();
        if (t.length < 2) return bad('Write your sentence first.', 'text'); if (name.value.trim().length < 2) return bad('Add your name, so people know who said it.', 'name');
        send.disabled = true; send.firstChild.textContent = 'Sending'; bad('');
        fetch('/api/say/new', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind: 'comment', text: t, name: name.value, day: key, website: f.elements.website.value }) })
          .then(function (r) { return r.json().then(function (d) { if (!r.ok) throw d; }); })
          .then(function () { sent.querySelector('blockquote').textContent = t; f.hidden = true; sent.hidden = false; sent.focus({ preventScroll: true }); })
          .catch(function (d) { bad(d && d.error || 'That didn’t send. Check your connection and try again. Your words are still here.', d && d.field || 'text'); })
          .then(function () { send.disabled = false; send.firstChild.textContent = 'Send it'; });
      });
      function load() {
        fetch('/api/say').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
          var mine = d.says.filter(function (s) { return s.day === key; }).slice(0, 24); if (!mine.length) return;
          heard.querySelector('ol').replaceChildren.apply(heard.querySelector('ol'), mine.map(function (s) {
            var li = document.createElement('li'), p = document.createElement('p'), b = document.createElement('b'); p.textContent = '“' + s.text + '”'; b.textContent = s.name || 'Someone'; li.append(p, b); return li;
          })); heard.hidden = false;
        }).catch(function () {});
      }
      if (window.IntersectionObserver) { var o = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { o.disconnect(); load(); } }, { rootMargin: '600px' }); o.observe(root); } else load();
    })();'''
