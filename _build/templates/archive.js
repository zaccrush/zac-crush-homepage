    // The archive: every day plays in its own card (play.js), with Newer and Older under it, a run through all of them, a random one, and one country at a time.
    (function () {
      var all = [].slice.call(document.querySelectorAll('.days button[data-key]')), under = document.querySelector('.under'), taps = under.querySelector('.taps3'), steps = under.querySelectorAll('[data-step]'), at = -1, run = false;
      function shown() { return all.filter(function (b) { return !b.closest('li').hidden; }); }
      function play(b) {
        var l = shown(); if (l.indexOf(b) < 0) { pick(''); l = shown(); } at = l.indexOf(b);
        taps.dataset.on = b.dataset.key; document.dispatchEvent(new Event('say:paint')); steps[0].disabled = at < 1; steps[1].disabled = at > l.length - 2;
        window.zPlay.start(b, { data: window.zPlay.read(b), with: under, ended: run && at < l.length - 1 ? function () { step(1); } : null });
      }
      function step(n) { var b = shown()[at + n]; if (b) play(b); else run = false; }
      all.forEach(function (b) { b.addEventListener('click', function () { run = false; play(b); }); });
      document.querySelectorAll('[data-open]').forEach(function (b) { b.addEventListener('click', function () { run = false; window.zPlay.start(b, { pic: b, data: window.zPlay.read(all.find(function (x) { return x.dataset.key === b.dataset.open; })) }); }); });
      steps.forEach(function (b) { b.addEventListener('click', function () { step(+b.dataset.step); }); });
      document.getElementById('play-all').addEventListener('click', function () { run = true; play(shown()[0]); });
      document.getElementById('surprise').addEventListener('click', function () { var l = shown(), i; run = false; do { i = Math.floor(Math.random() * l.length); } while (l.length > 1 && i === at); play(l[i]); });
      under.querySelector('[data-comment]').addEventListener('click', function () { var b = shown()[at]; window.zPlay.stop(); document.querySelector('.sayit').sayAbout(b.dataset.key, b.querySelector('b').textContent.split(',')[0]); });

      // one country at a time
      var chips = document.querySelectorAll('.log-top .chip'), said = document.getElementById('log-count');
      function pick(land) {
        window.zPlay.stop();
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
        if (e.isIntersecting) { var p = m.play(); if (p) p.catch(function () {}); } else m.pause();
      }); }, { threshold: .4 });
      document.querySelectorAll('[data-loop]').forEach(function (b) { o.observe(b); });
    })();
