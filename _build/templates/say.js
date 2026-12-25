    // Comments, suggestions and reactions. The list is fetched when the box comes near the screen; without it the page simply has no comments on it.
    (function () {
      var forms = document.querySelectorAll('.sayit'), groups = document.querySelectorAll('.taps3'), wall = document.querySelector('.saywall'), data = null, WHEN = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
      function keep(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
      var me = keep('say-me'); if (!/^[0-9a-z]{16}$/.test(me || '')) { me = Array.from(crypto.getRandomValues(new Uint8Array(16)), function (b) { return (b % 36).toString(36); }).join(''); keep('say-me', me); }
      var mine = {}; try { mine = JSON.parse(keep('say-taps') || '{}') || {}; } catch (e) {}
      function el(t, x, c) { var n = document.createElement(t); if (x != null) n.textContent = x; if (c) n.className = c; return n; }
      function when(d) { var p = d.split('-'); return WHEN[p[1] - 1] + ' ' + +p[2] + (p[0] === String(new Date().getFullYear()) ? '' : ', ' + p[0]); }
      function send(path, b) { return fetch('/api/say/' + path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(b) }).then(function (r) { return r.json().then(function (d) { if (!r.ok) throw d; return d; }); }); }

      // ----- taps: the number moves at once and is put right when the answer comes
      function count(on, kind) { var d = data && (kind === 'up' ? (data.says.find(function (s) { return s.id === on; }) || {}).up : (data.days[on] || {})[kind]); return Math.max(d || 0, mine[on + '/' + kind] ? 1 : 0); }
      function draw(b, on, kind) { var n = count(on, kind), yes = !!mine[on + '/' + kind]; b.setAttribute('aria-pressed', yes); b.querySelector('b').textContent = n ? n.toLocaleString('en') : ''; }
      function setCount(on, kind, n) { if (!data) data = { says: [], days: {} }; if (kind === 'up') { var s = data.says.find(function (x) { return x.id === on; }); if (s) s.up = n; } else (data.days[on] = data.days[on] || {})[kind] = n; }
      function toggle(on, kind) {
        var k = on + '/' + kind, yes = !mine[k], was = count(on, kind); if (yes) mine[k] = 1; else delete mine[k];
        setCount(on, kind, Math.max(0, was + (yes ? 1 : -1))); keep('say-taps', JSON.stringify(mine)); paint();
        send('tap', { on: on, kind: kind, voter: me, yes: yes }).then(function (d) { setCount(on, kind, d.n); paint(); }).catch(function () { if (yes) delete mine[k]; else mine[k] = 1; setCount(on, kind, was); keep('say-taps', JSON.stringify(mine)); paint(); });
      }
      function paint() {
        groups.forEach(function (g) { g.querySelectorAll('[data-tap]').forEach(function (b) { draw(b, g.dataset.on, b.dataset.tap); }); });
        document.querySelectorAll('[data-up]').forEach(function (b) { draw(b, b.dataset.up, 'up'); });
        document.querySelectorAll('[data-talk]').forEach(function (a) { var n = data ? data.says.filter(function (s) { return !a.dataset.talk || s.day === a.dataset.talk; }).length : 0; a.hidden = !n; a.textContent = n === 1 ? 'Read the comment' : 'Read ' + n + ' comments'; });
      }
      groups.forEach(function (g) { g.addEventListener('click', function (e) { var b = e.target.closest('[data-tap]'); if (b) toggle(g.dataset.on, b.dataset.tap); }); });

      document.addEventListener('say:paint', paint);        // the archive's player moves its buttons from one day to the next

      // ----- the wall
      function row(s) {
        var li = el('li'), day = s.day && document.getElementById(s.day), meta = el('p', null, 'who-when'); li.id = 'say-' + s.id;
        if (s.state) li.append(el('span', s.state === 'done' ? 'Done' : 'I’m on it', 'verdict ' + s.state));
        li.append(el('p', s.text, 'saywords'));
        meta.append(el('b', s.name || 'Someone')); meta.append(' ' + when(s.at)); if (day && s.kind !== 'idea') { var a = el('a', 'About ' + when(s.day.slice(0, 10))); a.href = '#' + s.day; meta.append(' ', a); }
        li.append(meta);
        if (s.reply) { var r = el('div', null, 'reply'); r.append(el('b', 'Zac'), el('p', s.reply)); li.append(r); }
        if (s.kind === 'idea' && s.state !== 'done') { var b = el('button', 'Do it'); b.type = 'button'; b.dataset.up = s.id; b.setAttribute('aria-pressed', 'false'); b.append(el('b')); b.addEventListener('click', function () { toggle(s.id, 'up'); }); li.append(b); }
        return li;
      }
      function build(all) {
        if (!wall) return; var ideas = data.says.filter(function (s) { return s.kind === 'idea'; }).sort(function (a, b) { return (a.state === 'done') - (b.state === 'done') || b.up - a.up; }), says = data.says.filter(function (s) { return s.kind !== 'idea'; });
        [['.todo', ideas, 12], ['.heard', says, 8]].forEach(function (p) { var d = wall.querySelector(p[0]), some = all ? p[1] : p[1].slice(0, p[2]); d.hidden = !p[1].length; d.querySelector('ol').replaceChildren.apply(d.querySelector('ol'), some.map(row)); });
        wall.querySelector('[data-all]').hidden = all || (says.length <= 8 && ideas.length <= 12); wall.querySelector('.nobody').hidden = !!data.says.length;
      }
      if (wall) wall.querySelector('[data-all]').addEventListener('click', function () { build(true); paint(); });
      function load() { if (load.did) return; load.did = 1; fetch('/api/say').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { data = d; build(false); paint(); }).catch(function () {}); }
      paint();
      var near = [].concat([].slice.call(groups, 0, 1), wall || []);
      if (window.IntersectionObserver) { var o = new IntersectionObserver(function (es) { if (es.some(function (e) { return e.isIntersecting; })) { o.disconnect(); load(); } }, { rootMargin: '700px' }); near.forEach(function (n) { o.observe(n); }); } else load();

      // ----- the box
      forms.forEach(function (f) {
        var text = f.elements.text, label = f.querySelector('label[for="say-text"]'), starts = f.querySelector('.starts'), about = f.querySelector('.onday'), oops = f.querySelector('.oops'), go = f.querySelector('[type="submit"]'), sent = f.parentNode.querySelector('.sent'), box = f.closest('dialog'), day = '';
        function kind() {
          var idea = f.elements.kind.value === 'idea'; label.textContent = idea ? 'What should I do?' : 'Your comment'; starts.hidden = !idea; about.hidden = idea || !day;
          text.placeholder = idea ? 'A place, a person, a fight, a meal. Anything.' : 'Say anything. I read them all.';
        }
        function bad(m, field) { oops.textContent = m; oops.hidden = !m; [text, f.elements.name].forEach(function (x) { x.toggleAttribute('aria-invalid', !!m && x.name === field); }); if (m && field) f.elements[field].focus(); }
        function show(d, w, idea) {
          day = d || ''; about.textContent = day ? 'About ' + when(day.slice(0, 10)) + (w ? ', ' + w : '') : ''; if (idea) f.elements.kind.value = 'idea'; kind(); f.hidden = false; sent.hidden = true;
          if (box) { if (!box.open) box.showModal(); } else f.scrollIntoView({ block: 'center' }); text.focus({ preventScroll: true });
        }
        document.querySelectorAll('[data-say]').forEach(function (b) { b.addEventListener('click', function (e) { e.preventDefault(); show(b.dataset.say, b.dataset.where, b.dataset.kind === 'idea'); }); });
        f.sayAbout = show;
        f.querySelectorAll('[name="kind"]').forEach(function (r) { r.addEventListener('change', kind); });
        starts.addEventListener('click', function (e) { var b = e.target.closest('[data-start]'); if (!b) return; text.value = b.dataset.start; text.focus(); text.setSelectionRange(text.value.length, text.value.length); });
        var name = keep('say-name'); if (name) f.elements.name.value = name;
        text.addEventListener('input', function () { bad(''); }); f.elements.name.addEventListener('input', function () { bad(''); });
        f.addEventListener('submit', function (e) {
          e.preventDefault(); if (go.disabled) return; var k = f.elements.kind.value, t = text.value.trim();
          if (t.length < 2) return bad(k === 'idea' ? 'Write your suggestion first.' : 'Write your comment first.', 'text');
          go.disabled = true; go.textContent = 'Sending'; bad(''); keep('say-name', f.elements.name.value.trim());
          send('new', { kind: k, text: t, name: f.elements.name.value, day: k === 'idea' ? '' : day || f.dataset.day, website: f.elements.website.value }).then(function () {
            sent.querySelector('blockquote').textContent = t; text.value = ''; f.hidden = true; sent.hidden = false; sent.focus({ preventScroll: true }); if (!box) sent.scrollIntoView({ block: 'nearest' });
          }).catch(function (d) { bad(d && d.error || 'That didn’t send. Check your connection and try again. Your words are still here.', d && d.field); }).then(function () { go.disabled = false; go.textContent = 'Send it to Zac'; });
        });
        sent.querySelector('[data-more]').addEventListener('click', function () { show(day); });
        if (box) box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
        kind();
      });
    })();
