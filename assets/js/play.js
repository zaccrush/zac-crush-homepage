/* Every video plays where it is, in one tap (Zac, Dec 27, 2026: no pop-ups, no extra step). One at a time; the photo comes back when it ends.
   Cards: a button in .reels or .gym-wall with data-id (YouTube) or data-src (our file); a link with data-set/data-at into window.playSets (the two-language pages); photo links to YouTube.
   Page scripts can use window.zPlay.start(button, options) and window.zPlay.stop(). */
(function () {
  var cur = null, tick = 0, calm = matchMedia('(prefers-reduced-motion: reduce)'), phone = matchMedia('(max-width: 680px)'), YT = 'https://www.youtube-nocookie.com';
  function el(tag, cls) { var x = document.createElement(tag); if (cls) x.className = cls; return x; }
  function fine(p) { if (p) p.catch(function () { if (cur) cur.stage.classList.add('on'); }); }

  /* ---------- YouTube: some phones ignore autoplay in a frame, so the player is also told to play; if it still won't, it starts without sound ---------- */
  var frames = [], SHY = matchMedia('(hover: none)').matches || (/Safari\//.test(navigator.userAgent) && !/Chrome|Chromium|Edg|Android/.test(navigator.userAgent));      // Safari and phones
  function tell(f, name) { if (f.contentWindow) f.contentWindow.postMessage(JSON.stringify({ event: 'command', func: name, args: [] }), '*'); }
  document.addEventListener('load', function (e) {
    var f = e.target; if (f.tagName !== 'IFRAME' || f.src.indexOf('enablejsapi=1') < 0) return;
    var x = { f: f, state: null, asked: false, n: 0 }; frames = frames.filter(function (o) { return o.f !== f && o.f.isConnected; }); frames.push(x);
    if (!cur || cur.media !== f) stop();                                        // a player elsewhere on the page has started
    frames.forEach(function (o) { if (o.f !== f) tell(o.f, 'pauseVideo'); });
    var hello = setInterval(function () { if (x.state !== null || ++x.n > 40 || !f.isConnected) return clearInterval(hello); f.contentWindow.postMessage(JSON.stringify({ event: 'listening', id: 1, channel: 'widget' }), '*'); }, 200);
    setTimeout(function () { if (cur && cur.media === f) cur.stage.classList.add('on'); }, 1200);
  }, true);
  addEventListener('message', function (e) {
    if (!/^https:\/\/www\.youtube(-nocookie)?\.com$/.test(e.origin)) return;
    var x = frames.find(function (o) { return o.f.contentWindow === e.source; }), d; if (!x) return;
    try { d = typeof e.data === 'string' ? JSON.parse(e.data) : e.data; } catch (err) { return; }
    var s = d.event === 'onStateChange' ? d.info : d.info && typeof d.info === 'object' && typeof d.info.playerState === 'number' ? d.info.playerState : null;
    if (d.event === 'onReady' || d.event === 'initialDelivery' || s !== null) {
      if (x.state === null) x.state = -1;
      if (!x.asked) { x.asked = true; tell(x.f, 'playVideo'); var tries = 0, nudge = SHY && setInterval(function () { if (x.state === 1 || x.state === 3 || ++tries > 6 || !x.f.isConnected) return clearInterval(nudge); tell(x.f, 'mute'); tell(x.f, 'playVideo'); }, 900); }
    }
    if (s === null) return; var was = x.state; x.state = s;
    if (cur && cur.media === x.f) { if (s === 1) cur.stage.classList.add('on'); if (s === 0 && was > 0) over(); }
  });
  function tube(d) {
    var f = el('iframe'); f.title = d.title; f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
    f.src = YT + '/embed/' + d.id + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1'; return f;
  }
  var warm; function hint(e) { if (warm || !e.target.closest || !e.target.closest('[data-id], .facade, .quilt a')) return; warm = 1; [YT, 'https://www.google.com'].forEach(function (h) { var l = el('link'); l.rel = 'preconnect'; l.href = h; document.head.append(l); }); }
  document.addEventListener('pointerover', hint, { passive: true }); document.addEventListener('touchstart', hint, { passive: true });

  /* ---------- our own files ---------- */
  function own(d) {
    var v = el('video'); v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title); v.src = d.src;
    if (d.vtt) { var t = el('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = d.label || 'English'; t.src = d.vtt; t.default = !!d.cc; v.append(t); }
    v.addEventListener('playing', function () { if (cur && cur.media === v) cur.stage.classList.add('on'); });
    v.addEventListener('error', function () { if (cur && cur.media === v) cur.stage.classList.add('on'); });
    v.addEventListener('ended', function () { if (cur && cur.media === v) over(); }); return v;
  }
  document.addEventListener('play', function (e) { if (cur && e.target !== cur.media && !e.target.muted) stop(); }, true);

  /* ---------- the words, in two languages, as they are spoken ---------- */
  function pair(p, first, a, b) { var two = (window.playSets || {}).lang || 'vi'; (first === 'en' ? [['en', b], [two, a]] : [[two, a], ['en', b]]).forEach(function (x) { var s = el('span'); s.lang = x[0]; s.textContent = x[1]; p.append(s, ' '); }); return p; }
  function speak(c, d) {
    var lines = (d.lines || []).filter(function (l) { return l[0] !== null; }); if (!lines.length) return;
    var live = el('div', 'live'), now = -2, quiet = [].filter.call(c.host.querySelectorAll(':scope > .said, :scope > .meant, :scope > .heard'), Boolean), tall = 0;
    quiet.forEach(function (q) { tall += q.getBoundingClientRect().height; }); live.style.minHeight = Math.ceil(tall) + 'px';
    if (quiet.length) { quiet[0].before(live); quiet.forEach(function (q) { q.hidden = true; }); } else if (c.half) c.half.append(live); else c.host.append(live);
    c.undo.push(function () { live.remove(); quiet.forEach(function (q) { q.hidden = false; }); });
    if (lines.length > 1 && c.host.classList.contains('oc-who')) {
      var all = el('details', 'every'), s = el('summary'), two = (window.playSets || {}).lang; pair(s, two, two === 'km' ? 'ពាក្យទាំងអស់' : 'Toàn bộ lời nói', 'Every word'); all.append(s);
      lines.forEach(function (l) { var b = el('button'); b.type = 'button'; pair(b, d.s, l[2], l[3]); b.addEventListener('click', function () { c.media.currentTime = l[0]; fine(c.media.play()); }); all.append(b); });
      live.after(all); c.undo.push(function () { all.remove(); });
    }
    (function look() {
      if (cur !== c) return; var t = c.media.currentTime, on = -1; lines.forEach(function (l, i) { if (t >= l[0] - .12) on = i; });
      if (on < 0) on = 0; if (on !== now) { now = on; var p = el('p'); live.replaceChildren(pair(p, d.s, lines[on][2], lines[on][3])); }
      tick = requestAnimationFrame(look);
    })();
  }

  /* ---------- layout: cards slide to their new places instead of jumping ---------- */
  function where(list) { return list ? [].map.call(list.children, function (x) { return [x, x.getBoundingClientRect()]; }) : []; }
  function glide(was) {
    if (calm.matches) return;
    was.forEach(function (w) { var r = w[1], n = w[0].getBoundingClientRect(), x = r.left - n.left, y = r.top - n.top; if (!r.width || !n.width || (Math.abs(x) < 2 && Math.abs(y) < 2) || (r.top > innerHeight && n.top > innerHeight) || (r.bottom < 0 && n.bottom < 0)) return; w[0].animate([{ transform: 'translate(' + x + 'px,' + y + 'px)' }, { transform: 'none' }], { duration: 420, easing: 'cubic-bezier(.2,.75,.2,1)' }); });
  }
  function stop(quiet) {
    if (!cur) return; var c = cur, was = quiet ? [] : where(c.list); cur = null; cancelAnimationFrame(tick);
    if (c.media.tagName === 'VIDEO') { c.media.pause(); c.media.removeAttribute('src'); c.media.load(); }        // letting go of the video frees the connection for the next one
    var had = c.stage.contains(document.activeElement); c.stage.remove(); c.undo.reverse().forEach(function (f) { f(); }); glide(was);
    if (had && c.btn.isConnected) c.btn.focus({ preventScroll: true });
  }
  function over() { var next = cur && cur.ended; if (next) next(); else stop(); }

  function start(btn, o) {
    o = o || {}; var d = o.data; if (!d) return;
    if (cur && cur.btn === btn && !o.again) { if (cur.media.tagName === 'VIDEO') { if (cur.media.paused) fine(cur.media.play()); else cur.media.pause(); } return; }
    var pic = o.pic || btn.querySelector('.pic') || btn, cover = pic.closest('button, a') || pic, gym = cover.classList.contains('face');
    var li = cover.closest('li'), host = li || cover.closest('section') || cover.parentNode, list = li && li.parentNode, was = where(list);
    if (cur && cur.list !== list) stop(); else stop(true);
    var box = pic.getBoundingClientRect(), stage = el('div', 'stage'), still = pic.querySelector('picture, img'), c = { btn: btn, stage: stage, host: host, list: list, undo: [], ended: o.ended }, small = phone.matches;
    c.half = !li && pic === cover && cover.parentNode.classList.contains('half') ? cover.parentNode.querySelector(':scope > div:not(.pic, .stage)') : null;
    if (still) { still = still.cloneNode(true); still.classList.add('still'); stage.append(still); }
    c.media = d.id ? tube(d) : own(d); stage.append(c.media);
    var gone = gym || pic === cover ? cover : pic; gone.classList.add('v-off'); host.classList.add('playing'); if (pic !== btn && btn !== cover) btn.classList.add('v-now'); cover.before(stage);
    c.undo.push(function () { gone.classList.remove('v-off'); host.classList.remove('playing'); btn.classList.remove('v-now'); });
    var shape = { wide: 16 / 9, tall: 9 / 16 }[d.shape] || .8, ratio = box.width / box.height;
    if (!li && cover.parentNode.classList.contains('half')) { stage.className += ' pic ' + (cover.className.match(/\bwide\b/) || ''); if (small || innerWidth <= 800) stage.style.aspectRatio = shape; }
    else if (!li) {
      stage.style.aspectRatio = ratio; if (small && cover.parentNode.classList.contains('quilt')) { stage.style.width = '200%'; stage.style.aspectRatio = 2 * ratio; if (box.left > 10) stage.style.marginLeft = '-100%'; stage.style.zIndex = 2; }      // on a phone it covers the caption beside it
    }
    else {
      var g = getComputedStyle(list), grid = g.display === 'grid', cols = grid ? g.gridTemplateColumns.split(' ').length : 1, side = grid && /column/.test(g.gridAutoFlow), seen = [].filter.call(list.children, function (x) { return !x.hidden; }), i = seen.indexOf(li);
      if (side && small) {                                                       // a sideways strip on a phone: the card opens to the width of the screen
        list.style.setProperty('--card', li.getBoundingClientRect().width + 'px'); list.classList.add('one-up'); stage.style.aspectRatio = shape;
        li.style.setProperty('--open', d.shape === 'tall' ? 'min(calc(100vw - 32px), 43svh)' : 'calc(100vw - 32px)');
        c.undo.push(function () { list.classList.remove('one-up'); li.style.removeProperty('--open'); });
        setTimeout(function () { if (cur === c) list.scrollTo({ left: list.scrollLeft + li.getBoundingClientRect().left - 16, behavior: calm.matches ? 'auto' : 'smooth' }); }, 60);
      } else if (grid && !side && cols > 1 && (small || (d.shape === 'wide' && box.width < 440)) && !list.matches('.gym-wall, .oc-wall')) {      // too small to watch: it takes two places, and the others move over
        var gap = parseFloat(g.columnGap) || 0; li.style.gridArea = (Math.floor(i / cols) + 1) + ' / ' + (Math.min(i % cols, cols - 2) + 1) + ' / auto / span 2';
        stage.style.aspectRatio = small ? shape : ratio < 1.3 ? (2 * box.width + gap) / box.height : shape;
        c.undo.push(function () { li.style.gridArea = ''; });
      } else stage.style.aspectRatio = small ? shape : ratio;
    }
    cur = c; if (o.with) { cover.after(o.with); o.with.hidden = false; c.undo.push(function () { o.with.hidden = true; }); }
    [].forEach.call(document.querySelectorAll('video'), function (v) { if (v !== c.media) v.pause(); }); frames.forEach(function (x) { if (x.f !== c.media) tell(x.f, 'pauseVideo'); });
    if (d.src) { fine(c.media.play()); speak(c, d); }
    glide(was.filter(function (w) { return w[0] !== li; })); c.media.focus({ preventScroll: true });
    requestAnimationFrame(function () { if (cur !== c) return; var r = stage.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight) scrollTo({ top: scrollY + r.top - Math.max(12, (innerHeight - r.height) / 2), behavior: calm.matches ? 'auto' : 'smooth' }); });
  }
  function read(b) { var s = b.dataset, t = s.title || (b.querySelector('b') || b).textContent; return s.id || s.src ? { id: s.id, src: s.src, vtt: s.captionsSrc, cc: 'cc' in s, label: s.ccLabel, title: t, shape: 'wide' in s ? 'wide' : 'tall' in s ? 'tall' : '' } : null; }
  function spot(set, at) { return [].find.call(document.querySelectorAll('[data-at="' + at + '"]'), function (a) { return (a.dataset.set || 'one') === set && (a.matches('.pic') || a.querySelector('.pic')); }); }
  function fromSet(a, auto) {
    var set = a.dataset.set || 'one', at = +a.dataset.at, all = window.playSets.sets[set], x = all[at], home = spot(set, at) || a;
    start(home, { again: auto, pic: home.matches('.pic') ? home : home.querySelector('.pic'), data: { id: x.id, src: x.src, title: x.n || x.t.join('. '), shape: x.tall ? 'tall' : x.wide ? 'wide' : '', lines: x.l, s: x.s },
      ended: auto && at < all.length - 1 ? function () { var n = spot(set, at + 1); if (n) fromSet(n, true); else stop(); } : null });
  }
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || !e.target.closest) return; var a = e.target.closest('[data-at]');
    if (a && window.playSets) { e.preventDefault(); return fromSet(a, 'auto' in a.dataset); }
    a = e.target.closest('.reels:not(.days) button, .gym-wall button');
    if (a) { var d = read(a), li = a.closest('li'); if (d) start(a, { data: d, pic: a.querySelector('.pic') || li.querySelector('.face .pic') }); return; }
    a = e.target.closest('.quilt a[href*="youtube.com/watch?v="], a.pic[href*="youtube.com/watch?v="]');
    if (a) { e.preventDefault(); start(a, { pic: a, data: { id: a.href.split('v=')[1].split('&')[0], title: a.getAttribute('aria-label') || 'Video', shape: 'wide' } }); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && cur && !document.fullscreenElement) stop(); });
  window.zPlay = { start: start, stop: stop, read: read, is: function (b) { return !!cur && cur.btn === b; } };
})();
