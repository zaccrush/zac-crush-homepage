    // The form is saved for Zac's private page. After that the same words can go on WhatsApp or Zalo too. The words come from data/sponsor_text.py, in the page's language.
    (function () {
      var f = document.querySelector('.sp-form'); if (!f) return;
      var F = __FORM__, FIRST = __FIRST__, e = f.elements, told = f.querySelector('.told'), b = f.querySelector('[type=submit]'), sent = document.querySelector('.sent');
      function picks() { return Array.from(f.querySelectorAll('[name=want]:checked')); }
      function words() {
        var out = [FIRST], w = picks().map(function (x) { return x.parentNode.textContent.trim(); }).join('; ');
        if (w) out.push(F.w.want + ': ' + w);
        ['name', 'biz', 'reach', 'link', 'more'].forEach(function (k) { var v = e[k].value.trim(); if (v) out.push(F.w[k] + ': ' + v); });
        return out.join('\n');
      }
      document.querySelectorAll('[data-pick]').forEach(function (a) { a.addEventListener('click', function () { f.querySelectorAll('[name=want]').forEach(function (x) { x.checked = x.value === a.dataset.pick; }); }); });
      f.addEventListener('input', function (ev) { ev.target.removeAttribute('aria-invalid'); });
      function wrong(x, t) { told.textContent = t; x.setAttribute('aria-invalid', 'true'); x.focus(); }
      var NO = { name: F.noname, reach: F.noreach, link: F.nolink };
      f.addEventListener('submit', function (ev) {
        ev.preventDefault();
        if (e.name.value.trim().length < 2) return wrong(e.name, F.noname);
        if (e.reach.value.trim().length < 5) return wrong(e.reach, F.noreach);
        b.disabled = true; told.textContent = F.sending;
        fetch('/api/story/new', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ about: 'sponsor', lang: document.documentElement.lang, want: picks().map(function (x) { return x.value; }), name: e.name.value, biz: e.biz.value, reach: e.reach.value, link: e.link.value, story: e.more.value, website: e.website.value }) })
          .then(function (r) { return r.json().then(function (d) { if (!r.ok) { var x = new Error(); x.field = d.field; throw x; } return d; }); })
          .then(function (d) {
            var w = words(), note = sent.querySelector('.told');
            sent.querySelector('h3').textContent = (d.test ? F.test : '') + F.got.replace('{n}', e.name.value.trim());
            sent.querySelector('blockquote').textContent = w;
            sent.querySelector('[data-go=wa]').href = '__WA__?text=' + encodeURIComponent(w);
            // Zalo can't be handed a message, so the words are copied and the chat opens.
            sent.querySelector('[data-go=zalo]').addEventListener('click', function () {
              function no() { note.textContent = F.nocopy; }
              if (!navigator.clipboard) return no();
              navigator.clipboard.writeText(w).then(function () { note.textContent = F.copied; }, no);
            });
            f.hidden = true; sent.hidden = false; sent.focus({ preventScroll: true }); sent.scrollIntoView({ block: 'start' });
          })
          .catch(function (x) { b.disabled = false; if (x.field && NO[x.field]) return wrong(e[x.field], NO[x.field]); told.textContent = F.fail; });
      });
    })();
