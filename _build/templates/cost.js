    // The website cost calculator (_build/tools.py). The prices are in the page, from data/tools_data.py; this adds them up as the visitor taps.
    // Nothing is sent anywhere unless they tap WhatsApp themselves. The one thing counted is that the sums were done once, for the number a sponsor is shown.
    (function () {
      var form = document.getElementById('cc-form'), list = document.getElementById('cc-rows'); if (!form || !list) return;
      var rows = [].slice.call(list.children), say = document.getElementById('cc-say'), send = document.getElementById('cc-send'), copy = document.getElementById('cc-copy'), box = document.getElementById('cc-hours');
      var once = +list.dataset.once, month = +list.dataset.month, lo = +list.dataset.lo, hi = +list.dataset.hi, WA = send.href.split('?')[0], counted = false, words = '';
      function usd(n) { return '$' + Math.round(n).toLocaleString('en-US'); }
      function v(n) { return +form.elements[n].value; }
      function sum() {
        var years = v('years'), rate = v('rate'); box.disabled = !rate;
        var hours = rate ? v('hours') : 0, care = v('care') === 1, time = rate * hours, yrs = years + (years > 1 ? ' years' : ' year'), out = [], best = null, me = null, top;
        rows.forEach(function (li) {
          var d = li.dataset, r;
          if (d.first) {
            r = { li: li, name: d.name, total: +d.first + +d.year * (years - 1) + time, how: (d.first === d.year ? yrs + ' of the plan' : years > 1 ? usd(+d.first) + ', then ' + usd(+d.year) + ' a year' : 'The first year') + (time ? ', plus ' + usd(time) + ' of your time' : '') };
            if (!best || r.total < best.total) best = r;
          } else if (d.row === 'zac') me = r = { li: li, name: 'you', total: once + (care ? month * 12 * years : 0), how: care ? usd(once) + ' and ' + years * 12 + ' months of care' : usd(once) + ' once. You host the files' };
          else r = { li: li, name: 'a freelancer', range: true, total: lo };
          out.push(r);
        });
        top = Math.max.apply(0, out.map(function (r) { return r.total; }));
        out.forEach(function (r) {
          var bar = r.li.querySelector('.cc-bar');
          if (r.range) { bar.style.setProperty('--lo', (lo / top * 100).toFixed(1) + '%'); return; }
          r.li.querySelector('[data-total]').textContent = usd(r.total); r.li.querySelector('[data-how]').textContent = r.how; bar.style.setProperty('--w', (r.total / top * 100).toFixed(1) + '%');
        });
        say.textContent = !time ? 'On money alone, ' + best.name + ' is the lowest: ' + usd(best.total) + ' over ' + yrs + '. You build it yourself.'
          : best.total < me.total ? 'With ' + hours + ' hours of your time at ' + usd(rate) + ', ' + best.name + ' is still the lowest: ' + usd(best.total) + ' over ' + yrs + '.'
          : 'With ' + hours + ' hours of your time at ' + usd(rate) + ', building it yourself costs more than handing it over: ' + best.name + ' comes to ' + usd(best.total) + ', mine to ' + usd(me.total) + '.';
        words = 'Hi Zac, I ran your website cost calculator.\nOver ' + yrs + ': ' + out.map(function (r) { return r.name + ' ' + (r.range ? usd(lo) + ' to ' + usd(hi) : usd(r.total)); }).join(', ') + (care ? ' (with care)' : ' (no care)') + '.\n'
          + (time ? 'My time: ' + hours + ' hours at ' + usd(rate) + ' an hour.\n' : '') + 'I’d like to talk about a website for: ';
        send.href = WA + '?text=' + encodeURIComponent(words);
      }
      form.addEventListener('change', function () {
        sum();
        if (!counted) { counted = true; try { fetch('/api/tools/made', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ tool: 'cost' }), keepalive: true }).catch(function () {}); } catch (e) {} }
      });
      form.addEventListener('submit', function (e) { e.preventDefault(); });
      copy.addEventListener('click', function () {
        var done = function () { copy.textContent = 'Copied'; setTimeout(function () { copy.textContent = 'Copy them'; }, 2400); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(words).then(done).catch(function () { say.textContent = words; });
        else say.textContent = words;
      });
      sum();
      var made = document.querySelectorAll('[data-made]');
      if (made.length) fetch('/api/tools/count').then(function (r) { return r.ok ? r.json() : null; }).then(function (d) { if (!d) return; made.forEach(function (m) { var n = d[m.dataset.made]; if (n >= +m.dataset.from) { m.querySelector('b').textContent = n.toLocaleString('en-US'); m.hidden = false; } }); }).catch(function () {});
    })();
