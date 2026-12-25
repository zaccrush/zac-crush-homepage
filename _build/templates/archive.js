    // The archive: one player for every day, with Newer and Older, a run through all of them, a random one, and one country at a time.
    (function () {
      var all = [].slice.call(document.querySelectorAll('.days button[data-key]')), box = document.querySelector('.diary'), hole = box.querySelector('.frame'), cap = box.querySelector('.under p'), taps = box.querySelector('.taps3'), steps = box.querySelectorAll('[data-step]'), v = document.createElement('video'), at = -1, run = false, from;
      v.controls = v.playsInline = true; v.setAttribute('playsinline', '');           // one video element for all of them, so a phone keeps the sound on from one day to the next
      function shown() { return all.filter(function (b) { return !b.closest('li').hidden; }); }
      function play(b) {
        var d = b.dataset, l = shown(); if (l.indexOf(b) < 0) { pick(''); l = shown(); } at = l.indexOf(b);
        cap.textContent = b.querySelector('time').textContent + ', ' + b.querySelector('b').textContent; box.classList.toggle('wide', 'wide' in d); box.classList.toggle('four-five', !('wide' in d) && !('tall' in d));
        taps.dataset.on = d.key; document.dispatchEvent(new Event('say:paint')); steps[0].disabled = at < 1; steps[1].disabled = at > l.length - 2;
        if (!box.open) { from = document.activeElement; if (box.showModal) box.showModal(); else { location.href = d.src || 'https://www.youtube.com/watch?v=' + d.id; return; } }
        if (d.id) { v.pause(); var f = document.createElement('iframe'); f.src = 'https://www.youtube-nocookie.com/embed/' + d.id + '?autoplay=1&playsinline=1&rel=0'; f.title = d.title; f.allow = 'autoplay; encrypted-media; picture-in-picture; web-share; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin'; hole.replaceChildren(f); return; }
        v.replaceChildren(); v.setAttribute('aria-label', d.title); v.src = d.src;
        if (d.captionsSrc) { var t = document.createElement('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = 'English'; t.src = d.captionsSrc; v.appendChild(t); }
        if (v.parentNode !== hole) hole.replaceChildren(v); var p = v.play(); if (p) p.catch(function () {});
      }
      function step(n) { var b = shown()[at + n]; if (b) play(b); else run = false; }
      v.addEventListener('ended', function () { if (run) step(1); });
      all.forEach(function (b) { b.addEventListener('click', function () { run = false; play(b); }); });
      document.querySelectorAll('[data-open]').forEach(function (b) { b.addEventListener('click', function () { run = false; play(all.find(function (x) { return x.dataset.key === b.dataset.open; })); }); });
      steps.forEach(function (b) { b.addEventListener('click', function () { step(+b.dataset.step); }); });
      document.getElementById('play-all').addEventListener('click', function () { run = true; play(shown()[0]); });
      document.getElementById('surprise').addEventListener('click', function () { var l = shown(), i; run = false; do { i = Math.floor(Math.random() * l.length); } while (l.length > 1 && i === at); play(l[i]); });
      box.querySelector('[data-comment]').addEventListener('click', function () { var b = shown()[at]; from = null; box.close(); document.querySelector('.sayit').sayAbout(b.dataset.key, b.querySelector('b').textContent.split(',')[0]); });
      box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
      box.addEventListener('close', function () { v.pause(); v.removeAttribute('src'); v.replaceChildren(); v.load(); hole.replaceChildren(); if (from) from.focus(); });
      box.addEventListener('keydown', function (e) { if (e.target === v) return; if (e.key === 'ArrowLeft') step(-1); if (e.key === 'ArrowRight') step(1); });

      // one country at a time
      var chips = document.querySelectorAll('.log-top .chip'), said = document.getElementById('log-count');
      function pick(land) {
        chips.forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.land === land); });
        all.forEach(function (b) { b.closest('li').hidden = !!land && b.dataset.land !== land; });
        document.querySelectorAll('.log').forEach(function (s) { s.hidden = !s.querySelector('li:not([hidden])'); }); at = -1;
        said.textContent = land ? shown().length + ' videos from ' + land : 'All ' + all.length + ' videos';
      }
      chips.forEach(function (c) { c.addEventListener('click', function () { pick(c.dataset.land); }); });

      // the two newest days move by themselves while they're on screen, without sound; not for people who asked for less motion or less data
      if (!window.IntersectionObserver || matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData)) return;
      var o = new IntersectionObserver(function (es) { es.forEach(function (e) {
        var b = e.target, m = b.querySelector('video');
        if (!m) { if (!e.isIntersecting) return; m = document.createElement('video'); m.muted = m.defaultMuted = m.loop = m.playsInline = true; ['muted', 'loop', 'playsinline'].forEach(function (a) { m.setAttribute(a, ''); }); m.setAttribute('aria-hidden', 'true'); m.tabIndex = -1; m.disableRemotePlayback = true; m.addEventListener('playing', function () { m.classList.add('in'); }, { once: true }); m.src = b.dataset.loop; b.insertBefore(m, b.querySelector('.play')); }
        if (e.isIntersecting && !box.open) { var p = m.play(); if (p) p.catch(function () {}); } else m.pause();
      }); }, { threshold: .4 });
      document.querySelectorAll('[data-loop]').forEach(function (b) { o.observe(b); });
    })();
