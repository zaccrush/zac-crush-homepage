    // Websites: say who it's for, and the page and the form fit. The form saves a request for Zac, then offers the same words on WhatsApp, Telegram or LinkedIn.
    (function () {
      var f = document.querySelector('.story-form'); if (!f) return;
      var T = __T__, X = __X__, CARE = __CARE__, K = __K__, M = __M__, R = __R__, HI = 'I’d like a website that tells my story.';
      var kind = '', picked = [], sum = f.querySelector('.sum'), told = f.querySelector('.told'), b = f.querySelector('button[type=submit]'), sent = document.querySelector('.sent'), mk = document.querySelector('.mk'), site = mk.querySelector('.mk-site'), calm = matchMedia('(prefers-reduced-motion: reduce)');
      function $(id) { return document.getElementById(id); }
      function all(q, go) { document.querySelectorAll(q).forEach(go); }
      function usd(n) { return '$' + n.toLocaleString('en-US'); }
      function tier() { return f.elements.tier.value; }
      function goals() { return [].slice.call(f.querySelectorAll('[data-only="' + kind + '"] [name=goal]:checked')).map(function (x) { return x.value; }); }
      function hi() { return 'Hi Zac, ' + (kind ? K[kind].hi : HI); }
      function fix() {   // the rescue: jobs added up, the bundle when that is cheaper, and the first look already inside the price
        var g = goals(), jobs = g.filter(function (k) { return R.jobs[k]; }), odd = g.indexOf('other') >= 0, up = picked.indexOf('rush') >= 0 ? 1 + R.rush / 100 : 1, hour = usd(R.hour * up) + ' an hour, ' + R.min + ' hours or more', n = 0;
        jobs.forEach(function (k) { n += R.jobs[k]; }); n = Math.min(jobs.indexOf('all') >= 0 ? R.jobs.all : n, R.jobs.all) * up;
        if (!g.length) return 'It starts with a first look, ' + usd(R.look) + '.';
        return (n ? usd(n) + (odd ? ', and the rest at ' + hour : '') : hour) + '. The first look is ' + usd(R.look) + ', and it comes off that.';
      }
      function build() {
        if (kind === 'rescue') return fix();
        var t = T[tier()], parts = t ? [t[0] + ' ' + usd(t[1])] : [], n = t ? t[1] : 0;
        picked.filter(function (k) { return X[k]; }).forEach(function (k) { parts.push(X[k][0] + ' ' + usd(X[k][1])); n += X[k][1]; });
        if (!t) return parts.length ? 'Not sure which one yet, with ' + parts.join(' and ').toLowerCase() + '.' : 'Not sure yet? Send it anyway and I’ll help you pick.';
        return parts.join(' + ') + (parts.length > 1 ? ' = ' + usd(n) : '') + (tier() === 'film' ? ', plus travel.' : '.') + ' Care is ' + usd(CARE) + ' a month, if you want it.';
      }
      // the browser window beside the form: their name, their words and what they tapped, in a look for each kind
      function put(k, v) { mk.querySelector('[data-m=' + k + ']').textContent = v; }
      function mock() {
        var e = f.elements, fixing = kind === 'rescue', d = M[fixing ? '' : kind], g = goals(), t = e.story.value.trim().replace(/\s+/g, ' '), nav = mk.querySelector('[data-m=nav]'), play = mk.querySelector('.mk-play');
        if (t.length > 74) t = t.slice(0, 74).replace(/\s+\S*$/, '') + '…';
        if (mk.dataset.look !== kind) {   // a new look slides in over the old one
          var old = site.cloneNode(true); mk.dataset.was = mk.dataset.look; mk.querySelectorAll('.mk-old').forEach(function (x) { x.remove(); });
          if (!calm.matches && site.animate && site.getBoundingClientRect().bottom > 0) { var box = document.createElement('div'); box.className = 'mk mk-old'; box.dataset.look = mk.dataset.look; box.appendChild(old); mk.querySelector('.mk-win').appendChild(box); box.animate({ clipPath: ['inset(0 0 0 0)', 'inset(0 0 100% 0)'] }, { duration: 620, easing: 'cubic-bezier(.7,0,.2,1)', fill: 'forwards' }).onfinish = function () { box.remove(); }; }
          mk.dataset.look = kind;
        }
        put('name', e.name.value.trim() || 'Your name'); put('head', fixing ? 'Who has the keys?' : t || d.head); mk.dataset.size = fixing || (t || d.head).length < 30 ? 'l' : t.length < 52 ? 'm' : 's';
        nav.textContent = ''; Object.keys(d.go).forEach(function (k) { var on = g.indexOf(k) >= 0; if (g.length && !on) return; var x = document.createElement('i'); x.textContent = d.go[k][0]; nav.appendChild(x); });
        put('go', d.go[g[0]] ? d.go[g[0]][1] : d.go[Object.keys(d.go)[0]][1]);
        play.hidden = fixing || !kind || (tier() !== 'story' && tier() !== 'film'); put('play', tier() === 'film' ? 'Watch the film' : 'Watch the interview');
        mk.querySelectorAll('[data-key]').forEach(function (x) { x.classList.toggle('on', g.indexOf(x.dataset.key) >= 0 || g.indexOf('all') >= 0); });
      }
      function draw() {
        mock(); sum.textContent = build();
        all('[data-add]', function (x) { var on = picked.indexOf(x.dataset.add) >= 0; x.setAttribute('aria-pressed', on); x.firstElementChild.textContent = on ? 'Added' : 'Add'; });
        f.querySelectorAll('[name=extra]').forEach(function (x) { x.checked = picked.indexOf(x.value) >= 0; });
      }
      function add(k, on) { var i = picked.indexOf(k); if (on && i < 0) picked.push(k); if (!on && i >= 0) picked.splice(i, 1); draw(); }
      function setKind(k) {
        if (!K[k]) return; kind = k; var d = K[k];
        all('[data-kind]', function (x) { x.setAttribute('aria-pressed', x.dataset.kind === k); });
        if (k !== 'rescue') all('[data-for]', function (x) { x.hidden = x.dataset.for !== k; });
        $('ws-tier').hidden = $('ws-tier').disabled = k === 'rescue';
        f.querySelectorAll('[data-only]').forEach(function (x) { x.hidden = x.disabled = x.dataset.only !== k; });
        f.querySelector('[name=kind][value="' + k + '"]').checked = true; fine($('ws-kind')); told.textContent = '';
        $('h-start').textContent = d.start; f.querySelector('[for=ws-story]').textContent = d.q; $('ws-story-h').textContent = d.hint; f.querySelector('[for=ws-link]').textContent = d.link;
        document.querySelector('[data-wa]').href = '__WA__?text=' + encodeURIComponent(hi()); draw();
      }
      function words() {
        var e = f.elements, g = goals(), out = [hi(), 'My name: ' + e.name.value.trim()];
        if (g.length) out.push((kind === 'rescue' ? 'What I’ve lost: ' : 'What it should do: ') + g.map(function (x) { var w = K[kind].goals[x]; return kind === 'rescue' ? w : w.toLowerCase(); }).join(', '));
        if (e.story.value.trim()) out.push(K[kind].q.replace(/\?$/, '') + ': ' + e.story.value.trim());
        if (e.link.value.trim()) out.push('Link: ' + e.link.value.trim());
        if (kind === 'rescue') { if (picked.indexOf('rush') >= 0) out.push('Put me first, please.'); return out.join('\n'); }
        out.push('I’d like: ' + (T[tier()] ? T[tier()][0] : 'not sure yet') + picked.filter(function (k) { return X[k]; }).map(function (k) { return ', ' + X[k][0].toLowerCase(); }).join(''));
        return out.join('\n');
      }
      all('[data-kind]', function (x) { x.addEventListener('click', function () { setKind(x.dataset.kind); }); });
      all('[data-pick]', function (x) { x.addEventListener('click', function () { setKind(x.dataset.pick); }); });
      all('[data-add]', function (x) { x.addEventListener('click', function () { add(x.dataset.add, x.getAttribute('aria-pressed') !== 'true'); }); });
      all('[data-tier]', function (a) { a.addEventListener('click', function () { var r = f.querySelector('[name=tier][value="' + a.dataset.tier + '"]'); if (r) { r.checked = true; draw(); } }); });
      f.addEventListener('change', function (ev) { var x = ev.target; if (x.name === 'kind') setKind(x.value); else if (x.name === 'extra') add(x.value, x.checked); else draw(); });
      f.addEventListener('input', function (ev) { fine(ev.target); if (/^(name|story)$/.test(ev.target.name)) mock(); });
      // what's missing is said beside the box itself, and read out when the box gets the focus
      function fine(x) { var p = $(x.id + '-e'); x.removeAttribute('aria-invalid'); if (p) { p.remove(); x.removeAttribute('aria-describedby'); if ($(x.id + '-h')) x.setAttribute('aria-describedby', x.id + '-h'); } }
      function miss(x, words) { fine(x); var p = document.createElement('p'); p.className = 'err'; p.id = x.id + '-e'; p.textContent = words; if (x.tagName === 'FIELDSET') x.querySelector('legend').after(p); else x.after(p); x.setAttribute('aria-invalid', 'true'); x.setAttribute('aria-describedby', p.id); }
      f.addEventListener('submit', function (ev) {
        ev.preventDefault(); var e = f.elements, bad = null; told.textContent = '';
        if (!kind) { miss($('ws-kind'), 'Tap one, so I know who I’m building for.'); f.querySelector('[name=kind]').focus(); return; }
        [e.name, e.reach].forEach(function (x) { if (x.value.trim().length >= (x === e.name ? 2 : 5)) return; miss(x, x === e.name ? 'Tell me your name.' : 'A WhatsApp number, an email or a Telegram name, so I can answer.'); bad = bad || x; });
        if (bad) { bad.focus(); return; }
        b.disabled = true; told.textContent = 'Sending';
        fetch('/api/story/new', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind: kind, goals: goals(), tier: kind === 'rescue' ? 'rescue' : tier(), extras: picked.filter(function (k) { return kind === 'rescue' ? k === 'rush' : X[k]; }), name: e.name.value, reach: e.reach.value, story: e.story.value, link: e.link.value, website: e.website.value }) })
          .then(function (r) { return r.json().then(function (d) { if (!r.ok) { var x = new Error(d.error); x.field = d.field; throw x; } return d; }); })
          .then(function (d) {
            var w = words(), q = encodeURIComponent(w);
            sent.querySelector('h3').textContent = (d.test ? 'Test copy: this works. ' : '') + 'Got it, ' + e.name.value.trim().split(' ')[0] + '.';
            sent.querySelector('blockquote').textContent = w;
            sent.querySelector('[data-go=wa]').href = '__WA__?text=' + q; sent.querySelector('[data-go=tg]').href = '__TG__?text=' + q;
            sent.querySelector('[data-go=li]').onclick = function () {
              var t = sent.querySelector('.told');
              function open() { window.open('__LI__', '_blank', 'noopener'); }
              if (!navigator.clipboard) { t.textContent = 'Your browser won’t let me copy. Select the words above and copy them.'; return; }
              navigator.clipboard.writeText(w).then(function () { t.textContent = 'Copied. Paste it into a message to me on LinkedIn.'; open(); }, function () { t.textContent = 'Your browser won’t let me copy. Select the words above and copy them.'; });
            };
            f.hidden = true; sent.hidden = false; sent.focus({ preventScroll: true }); sent.scrollIntoView({ block: 'start' });
          })
          .catch(function (x) { b.disabled = false; told.textContent = x.message && x.message !== 'Failed to fetch' ? x.message : 'That didn’t send. Your words are still here, so try again, or message me.'; if (x.field && e[x.field]) { e[x.field].setAttribute('aria-invalid', 'true'); e[x.field].focus(); } });
      });
      draw();
      var from = new URLSearchParams(location.search).get('for');   // links Zac sends: /websites/?for=gym
      if (Object.prototype.hasOwnProperty.call(K, from || '')) { setKind(from); if (K[from].h1) { $('h-ws').textContent = K[from].h1; $('paint').dataset.words = from; } }
    })();
