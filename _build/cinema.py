"""The pop-up player for rows of video cards (<ul class="reels">, as many as you like on a page). Nothing loads until someone taps a card. Used by the country pages, /da-lat-superfights/, /gyms/vietnam/lien-phong/, /interviews/, /bloopers/ and /where-is-zac/. A page may also have one YouTube video in #player, with or without a row of cards.

A card is a <button> with data-title and either data-id (YouTube; data-start is the second it starts at) or data-src (our own file, plus data-captions-src; add data-cc to start with the captions on, and data-cc-label to name them).
data-wide: 16:9. data-tall: 9:16. Neither: 4:5.
"""
BOX = '''    <dialog class="cinema" aria-label="Video"><form method="dialog"><a class="yt-more" href="https://www.youtube.com/@zac_crush" target="_blank" rel="noopener"><img src="/assets/brand/youtube.svg" alt="" width="40" height="28" loading="lazy">More on YouTube</a><button class="btn" type="submit" autofocus>Close</button></form><div class="frame"></div><p></p></dialog>'''
JS = '''    (function () {
      function yt(id, title, from) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&playsinline=1&rel=0' + (from ? '&start=' + from : ''); f.title = title; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; return f;
      }
      function own(src, title, words, on, label) {
        var v = document.createElement('video'); v.controls = v.playsInline = v.autoplay = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', title); v.src = src;
        if (words) { var t = document.createElement('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = label || 'English'; t.src = words; t.default = !!on; v.appendChild(t); }
        return v;
      }
      var p = document.getElementById('player');
      if (p) p.querySelector('.facade').addEventListener('click', function (e) { e.currentTarget.replaceWith(yt(p.dataset.id, p.dataset.title)); });
      var box = document.querySelector('.cinema'); if (!box) return; var hole = box.querySelector('.frame'), cap = box.querySelector('p'), from;
      document.querySelectorAll('.reels').forEach(function (list) { list.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return; var d = b.dataset, t = d.title; from = b;
        if (!box.showModal) { location.href = d.id ? 'https://www.youtube.com/watch?v=' + d.id : d.src; return; }
        cap.textContent = b.querySelector('b').textContent; box.classList.toggle('wide', 'wide' in d); box.classList.toggle('four-five', !('wide' in d) && !('tall' in d));
        hole.replaceChildren(d.id ? yt(d.id, t, d.start) : own(d.src, t, d.captionsSrc, 'cc' in d, d.ccLabel)); box.showModal();
      }); });
      box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
      box.addEventListener('close', function () { var v = hole.querySelector('video'); if (v) { v.pause(); v.removeAttribute('src'); v.load(); } hole.replaceChildren(); if (from) from.focus(); });   // letting go of the video frees the connection for the next one
    })();'''
