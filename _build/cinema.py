"""Rows of video cards (<ul class="reels">, as many as you like on a page). A tap plays the video inside its own card: /assets/js/play.js does that on every page, and there are no pop-ups (Zac, Dec 27, 2026).
Used by the country pages, /gyms/cambodia/ (a .gym-wall), /da-lat-superfights/, /gyms/vietnam/lien-phong/, /interviews/, /bloopers/, /techniques/ and more. A page may also have one YouTube video in #player, with or without a row of cards; JS below is only for that one.

A card is a <button> with a .pic inside, data-title and either data-id (YouTube) or data-src (our own file, plus data-captions-src; add data-cc to start with the captions on, and data-cc-label to name them).
data-wide: 16:9. data-tall: 9:16. Neither: 4:5.
"""
JS = '''    (function () {
      var p = document.getElementById('player'); if (!p) return;
      p.querySelector('.facade').addEventListener('click', function (e) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + p.dataset.id + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1'; f.title = p.dataset.title; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; e.currentTarget.replaceWith(f);
      });
    })();'''
