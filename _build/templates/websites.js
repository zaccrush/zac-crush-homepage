    // Websites: say who it's for, and the page and the form fit. The form saves a request for Zac, then offers the same words on WhatsApp, Telegram or LinkedIn.
    (function () {
      var f = document.querySelector('.story-form'); if (!f) return;
      var T = __T__, X = __X__, CARE = __CARE__, K = __K__, WAY = __WAY__, R = __R__, HI = 'I’d like a website that tells my story.';
      var kind = '', picked = [], sum = f.querySelector('.sum'), told = f.querySelector('.told'), b = f.querySelector('button[type=submit]'), sent = document.querySelector('.sent'), way = f.querySelector('.ws-way');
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
      function draw() {
        sum.textContent = build(); way.textContent = WAY[tier()] || 'I’ll help you pick.';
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
        f.querySelector('[name=kind][value="' + k + '"]').checked = true; $('ws-kind').removeAttribute('aria-invalid'); told.textContent = '';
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
      f.addEventListener('input', function (ev) { ev.target.removeAttribute('aria-invalid'); });
      f.addEventListener('submit', function (ev) {
        ev.preventDefault(); var e = f.elements, bad = null;
        if (!kind) { $('ws-kind').setAttribute('aria-invalid', ''); told.textContent = 'Tap who it’s for, at the top of the form.'; f.querySelector('[name=kind]').focus(); return; }
        [e.name, e.reach].forEach(function (x) { var no = x.value.trim().length < (x === e.name ? 2 : 5); x.toggleAttribute('aria-invalid', no); if (no && !bad) bad = x; });
        if (bad) { told.textContent = bad === e.name ? 'Tell me your name.' : 'Give me a WhatsApp number, an email or a Telegram name, so I can answer.'; bad.focus(); return; }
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
          .catch(function (x) { b.disabled = false; told.textContent = x.message && x.message !== 'Failed to fetch' ? x.message : 'That didn’t send. Your words are still here, so try again, or message me.'; if (x.field && e[x.field]) { e[x.field].setAttribute('aria-invalid', ''); e[x.field].focus(); } });
      });
      draw();
      var from = new URLSearchParams(location.search).get('for');   // links Zac sends: /websites/?for=gym
      if (Object.prototype.hasOwnProperty.call(K, from || '')) { setKind(from); if (K[from].h1) { $('h-ws').textContent = K[from].h1; $('paint').dataset.words = from; } }
    })();
