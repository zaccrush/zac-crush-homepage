    (function () {
      var q = document.getElementById('mo-q'), list = document.getElementById('mo-list'), head = document.getElementById('h-said'), count = document.getElementById('mo-count'), more = document.getElementById('mo-more');
      var start = { h: head.textContent, c: count.textContent, l: Array.from(list.children) }, play = list.querySelector('.play'), all, hits = [], shown = 0, loading;
      function norm(s) { return s.toLowerCase().replace(/đ/g, 'd').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
      function load() {
        return loading = loading || fetch(q.dataset.lines).then(function (r) { if (!r.ok) throw r; return r.json(); }).then(function (d) {
          all = []; d.forEach(function (v) { v.c.forEach(function (c, i) { all.push({ v: v, i: i, t: c[0], s: c[1], n: ' ' + norm(c[1]) + ' ' }); }); });
        }).catch(function () { loading = null; count.textContent = 'The lines didn’t load. Check your connection and try again.'; throw 0; });
      }
      function search(text) {
        var want = norm(text), words = want.split(' '), a = [], b = [], c = [], seen = {};
        all.forEach(function (l, k) {
          var next = all[k + 1], two = next && next.v === l.v ? l.n + next.n.slice(1) : l.n, at = two.indexOf(' ' + want);
          if (at >= 0 && at < l.n.length - 1) { l.two = at + want.length + 1 >= l.n.length; (two[at + want.length + 1] === ' ' ? a : b).push(l); }
          else if (words.length > 1 && words.every(function (w) { return l.n.indexOf(' ' + w) >= 0; })) { l.two = false; c.push(l); }
        });
        // whole words first, then words that start that way; one from each video before a second from any
        return [a, b, c].reduce(function (out, set) {
          var by = {}, order = [], turn = [];
          set.forEach(function (l) { if (seen[l.n]) return; seen[l.n] = 1; if (!by[l.v.k]) { by[l.v.k] = []; order.push(l.v.k); } by[l.v.k].push(l); });
          for (var r = 0; order.some(function (k) { return by[k][r]; }); r++) order.forEach(function (k) { if (by[k][r]) turn.push(by[k][r]); });
          return out.concat(turn);
        }, []);
      }
      function el(tag, cls, text) { var x = document.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; }
      function clock(t) { t = Math.floor(t); return Math.floor(t / 60) + ':' + ('0' + t % 60).slice(-2); }
      function card(l, words) {
        var li = el('li'), b = el('button'), p = el('span', 'pic'), i = el('img'), h = el('b'), text = l.s + (l.two ? ' ' + l.v.c[l.i + 1][1] : '');
        var bit = text.match(/^([a-z][^.!?]{0,24}[.!?]) (?=\S)/); if (bit && !words.some(function (x) { return (' ' + norm(bit[1])).indexOf(' ' + x) >= 0; })) text = text.slice(bit[0].length);      // the end of the sentence before
        b.type = 'button'; b.dataset.src = '/assets/video/' + l.v.k + '.mp4#t=' + Math.max(0, l.t - .4).toFixed(1); b.dataset.captionsSrc = '/assets/video/' + l.v.k + '.vtt'; b.dataset.cc = ''; b.dataset.title = l.v.n;
        if (l.v.s) b.dataset[l.v.s === 'w' ? 'wide' : 'tall'] = '';
        i.src = '/assets/video/' + l.v.k + '.jpg'; i.alt = ''; i.loading = 'lazy'; i.width = i.height = 640; p.append(i, play.cloneNode(true));
        h.append('“'); text.split(/(\s+)/).forEach(function (w) { var n = norm(w); h.append(n && words.some(function (x) { return n.indexOf(x) === 0; }) ? el('mark', '', w) : w); }); h.append('”');
        b.append(p, h, el('span', 'line', l.v.n), el('span', 'when', 'at ' + clock(l.t))); li.append(b);
        if (l.v.u) { var a = el('a', 'lnk whole', 'See the whole video'); a.href = l.v.u; li.append(a); }
        return li;
      }
      function add(words) { hits.slice(shown, shown + 12).forEach(function (l) { list.append(card(l, words)); }); shown = Math.min(hits.length, shown + 12); more.hidden = shown >= hits.length; }
      function address(text) { try { history.replaceState(null, '', text ? '?q=' + encodeURIComponent(text) : location.pathname); } catch (e) { } }
      function run(jump) {
        var text = q.value.trim(), want = norm(text);
        if (want.length < 2) { list.replaceChildren.apply(list, start.l); head.textContent = start.h; count.textContent = start.c; more.hidden = true; address(''); return; }
        load().then(function () {
          if (q.value.trim() !== text) return;
          hits = search(text); shown = 0; list.replaceChildren(); list.scrollLeft = 0; head.textContent = '“' + text + '”'; address(text);
          count.textContent = hits.length ? hits.length === 1 ? 'Said once.' : 'Said ' + hits.length + ' times.' : 'Nobody has said that on camera yet. Try another word.';
          add(want.split(' ')); if (jump) document.getElementById('said').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
        }).catch(function () { });
      }
      var wait; q.addEventListener('focus', function () { load().catch(function () { }); }, { once: true });
      q.addEventListener('input', function () { clearTimeout(wait); wait = setTimeout(run, 180); });
      q.form.addEventListener('submit', function (e) { e.preventDefault(); clearTimeout(wait); run(true); q.blur(); });
      document.querySelectorAll('[data-q]').forEach(function (b) { b.addEventListener('click', function () { q.value = b.dataset.q; run(true); }); });
      more.addEventListener('click', function () { var n = list.children.length; add(norm(q.value).split(' ')); if (list.children[n]) list.children[n].querySelector('button').focus({ preventScroll: true }); });
      document.getElementById('mo-any').addEventListener('click', function () {
        load().then(function () {
          var good = all.filter(function (l) { return l.s.length > 24 && /[.!?]$/.test(l.s) && l.s[0] !== '['; }), l = good[Math.floor(Math.random() * good.length)];
          q.value = ''; address(''); hits = [l]; shown = 0; l.two = false; list.replaceChildren(); head.textContent = 'Out of the blue'; count.textContent = 'Press it again for another one.'; add([]); list.querySelector('button').click();
        }).catch(function () { });
      });
      var ask = new URLSearchParams(location.search).get('q'); if (ask) { q.value = ask; run(true); }      // shared links: /moments/?q=nervous
    })();
