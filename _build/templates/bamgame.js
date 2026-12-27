    // Bam Bam's corner: catch the coconuts for 30 seconds, then say something to him. Nothing runs until someone presses play.
    (function () {
      var root = document.getElementById('bam-corner'); if (!root) return;
      var $ = function (id) { return document.getElementById(id); }, c = $('bam-canvas'), g = c.getContext('2d'), W = 720, H = 820, over = $('bam-over'), big = $('bam-big'), line = $('bam-line'), go = $('bam-go'), status = $('bam-status');
      var man = new Image(), on = false, x = W / 2, to = W / 2, keys = 0, things = [], pops = [], score = 0, left = 30, next = 0, last = 0, shake = 0, caught = 0;
      function keep(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
      var best = +keep('bam-best') || 0;
      man.onload = function () { if (!on) draw(0); }; man.src = '/assets/img/z/vx-f-bam-bam.webp';
      var MW = 172, MH = 250, FLOOR = H - 26;
      function palm(px, lean, h) {
        g.lineCap = 'round'; g.strokeStyle = '#2b0806'; g.lineWidth = 26; g.beginPath(); g.moveTo(px, H); g.quadraticCurveTo(px + lean * .2, H - h * .55, px + lean, H - h); g.stroke();
        g.lineWidth = 13; g.strokeStyle = '#3d0c08';
        for (var i = 0; i < 7; i++) { var a = -3.0 + i * .48; g.beginPath(); g.moveTo(px + lean, H - h); g.quadraticCurveTo(px + lean + Math.cos(a) * 95, H - h + Math.sin(a) * 100 - 14, px + lean + Math.cos(a) * 185, H - h + Math.sin(a) * 72 + 66); g.stroke(); }
      }
      function nut(o) {
        g.save(); g.translate(o.x, o.y); g.rotate(o.a);
        if (o.k === 'mush') {
          g.fillStyle = '#f3e2cf'; g.beginPath(); g.roundRect(-11, -2, 22, 32, 9); g.fill();
          g.fillStyle = '#e01b14'; g.beginPath(); g.ellipse(0, 0, 33, 27, 0, Math.PI, 0); g.closePath(); g.fill();
          g.fillStyle = '#fff'; [[-15, -9, 5], [3, -17, 6], [17, -7, 4]].forEach(function (d) { g.beginPath(); g.arc(d[0], d[1], d[2], 0, 7); g.fill(); });
        } else {
          var gold = o.k === 'gold'; if (gold) { g.shadowColor = '#ffd36b'; g.shadowBlur = 26; }
          g.fillStyle = gold ? '#f0c869' : '#8a5a2b'; g.beginPath(); g.ellipse(0, 0, 29, 32, 0, 0, 7); g.fill(); g.shadowBlur = 0;
          g.strokeStyle = gold ? '#fff3c4' : '#b98146'; g.lineWidth = 4; g.beginPath(); g.arc(-4, -3, 20, 3.5, 4.9); g.stroke();
          g.fillStyle = gold ? '#8a5a18' : '#3a1f0a'; [[-7, 8], [7, 8], [0, 18]].forEach(function (d) { g.beginPath(); g.arc(d[0], d[1], 4, 0, 7); g.fill(); });
        }
        g.restore();
      }
      function draw(t) {
        g.setTransform(c.width / W, 0, 0, c.height / H, 0, 0); g.save(); if (shake > 0) g.translate(Math.sin(t / 18) * shake, 0);
        var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, '#1c0505'); sky.addColorStop(.6, '#8d1510'); sky.addColorStop(1, '#e8542a'); g.fillStyle = sky; g.fillRect(-20, 0, W + 40, H);
        g.fillStyle = '#f6c56a'; g.beginPath(); g.arc(W * .5, H * .63, 118, 0, 7); g.fill();
        g.fillStyle = '#4a0907'; g.beginPath(); g.moveTo(-20, H * .74); g.quadraticCurveTo(W * .25, H * .62, W * .5, H * .72); g.quadraticCurveTo(W * .78, H * .63, W + 20, H * .73); g.lineTo(W + 20, H); g.lineTo(-20, H); g.fill();
        palm(48, 72, 640); palm(W - 40, -84, 560);
        g.fillStyle = '#1c0505'; g.fillRect(-20, FLOOR, W + 40, H);
        if (man.complete && man.naturalWidth) g.drawImage(man, x - MW / 2, FLOOR - MH + 4, MW, MH);
        things.forEach(nut); g.restore();
        g.textAlign = 'center'; g.font = 'italic 900 40px Archivo, sans-serif';
        pops.forEach(function (p) { g.globalAlpha = Math.max(0, 1 - p.t / 800); g.fillStyle = p.bad ? '#fff' : '#ffe9a6'; g.fillText(p.s, p.x, p.y - p.t * .09); }); g.globalAlpha = 1;
        if (on) {
          g.font = 'italic 900 64px Archivo, sans-serif'; g.fillStyle = '#fff'; g.textAlign = 'left'; g.fillText(score, 26, 72);
          g.textAlign = 'right'; g.fillStyle = left < 6 ? '#ffe9a6' : '#fff'; g.fillText(Math.ceil(left), W - 26, 72);
        }
      }
      function step(t) {
        if (!on) return; var dt = Math.min(40, last ? t - last : 16); last = t; left -= dt / 1000; shake = Math.max(0, shake - dt * .04);
        if (keys) to = Math.max(60, Math.min(W - 60, x + keys * 130));
        x += (to - x) * Math.min(1, dt * .016);
        var hard = 1 - left / 30; next -= dt;
        if (next <= 0 && left > 1.2) { next = 620 - hard * 330; var r = Math.random(); things.push({ x: 50 + Math.random() * (W - 100), y: -40, v: .27 + hard * .27 + Math.random() * .1, a: Math.random() * 6, w: (Math.random() - .5) * .006, k: r < .2 + hard * .08 ? 'mush' : r > .94 ? 'gold' : 'nut' }); }
        things = things.filter(function (o) {
          o.y += o.v * dt; if (o.k !== 'mush') o.a += o.w * dt; else o.a = Math.sin(o.y / 60) * .25;
          if (o.y > FLOOR - MH + 6 && o.y < FLOOR - 70 && Math.abs(o.x - x) < MW * .5 + 12) {
            var n = o.k === 'mush' ? -3 : o.k === 'gold' ? 5 : 1; score = Math.max(0, score + n); if (n > 0) caught++; else shake = 12;
            pops.push({ x: o.x, y: o.y - 20, t: 0, s: n < 0 ? 'No.' : '+' + n, bad: n < 0 }); return false;
          }
          return o.y < H + 50;
        });
        pops = pops.filter(function (p) { p.t += dt; return p.t < 800; });
        draw(t); if (left <= 0) return finish(); requestAnimationFrame(step);
      }
      function finish() {
        on = false; things = []; pops = []; shake = 0; draw(0); var record = score > best; if (record) { best = score; keep('bam-best', best); }
        big.textContent = score + (score === 1 ? ' coconut' : ' coconuts');
        line.textContent = (score < 8 ? 'Bam Bam is being very polite about it.' : score < 20 ? 'Not bad. He’d still make you do it again.' : score < 32 ? 'You could work on the farm.' : 'Are you sure you want to be a fighter? Okay, all right.') + ' ' + (record && score ? 'That’s your best so far.' : 'Your best is ' + best + '.');
        $('bam-rules').hidden = true; go.firstChild.textContent = 'Play again'; over.hidden = false; status.textContent = 'Time. ' + big.textContent + '. ' + line.textContent; go.focus({ preventScroll: true });
      }
      go.addEventListener('click', function () { over.hidden = true; score = caught = 0; left = 30; next = 0; last = 0; x = to = W / 2; keys = 0; things = []; pops = []; on = true; status.textContent = 'Go.'; c.focus({ preventScroll: true }); requestAnimationFrame(step); });
      function aim(e) { var r = c.getBoundingClientRect(); to = Math.max(60, Math.min(W - 60, (e.clientX - r.left) / r.width * W)); }
      c.addEventListener('pointerdown', function (e) { if (on) { aim(e); try { c.setPointerCapture(e.pointerId); } catch (x) {} } }); c.addEventListener('pointermove', function (e) { if (on) aim(e); });
      c.addEventListener('keydown', function (e) { var k = e.key === 'ArrowLeft' ? -1 : e.key === 'ArrowRight' ? 1 : 0; if (k && on) { keys = k; e.preventDefault(); } }); c.addEventListener('keyup', function (e) { if (/^Arrow(Left|Right)$/.test(e.key)) { keys = 0; to = x; } }); c.addEventListener('blur', function () { keys = 0; });
      document.addEventListener('visibilitychange', function () { last = 0; });
      draw(0);

      // ----- messages for him. They wait for Zac's yes, like every comment on the site.
      var key = root.dataset.key, f = root.querySelector('.bam-form'), text = f.elements.text, name = f.elements.name, oops = f.querySelector('.oops'), send = f.querySelector('[type="submit"]'), sent = root.querySelector('.bam-sent'), heard = root.querySelector('.bam-heard');
      name.value = keep('say-name') || '';
      function bad(m, field) { oops.textContent = m; oops.hidden = !m; [text, name].forEach(function (i) { i.toggleAttribute('aria-invalid', !!m && i.name === field); }); if (m && f.elements[field]) f.elements[field].focus(); }
      root.querySelector('.bam-quick').addEventListener('click', function (e) { var b = e.target.closest('[data-cheer]'); if (!b) return; text.value = b.dataset.cheer; bad(''); text.focus(); });
      text.addEventListener('input', function () { bad(''); }); name.addEventListener('input', function () { bad(''); });
      f.addEventListener('submit', function (e) {
        e.preventDefault(); if (send.disabled) return; var t = text.value.trim(); if (t.length < 2) return bad('Write your message first.', 'text');
        send.disabled = true; send.firstChild.textContent = 'Sending'; bad(''); keep('say-name', name.value.trim());
        fetch('/api/say/new', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ kind: 'comment', text: t, name: name.value, day: key, website: f.elements.website.value }) })
          .then(function (r) { return r.json().then(function (d) { if (!r.ok) throw d; }); })
          .then(function () { sent.querySelector('blockquote').textContent = t; text.value = ''; f.hidden = true; sent.hidden = false; sent.focus({ preventScroll: true }); })
          .catch(function (d) { bad(d && d.error || 'That didn’t send. Check your connection and try again. Your words are still here.', d && d.field || 'text'); })
          .then(function () { send.disabled = false; send.firstChild.textContent = 'Send it'; });
      });
      sent.querySelector('button').addEventListener('click', function () { sent.hidden = true; f.hidden = false; text.focus(); });
      function load() {
        fetch('/api/say').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
          var mine = d.says.filter(function (s) { return s.day === key; }).slice(0, 12); if (!mine.length) return;
          heard.querySelector('ol').replaceChildren.apply(heard.querySelector('ol'), mine.map(function (s) {
            var li = document.createElement('li'), p = document.createElement('p'), b = document.createElement('b'); p.textContent = s.text; b.textContent = s.name || 'Someone'; li.append(p, b);
            if (s.reply) { var r = document.createElement('p'); r.className = 'reply'; r.textContent = 'Zac: ' + s.reply; li.append(r); } return li;
          })); heard.hidden = false;
        }).catch(function () {});
      }
      if (window.IntersectionObserver) { var o = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { o.disconnect(); load(); } }, { rootMargin: '600px' }); o.observe(root); } else load();
    })();
