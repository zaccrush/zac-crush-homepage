    // A 1080 x 1920 picture for Stories, drawn on the person's own phone after they sign up. Same paint and colours as the event poster; nothing is sent anywhere.
    var DYE = { white: ['#fff', '#c3cedb'], blue: ['#1249c6', '#0b318c'], purple: ['#5b2a86', '#3f1b60'], brown: ['#6b3a1e', '#482410'], black: ['#16181d', '#454b57'] };
    function poster(o) {
      function img(src) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = src; }); }
      var TITLE = 'DA LAT SUPERFIGHTS', PLACE = 'Jiu-Jitsu Ocean Club, Lâm Đồng', LINK = 'zaccrush.com/register', say = [o.name, o.text, o.ask, o.date, TITLE, o.vs ? o.vs.name + 'vs' : ''].join(' ');
      return Promise.all([img('/assets/img/dalat/paint-ink.webp'), img('/assets/img/dalat/paint-red.webp'), document.fonts.load('100px Brush', say), document.fonts.load('900 48px Archivo', PLACE + LINK)]).then(function (got) {
        var c = document.createElement('canvas'), x = c.getContext('2d'), INK = '#0a1f3a', SUN = '#ffd100', RED = '#d2142c', i, a, b;
        c.width = 1080; c.height = 1920; x.lineJoin = 'round'; x.textBaseline = 'middle';
        function turn(cx, cy, deg, draw) { x.save(); x.translate(cx, cy); x.rotate(deg * Math.PI / 180); draw(); x.restore(); }
        function brush(size) { x.font = size + 'px Brush, Archivo, sans-serif'; }
        function fit(text, size, wide) { brush(size); while (size > 30 && x.measureText(text).width > wide) brush(size -= 2); return size; }
        function ink(text, px, py, colour, fat) { x.fillStyle = x.strokeStyle = colour; x.lineWidth = fat; x.strokeText(text, px, py); x.fillText(text, px, py); }
        function shape(points, colour, line) { x.beginPath(); points.forEach(function (p, n) { x[n ? 'lineTo' : 'moveTo'](p[0], p[1]); }); x.closePath(); x.fillStyle = colour; x.fill(); if (line) { x.strokeStyle = INK; x.lineWidth = line; x.stroke(); } }
        // sunburst
        x.fillStyle = SUN; x.fillRect(0, 0, 1080, 1920); x.fillStyle = '#ffbf00';
        for (i = 0; i < 22; i++) { a = 2 * Math.PI * (i + .25) / 22; b = a + Math.PI / 22; x.beginPath(); x.moveTo(540, 860); x.lineTo(540 + 2200 * Math.cos(a), 860 + 2200 * Math.sin(a)); x.lineTo(540 + 2200 * Math.cos(b), 860 + 2200 * Math.sin(b)); x.fill(); }
        x.textAlign = 'center'; turn(540, 248, -2, function () { fit(TITLE, 122, 960); ink(TITLE, 0, 0, INK, 4); }); // Stories puts its own bar over the first 170 px or so
        // a name on tape, stuck to that person's belt
        function belt(cy, who, size) {
          var d = DYE[who.belt], h = 96, k = 2.7;
          turn(540, cy, -3, function () {
            if (d) {
              x.fillStyle = INK; x.fillRect(-700, -h / 2 - 6, 1400, h + 12); x.fillStyle = d[0]; x.fillRect(-700, -h / 2, 1400, h);
              x.fillStyle = d[1]; for (var n = 1; n < 5; n++) x.fillRect(-700, -h / 2 + n * h / 5 - 1.5, 1400, 3);
              var at = function (list) { return list.map(function (p) { return [375 + (p[0] - 50) * k, (p[1] - 23) * k]; }); };
              shape(at([[36, 30], [8, 84], [28, 90], [54, 38]]), d[0], 6); shape(at([[64, 30], [92, 84], [72, 90], [46, 38]]), d[0], 6);
              shape(at([[77.4, 55.9], [85.8, 72.1], [66.3, 78.6], [58.5, 63]]), who.belt === 'black' ? RED : '#16181d', 0); shape(at([[26, 6], [74, 6], [67, 40], [33, 40]]), d[0], 6);
            }
            size = fit(who.name, size, 620); var w = x.measureText(who.name).width / 2 + 44, t = size * .72, edge = [], y, z = Math.round(t * 2 / 12);
            for (y = 0; y <= z; y++) edge.push([w + (y % 2 ? 12 : 0), -t + y * 2 * t / z]); for (y = z; y >= 0; y--) edge.push([-w - (y % 2 ? 0 : 12), -t + y * 2 * t / z]);
            x.save(); x.translate(d ? -150 : 0, 0); x.rotate(.035); shape(edge, '#fff', 0); x.save(); x.clip(); x.fillStyle = '#dfe6ed'; for (y = -t; y < t; y += 16) x.fillRect(-w - 20, y, 2 * w + 40, 2); x.restore(); brush(size); ink(who.name, 0, size * .05, INK, 3); x.restore();
          });
        }
        belt(o.vs ? 432 : 468, o, o.vs ? 124 : 150);
        if (o.vs) { belt(716, o.vs, 124); brush(150); turn(200, 580, -8, function () { ink('vs', 0, 0, RED, 6); }); }
        // what they said, as big as it fits. Every sentence starts on a new line without its full stop, which looks like a comma in this brush.
        // Vietnamese needs more room between lines for its marks, and no line should end up with one word on it.
        var top = o.vs ? 868 : 668, room = 1352 - top, size = 136, air = o.lang === 'vi' ? 1.17 : 1.05, lines, told = o.text.replace(/([.!?])\s+/g, '$1\n').split('\n').map(function (l) { return l.replace(/([^.])\.$/, '$1'); });
        function wrap(one, wide) { var out = [], line = ''; one.split(' ').forEach(function (word) { var next = line ? line + ' ' + word : word; if (line && x.measureText(next).width > wide) { out.push(line); line = word; } else line = next; }); out.push(line); return out; }
        function even(one) { var best = wrap(one, 950), n = best.length, wide = 950, next; while (n > 1 && wide > 260 && (next = wrap(one, wide -= 20)).length === n) best = next; return best; }
        do { brush(size -= 4); lines = [].concat.apply([], told.map(function (one) { return wrap(one, 950); })); } while (size > 44 && (lines.length * size * air > room || lines.some(function (l) { return x.measureText(l).width > 960; })));
        lines = [].concat.apply([], told.map(even));
        x.textAlign = 'left'; lines.forEach(function (l, n) { ink(l, 66, top + (room - lines.length * size * air) / 2 + (n + .5) * size * air, INK, size > 80 ? 4 : 2.5); });
        x.textAlign = 'center'; turn(540, 1444, -2, function () { x.drawImage(got[1], -520, -82, 1040, 160); fit(o.ask, 112, 860); ink(o.ask, 0, 0, '#fff', 4); });
        x.drawImage(got[0], -60, 1532, 1200, 190); x.fillStyle = INK; x.fillRect(0, 1632, 1080, 288);
        fit(o.date, 150, 900); ink(o.date, 540, 1668, SUN, 5); a = Math.max(0, x.measureText(o.date).actualBoundingBoxDescent - 58 || 0); // the tail of the y in “Bảy” needs room
        x.fillStyle = '#fff'; x.font = '700 40px Archivo, sans-serif'; x.fillText(PLACE, 540, 1766 + a); x.fillStyle = SUN; x.font = '900 48px Archivo, sans-serif'; x.fillText(LINK, 540, 1826 + a * .8);
        return new Promise(function (ok, no) { c.toBlob(function (blob) { if (blob) ok(blob); else no(new Error('no picture')); }, 'image/jpeg', .92); });
      });
    }
