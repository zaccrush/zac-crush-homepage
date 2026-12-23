"""The pop-up player for a row of video cards (<ul class="reels">). Nothing loads until someone taps a card. Used by the country pages and /da-lat-superfights/. A page may also have one YouTube video in #player, with or without a row of cards.

A card is a <button> with data-title and either data-id (YouTube) or data-src (our own file, plus data-captions-src).
data-wide: 16:9. data-tall: 9:16. Neither: 4:5.
"""
BOX = '''    <dialog class="cinema" aria-label="Video"><form method="dialog"><button class="btn" type="submit">Close</button></form><div class="frame"></div><p></p></dialog>'''
JS = '''    (function () {
      function yt(id, title) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&playsinline=1&rel=0'; f.title = title; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; return f;
      }
      function own(src, title, words) {
        var v = document.createElement('video'); v.controls = v.playsInline = v.autoplay = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', title); v.src = src;
        if (words) { var t = document.createElement('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = 'English'; t.src = words; v.appendChild(t); }
        return v;
      }
      var p = document.getElementById('player');
      if (p) p.querySelector('.facade').addEventListener('click', function (e) { e.currentTarget.replaceWith(yt(p.dataset.id, p.dataset.title)); });
      var list = document.querySelector('.reels'), box = document.querySelector('.cinema'); if (!list) return; var hole = box.querySelector('.frame'), cap = box.querySelector('p'), from;
      list.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return; var d = b.dataset, t = d.title; from = b;
        if (!box.showModal) { location.href = d.id ? 'https://www.youtube.com/watch?v=' + d.id : d.src; return; }
        cap.textContent = b.querySelector('b').textContent; box.classList.toggle('wide', 'wide' in d); box.classList.toggle('four-five', !('wide' in d) && !('tall' in d));
        hole.replaceChildren(d.id ? yt(d.id, t) : own(d.src, t, d.captionsSrc)); box.showModal();
      });
      box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
      box.addEventListener('close', function () { hole.replaceChildren(); if (from) from.focus(); });
    })();'''
