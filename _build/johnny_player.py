"""The player for our own video files in .talk blocks (Johnny Tri Nguyen and Face to Face). first: the id of the video that chapters and ?t= links move."""
_JS = '''    // Our own videos: each loads only when someone presses play, or picks a moment.
    (function () {
      function open(box, t) {
        var v = box.querySelector('video'), b = box.querySelector('.facade');
        if (!v) {
          v = document.createElement('video'); v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.setAttribute('aria-label', b.dataset.title);
          if (b.dataset.captionsSrc) { var k = document.createElement('track'); k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = b.dataset.captionsSrc; k.default = true; v.appendChild(k); }
          v.addEventListener('play', function () { document.querySelectorAll('.talk video').forEach(function (o) { if (o !== v) o.pause(); }); });
          v.src = b.dataset.src; b.replaceWith(v);
        }
        if (t !== undefined) { if (v.readyState) v.currentTime = t; else v.addEventListener('loadedmetadata', function () { v.currentTime = t; }, { once: true }); }
        var r = box.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight + 40) box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
        v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {});
      }
      var first = document.getElementById('__FIRST__');
      document.querySelectorAll('.talk .facade').forEach(function (b) { b.addEventListener('click', function () { open(b.parentNode); }); });
      document.querySelectorAll('[data-plays]').forEach(function (b) { b.addEventListener('click', function () { open(document.getElementById(b.dataset.plays)); }); });
      document.querySelectorAll('[data-t]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); open(first, +a.dataset.t);
          document.querySelectorAll('.chapters a').forEach(function (c) { c.setAttribute('aria-current', c.dataset.t === a.dataset.t ? 'true' : 'false'); });
        });
      });
      var t = parseInt(new URLSearchParams(location.search).get('t'), 10);   // shared links: ?t=150
      if (t >= 0) open(first, t);
    })();'''
def own_script(first): return _JS.replace('__FIRST__', first)
