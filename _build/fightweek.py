"""Fight week: the Road to Vortex window on the homepage, in the place of Where is Zac today, and Bam Bam's corner (a small game and messages for him).

Zac, December 27, 2026: "put the road to vortex window page in place of this and add a countdown timer", then "add a little thing about bam bam where people can comment. make a fun game or something".
- To put Where is Zac today back on the homepage: FIGHT_WEEK = False in home.py. Its own page never left.
- The window looks after itself: it counts down to the first fight, says the fights are on, then says they're over. It never gives a result.
- corner() is on the homepage and on /road-to-vortex/. The game is his own story: he was a coconut farmer, and he once told Zac "No" about a mushroom.
- Messages use the same boxes as Where is Zac today (say.py): they wait for Zac's yes on his private page. They're filed under KEY, a day that no video uses.
"""
import hashlib
from shell import HERE, ROOT, e_, pic
KEY = "2026-12-28-9"
V = "/assets/video/"
def ver(n): return f"{V}{n}?v={hashlib.sha1((ROOT / 'assets/video' / n).read_bytes()).hexdigest()[:8]}"
def btn(u, t, k=""): return f'<a class="btn{" " + k if k else ""}" href="{u}"><span>{e_(t)}</span></a>'

def window():
    return f'''    <section class="vx vx-home vx-hero" id="road-to-vortex" aria-labelledby="h-rtv">
      <div class="wrap">
        <div>
          <h2 id="h-rtv"><span>Road to </span><span>Vortex</span></h2>
          <p class="lede">Bam Bam used to pick coconuts. Now he walks into a cage in Phnom Penh for his first fight as a professional.</p>
          <ul class="vx-when"><li><b>Monday, December 28, 2026</b></li><li>Gates 6:30 pm, fights 7:30 pm. Free entry</li><li>MPL Arena, 60 Metre Road, Phnom Penh</li></ul>
          <p class="vx-say" id="vx-say" hidden></p>
          <ul class="vx-count" id="vx-count" hidden role="timer" aria-label="Time until the first fight"></ul>
          <div class="btns">{btn("/road-to-vortex/#predict", "Who wins? Predict", "primary")}{btn("/road-to-vortex/", "Everything about the fights")}{btn("/play/", "Play his story")}{btn("/km/road-to-vortex/", "អានជាភាសាខ្មែរ", "lang")}</div>
          <p class="vx-else">Looking for me? <a class="lnk" href="/where-is-zac/">Where is Zac today?</a></p>
        </div>
        <a class="vx-edge" href="/road-to-vortex/" aria-label="Road to Vortex: the fights, the weigh-in and Bam Bam"><span class="vx-reel"><video id="vx-loop" muted loop playsinline preload="none" width="720" height="1280" poster="{ver("vortex-hero.jpg")}" data-src="{ver("vortex-hero.mp4")}" aria-hidden="true" tabindex="-1"></video></span></a>
      </div>
    </section>'''

CHEERS = ["Go Bam Bam!", "Hands up, chin down.", "All of Ratanakiri is behind you.", "Bring me a coconut."]
def corner():
    quick = "".join(f'<button type="button" data-cheer="{e_(c)}">{e_(c)}</button>' for c in CHEERS)
    return f'''    <section class="vx bam-corner" id="bam-corner" aria-labelledby="h-bc" data-key="{KEY}">
      <div class="wrap">
        <div class="head-row"><h2 id="h-bc">Catch like Bam Bam</h2><p>He climbs the palm with no rope and comes down with a coconut in his teeth. You get 30 seconds, and you can use your hands.</p></div>
        <div class="bam-two">
          <div class="bam-game">
            <canvas id="bam-canvas" width="720" height="820" tabindex="0" role="img" aria-label="Coconut game. Move Bam Bam left and right to catch coconuts and stay away from the mushrooms."></canvas>
            <div class="bam-over" id="bam-over">
              <p class="bam-big" id="bam-big">30 seconds. Go.</p>
              <ul id="bam-rules"><li><b>+1</b> Coconut</li><li><b>+5</b> Golden coconut</li><li><b>−3</b> Mushroom</li></ul>
              <p id="bam-line">Drag him with your finger or your mouse, or use the arrow keys.</p>
              <button class="btn primary" type="button" id="bam-go"><span>Play</span></button>
            </div>
            <p class="sr-only" id="bam-status" role="status"></p>
          </div>
          <div class="bam-talk">
            <h3>Say something to Bam Bam</h3>
            <p>Leave him a few words for his first pro fight.</p>
            <form class="bam-form" novalidate>
              <div class="bam-quick" role="group" aria-label="Start with one of these">{quick}</div>
              <div><label for="bam-text">Your message</label><textarea id="bam-text" name="text" rows="3" maxlength="500"></textarea></div>
              <div><label for="bam-name">Your name <span>(only if you want)</span></label><input id="bam-name" name="name" type="text" maxlength="30" autocomplete="given-name"></div>
              <div class="sr-only" aria-hidden="true"><label>Website<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
              <p class="oops" role="alert" hidden></p>
              <button class="btn primary" type="submit"><span>Send it</span></button>
              <p class="fine">No account and no email. I read each one first, and then it goes up.</p>
            </form>
            <div class="bam-sent" tabindex="-1" hidden><p class="bam-big">Got it. Thank you.</p><blockquote></blockquote><button class="btn" type="button"><span>Say something else</span></button></div>
            <div class="bam-heard" hidden><h3>From his corner</h3><ol></ol></div>
          </div>
        </div>
      </div>
    </section>'''
GAME_JS = (HERE / "templates/bamgame.js").read_text().rstrip()
WINDOW_JS = '''    // Road to Vortex: the film plays while it's on screen, and the clock runs to the first fight, 7:30 pm in Phnom Penh.
    (function () {
      var v = document.getElementById('vx-loop'), box = document.getElementById('vx-count'), say = document.getElementById('vx-say'), at = Date.parse('2026-12-28T19:30:00+07:00'), done = Date.parse('2026-12-29T00:00:00+07:00');
      if (!matchMedia('(prefers-reduced-motion: reduce)').matches && !(navigator.connection && navigator.connection.saveData) && window.IntersectionObserver) new IntersectionObserver(function (e) { if (e[0].isIntersecting) { if (!v.src) v.src = v.dataset.src; var p = v.play(); if (p) p.catch(function () {}); } else v.pause(); }, { threshold: .1 }).observe(v);
      var cells = null;
      function tick() {
        var now = Date.now(), s = Math.ceil((at - now) / 1000);
        if (s <= 0) { box.hidden = true; say.hidden = false; say.textContent = now < done ? 'It’s fight night. They’re in the cage right now.' : 'The fights are over. See how he got there.'; if (now < done) setTimeout(tick, 30000); return; }
        var a = [[Math.floor(s / 86400), 'day'], [Math.floor(s / 3600) % 24, 'hour'], [Math.floor(s / 60) % 60, 'min'], [s % 60, 'sec']]; if (!a[0][0]) a.shift();
        if (!cells || cells.length !== a.length) { box.replaceChildren.apply(box, a.map(function () { var li = document.createElement('li'); li.append(document.createElement('b'), document.createElement('span')); return li; })); cells = [].slice.call(box.children); }
        a.forEach(function (x, i) { cells[i].firstChild.textContent = x[0]; cells[i].lastChild.textContent = x[1] + (x[0] !== 1 && (x[1] === 'day' || x[1] === 'hour') ? 's' : ''); });
        box.hidden = false; setTimeout(tick, 1000 - Date.now() % 1000);
      }
      tick();
    })();'''
