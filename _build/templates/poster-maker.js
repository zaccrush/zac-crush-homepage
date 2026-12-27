    // The fight poster maker (_build/tools.py). The poster is drawn here, on the visitor's own phone or computer: photos are read by the page and never sent anywhere.
    // Three looks in the site's own colours, two shapes. The only thing that leaves the page is "one more poster was saved", for the count a sponsor is shown.
    (function () {
      var form = document.getElementById('pm-form'), cv = document.getElementById('pm-canvas'); if (!form || !cv) return;
      var x = cv.getContext('2d'), INK = '#0a1f3a', RED = '#d2142c', BLUE = '#1249c6', QUIET = '#b9c6d8', GREY = '#4d5d73', W = 1080;
      var pics = { a: null, b: null }, paint = {}, tight = false, waiting = false, touched = false, counted = 0;
      var say = document.getElementById('pm-say'), save = document.getElementById('pm-save'), share = document.getElementById('pm-share');
      function field(n) { return form.elements[n]; }
      function val(n) { var f = field(n); return f ? String(f.value || '').replace(/\s+/g, ' ').trim() : ''; }
      // An empty box shows its example until somebody has typed anywhere, so the first thing people see is a whole poster.
      function txt(n) { var v = val(n); return v || touched ? v : field(n).placeholder || ''; }
      function up(s) { return s.toLocaleUpperCase(); }
      function image(src) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = src; }); }

      // ----- words -----
      // Headlines are set in Archivo Tight, a fixed narrow cut of the site's typeface. Until it has arrived, or if it never does, the ordinary one is squeezed to about the same width.
      function face(o, size) { return (o.brush ? '' : (o.weight || 900) + ' ') + size + 'px ' + (o.brush ? 'Brush, ' : o.tight && tight ? '"Archivo Tight", ' : '') + 'Archivo, sans-serif'; }
      function squeeze(o) { return o.tight && !tight && !o.brush ? .7 : 1; }
      function wide(t, o, size) { x.font = face(o, size); return x.measureText(t).width * squeeze(o); }
      function fit(t, o) { var size = o.size; while (size > (o.least || 24) && wide(t, o, size) > o.max) size -= 2; return size; }
      function put(t, px, py, o, size) {
        size = size || fit(t, o); x.font = face(o, size); x.textAlign = o.align || 'center'; x.textBaseline = 'middle'; x.fillStyle = o.colour;
        var k = squeeze(o); x.save(); x.translate(px, py); if (o.turn) x.rotate(o.turn * Math.PI / 180); x.scale(k, 1);
        if (o.edge) { x.lineJoin = 'round'; x.lineWidth = o.edge; x.strokeStyle = o.colour; x.strokeText(t, 0, 0); }
        x.fillText(t, 0, 0); x.restore(); return size;
      }
      // A long name goes on two lines when one line would make it small.
      function rows(t, o, high) {
        var one = fit(t, o), words = t.split(' '), best = null, i, a, b, size;
        if (words.length > 1 && one < o.size * .62) {
          for (i = 1; i < words.length; i++) {
            a = words.slice(0, i).join(' '); b = words.slice(i).join(' ');
            size = Math.min(fit(a, o), fit(b, o), Math.floor(high / 2.1));
            if (!best || size > best.size) best = { lines: [a, b], size: size };
          }
          if (best.size > one * 1.15) return best;
        }
        return { lines: [t], size: one };
      }
      function shape(points, colour) { x.beginPath(); points.forEach(function (p, n) { x[n ? 'lineTo' : 'moveTo'](p[0], p[1]); }); x.closePath(); if (colour) { x.fillStyle = colour; x.fill(); } }

      // ----- photos: each fills its panel, and the sliders move it -----
      function photo(k, points) {
        var p = pics[k], xs = points.map(function (q) { return q[0]; }), ys = points.map(function (q) { return q[1]; });
        var rx = Math.min.apply(0, xs), ry = Math.min.apply(0, ys), rw = Math.max.apply(0, xs) - rx, rh = Math.max.apply(0, ys) - ry;
        var zoom = 1 + (+field(k + 'z').value || 0) / 100, s = Math.max(rw / p.w, rh / p.h) * zoom, dw = p.w * s, dh = p.h * s;
        x.save(); shape(points); x.clip();
        x.drawImage(p.el, rx - (dw - rw) * (+field(k + 'x').value / 100), ry - (dh - rh) * (+field(k + 'y').value / 100), dw, dh);
        x.restore();
      }

      function draw() {
        waiting = false;
        var story = val('shape') !== 'post', H = story ? 1920 : 1350, look = val('look') || 'corners', dark = look !== 'paper', brush = look === 'paper';
        var title = up(txt('title')), a = up(txt('a')), b = up(txt('b')), an = txt('an'), bn = txt('bn'), when = up(txt('when')), where = txt('where'), more = txt('more');
        var hasA = !!pics.a, hasB = !!pics.b, any = hasA || hasB, fg = dark ? '#fff' : INK, soft = dark ? QUIET : GREY, y, i;
        cv.width = W; cv.height = H;
        // the ground
        x.fillStyle = dark ? INK : '#fff'; x.fillRect(0, 0, W, H);
        if (look === 'night') {
          var glow = x.createRadialGradient(W / 2, H * .56, 0, W / 2, H * .56, H * .5); glow.addColorStop(0, 'rgba(18,73,198,.62)'); glow.addColorStop(1, 'rgba(18,73,198,0)'); x.fillStyle = glow; x.fillRect(0, 0, W, H);
          shape([[90, 0], [330, 0], [860, H * .8], [470, H * .8]], 'rgba(255,255,255,.055)'); shape([[750, 0], [990, 0], [610, H * .8], [220, H * .8]], 'rgba(255,255,255,.055)');
        }
        // how the height is shared out. Stories cover the top and the bottom with their own buttons.
        var top = story ? 176 : 64, end = H - (story ? 150 : 76), th = title ? (story ? 168 : 130) : 0, ph = any ? (story ? 640 : 420) : 0;
        var ih = (when ? (story ? 150 : 118) : 0) + (where ? 62 : 0) + (more ? 62 : 0) + ((when || where || more) ? 26 : 0);
        var nh = end - top - th - ph - ih - (any ? 20 : 0);
        // the event
        y = top;
        if (title) {
          if (brush) { if (paint.ink) x.drawImage(paint.ink, 20, y + 8, 1040, th - 24); else { x.fillStyle = INK; x.fillRect(30, y + 14, 1020, th - 36); } put(title, W / 2, y + th / 2 - 2, { brush: true, size: story ? 104 : 84, max: 900, colour: '#fff', turn: -1, edge: 3 }); }
          else {
            put(title, W / 2, y + th / 2 - 8, { tight: true, size: story ? 124 : 100, max: look === 'night' ? 820 : 980, colour: '#fff' });
            if (look === 'night') { var tw = wide(title, { tight: true }, fit(title, { tight: true, size: story ? 124 : 100, max: 820 })) / 2 + 28; x.fillStyle = RED; x.fillRect(40, y + th / 2 - 12, Math.max(0, W / 2 - tw - 40), 8); x.fillRect(W / 2 + tw, y + th / 2 - 12, Math.max(0, W / 2 - tw - 40), 8); }
            else { x.fillStyle = RED; x.fillRect(0, y + th - 14, W / 2, 10); x.fillStyle = BLUE; x.fillRect(W / 2, y + th - 14, W / 2, 10); }
          }
          y += th;
        }
        // the photos: one fills the width, two share it across a slant
        if (any) {
          var y0 = y + 6, y1 = y0 + ph, lean = 54, gap = 7, left = [[0, y0], [W / 2 + lean - gap, y0], [W / 2 - lean - gap, y1], [0, y1]], right = [[W / 2 + lean + gap, y0], [W, y0], [W, y1], [W / 2 - lean + gap, y1]], whole = [[0, y0], [W, y0], [W, y1], [0, y1]];
          if (brush) { x.fillStyle = INK; x.fillRect(0, y0 - 6, W, ph + 12); }
          if (hasA && hasB) { photo('a', left); photo('b', right); if (!brush) { x.fillStyle = RED; x.fillRect(0, y1 - 12, W / 2 - lean - gap, 12); x.fillStyle = BLUE; x.fillRect(W / 2 - lean + gap, y1 - 12, W / 2 + lean - gap, 12); } }
          else photo(hasA ? 'a' : 'b', whole);
          if (look === 'night') { var fade = x.createLinearGradient(0, y0 + ph * .45, 0, y1); fade.addColorStop(0, 'rgba(10,31,58,0)'); fade.addColorStop(1, 'rgba(10,31,58,.96)'); x.fillStyle = fade; x.fillRect(0, y0 + ph * .45, W, ph * .55 + 1); }
          y = y1 + 14;
        }
        // the names
        var two = a && b, vs = two ? (story ? 118 : 92) : 0, slab = Math.max(90, (nh - vs) / (two ? 2 : 1)), pad = look === 'corners' ? 60 : 50;
        function name(t, sub, y2, k) {
          var red = k === 'a', lineH, r, o, cx, sy, n, base;
          if (look === 'corners') {
            shape(red ? [[0, y2], [W - 36, y2], [W - 132, y2 + slab], [0, y2 + slab]] : [[132, y2], [W, y2], [W, y2 + slab], [36, y2 + slab]], red ? RED : BLUE);
            o = { tight: true, size: Math.min(250, slab * (sub ? .56 : .7)), max: W - pad - 190, colour: '#fff', align: red ? 'left' : 'right', least: 40 }; cx = red ? pad : W - pad;
          } else if (look === 'night') { o = { tight: true, size: Math.min(270, slab * (sub ? .62 : .78)), max: W - 100, colour: '#fff', least: 40 }; cx = W / 2; }
          else { o = { brush: true, size: Math.min(230, slab * (sub ? .56 : .7)), max: W - 130, colour: INK, least: 40, turn: red ? -2 : 2, edge: 5 }; cx = W / 2; }
          r = rows(t, o, slab * (sub ? .74 : .9)); lineH = r.size * (brush ? 1.08 : .94); n = r.lines.length;
          base = y2 + slab / 2 - (sub ? 26 : 0) - (n - 1) * lineH / 2 + (brush ? 0 : r.size * .04);
          r.lines.forEach(function (l, j) { put(l, cx, base + j * lineH, o, r.size); });
          if (sub) { sy = base + (n - 1) * lineH + r.size * .5 + 34; put(sub, cx, Math.min(sy, y2 + slab - 30), { weight: 700, size: 40, max: o.max, colour: look === 'corners' ? '#fff' : soft, align: o.align }); }
        }
        if (a) name(a, an, y, 'a');
        if (two) {
          var vy = y + slab + vs / 2;
          if (brush) put('VS', W / 2, vy, { brush: true, size: vs * .78, max: 300, colour: RED, edge: 4 });
          else { x.beginPath(); x.arc(W / 2, vy, vs * .6, 0, 2 * Math.PI); x.fillStyle = look === 'night' ? RED : '#fff'; x.fill(); put('VS', W / 2, vy + 3, { tight: true, size: vs * .64, max: 200, colour: look === 'night' ? '#fff' : INK }); }
        }
        if (b) name(b, bn, y + (a ? slab + vs : 0), 'b');
        // when, where and one more line
        y = end - ih + 26;
        if (when) {
          var wh = story ? 150 : 118;
          if (brush) { if (paint.red) x.drawImage(paint.red, 30, y + 4, 1020, wh - 14); else { x.fillStyle = RED; x.fillRect(40, y + 8, 1000, wh - 22); } put(when, W / 2, y + wh / 2 - 4, { brush: true, size: story ? 96 : 78, max: 880, colour: '#fff', edge: 3 }); }
          else if (look === 'night') { var ws = fit(when, { tight: true, size: story ? 112 : 90, max: 900 }), half = wide(when, { tight: true }, ws) / 2 + 44; shape([[W / 2 - half - 14, y + 8], [W / 2 + half + 14, y + 8], [W / 2 + half - 14, y + wh - 16], [W / 2 - half + 14, y + wh - 16]], RED); put(when, W / 2, y + wh / 2 - 2, { tight: true, size: ws, max: 900, colour: '#fff' }, ws); }
          else put(when, W / 2, y + wh / 2, { tight: true, size: story ? 132 : 104, max: 980, colour: '#fff' });
          y += wh;
        }
        if (where) { put(where, W / 2, y + 30, { weight: 700, size: 44, max: 980, colour: fg }); y += 62; }
        if (more) { put(more, W / 2, y + 30, { weight: 600, size: 38, max: 980, colour: soft }); }
        // where it was made
        put('zaccrush.com/poster', W / 2, H - (story ? 96 : 40), { weight: 700, size: 26, max: 600, colour: soft });
        cv.setAttribute('aria-label', 'Your poster. ' + [title, two ? a + ' versus ' + b : a || b, when, where, more].filter(Boolean).join('. '));
      }
      function later() { if (!waiting) { waiting = true; requestAnimationFrame(draw); } }

      // ----- the boxes -----
      function keep() { try { var o = {}; ['title', 'a', 'an', 'b', 'bn', 'when', 'where', 'more', 'look', 'shape'].forEach(function (n) { o[n] = val(n); }); localStorage.setItem('pm-poster', JSON.stringify(o)); } catch (e) {} }
      try { var old = JSON.parse(localStorage.getItem('pm-poster') || 'null'); if (old) { Object.keys(old).forEach(function (n) { var f = field(n); if (f && old[n]) { f.value = old[n]; if (n !== 'look' && n !== 'shape') touched = true; } }); } } catch (e) {}
      form.addEventListener('input', function (e) { if (e.target.type === 'text') touched = true; keep(); later(); });
      form.addEventListener('change', function () { keep(); later(); });
      form.addEventListener('submit', function (e) { e.preventDefault(); });
      ['a', 'b'].forEach(function (k) {
        var pick = document.getElementById('pm-p' + k), box = pick.closest('.pm-photo'), drop = box.querySelector('[data-drop]'), err = box.querySelector('.err');
        pick.addEventListener('change', function () {
          var f = pick.files && pick.files[0]; if (!f) return; var url = URL.createObjectURL(f); err.textContent = '';
          image(url).then(function (i) {
            // a copy no bigger than it needs to be, so a 48-megapixel photo doesn't slow a phone down
            var s = Math.min(1, 2200 / Math.max(i.naturalWidth, i.naturalHeight)), c = document.createElement('canvas'); c.width = Math.round(i.naturalWidth * s); c.height = Math.round(i.naturalHeight * s);
            c.getContext('2d').drawImage(i, 0, 0, c.width, c.height); pics[k] = { el: c, w: c.width, h: c.height }; box.classList.add('has'); later();
          }).catch(function () { err.textContent = 'I couldn’t open that one. Try a JPG or a PNG.'; }).then(function () { URL.revokeObjectURL(url); pick.value = ''; });
        });
        drop.addEventListener('click', function () { pics[k] = null; box.classList.remove('has'); ['x', 'y', 'z'].forEach(function (n) { var f = field(k + n); f.value = f.defaultValue; }); later(); pick.focus(); });
      });

      // ----- saving -----
      function fileName() { var n = [val('a'), val('b')].filter(Boolean).join(' vs ') || val('title') || 'fight'; return 'poster-' + (n.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'fight') + '.jpg'; }
      function blob() { draw(); return new Promise(function (ok, no) { cv.toBlob(function (b) { if (b) ok(b); else no(new Error('no picture')); }, 'image/jpeg', .92); }); }
      function count() { var now = Date.now(); if (now - counted < 20000) return; counted = now; try { fetch('/api/tools/made', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ tool: 'poster' }), keepalive: true }).catch(function () {}); } catch (e) {} }
      save.addEventListener('click', function () {
        blob().then(function (b) { var u = URL.createObjectURL(b), l = document.createElement('a'); l.href = u; l.download = fileName(); document.body.appendChild(l); l.click(); l.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 60000); say.textContent = 'Saved. Look in your downloads or your photos.'; count(); })
          .catch(function () { say.textContent = 'That didn’t work. Press and hold the poster to save it instead.'; });
      });
      if (navigator.canShare && window.File) {
        try { if (navigator.canShare({ files: [new File([new Blob(['x'], { type: 'image/jpeg' })], 'x.jpg', { type: 'image/jpeg' })] })) share.hidden = false; } catch (e) {}
        share.addEventListener('click', function () {
          blob().then(function (b) { return navigator.share({ files: [new File([b], fileName(), { type: 'image/jpeg' })] }); }).then(function () { say.textContent = 'Sent.'; count(); }).catch(function (e) { if (!e || e.name !== 'AbortError') say.textContent = 'Sharing didn’t work here. Use Save instead.'; });
        });
      }

      // ----- the count, once there is one worth showing -----
      var made = document.querySelectorAll('[data-made]');
      if (made.length) fetch('/api/tools/count').then(function (r) { return r.ok ? r.json() : null; }).then(function (d) { if (!d) return; made.forEach(function (m) { var n = d[m.dataset.made]; if (n >= +m.dataset.from) { m.querySelector('b').textContent = n.toLocaleString('en-US'); m.hidden = false; } }); }).catch(function () {});

      // ----- start: draw at once with what's there, then again when the typefaces and the paint have arrived -----
      draw();
      function all() { return 'HAMBURGEFONSTIV ' + ['title', 'a', 'b', 'when', 'where'].map(txt).join(' '); }
      Promise.all([document.fonts.load('900 100px Archivo', all()), document.fonts.load('900 100px "Archivo Tight"', all())]).catch(function () {}).then(function () {
        x.font = '900 100px Archivo, sans-serif'; var n = x.measureText('HAMBURGEFONSTIV').width; x.font = '900 100px "Archivo Tight", Archivo, sans-serif'; tight = x.measureText('HAMBURGEFONSTIV').width < n * .93; draw();
      });
      // The brush lettering and its paint (about 250 KB) belong to the Brush look only. They wait until the page has loaded, or until somebody picks Brush,
      // so on a slow phone they don't hold up the photo at the top (Google's phone test, Dec 28, 2026: that photo came 1.7 s late).
      var brushed = false;
      function brushUp() {
        if (brushed) return; brushed = true;
        document.fonts.load('100px Brush', all()).catch(function () {}).then(later);
        image('/assets/img/dalat/paint-ink.webp').then(function (i) { paint.ink = i; later(); }).catch(function () {});
        image('/assets/img/dalat/paint-red.webp').then(function (i) { paint.red = i; later(); }).catch(function () {});
      }
      if (val('look') === 'paper' || document.readyState === 'complete') brushUp(); else addEventListener('load', brushUp);
      form.addEventListener('change', function () { if (val('look') === 'paper') brushUp(); });
      if (document.fonts.addEventListener) document.fonts.addEventListener('loadingdone', later);
    })();
