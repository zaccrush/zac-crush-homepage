    // Da Lat Superfights: the challenge form, the live card and the wall. _build/dalat.py puts dalat-words.mjs (W) and dalat-say.mjs (says, deal, whom…) above this.
    // Everything people typed is only ever written as text, never as HTML.
    var s = document.getElementById('join'), f = s.querySelector('form'), v = f.elements, done = s.querySelector('.joined'), wall = document.getElementById('wall'), go = f.querySelector('[type=submit]'), oops = f.querySelector('.oops'), slot = f.querySelector('.slot');
    var lang = 'en', data = null, taking = null, going = false, all = false, fresh = '', last = null, closed = Date.now() > Date.parse(s.dataset.closes), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    function $(q, n) { return (n || document).querySelector(q); }
    function each(q, n, fn) { Array.prototype.forEach.call((n || document).querySelectorAll(q), fn); }
    function el(t, x, c) { var n = document.createElement(t); if (x) n.textContent = x; if (c) n.className = c; return n; }
    function t(k, vars) { return ui(k, lang, vars); }
    function keep(k, val) { try { if (val === undefined) return localStorage.getItem(k); localStorage.setItem(k, val); } catch (e) {} return null; }
    function svg(id) { var n = document.createElementNS('http://www.w3.org/2000/svg', 'svg'), u = document.createElementNS('http://www.w3.org/2000/svg', 'use'); u.setAttribute('href', '#' + id); n.setAttribute('viewBox', id === 'knot' ? '0 0 100 92' : '0 0 120 62'); n.setAttribute('aria-hidden', 'true'); n.append(u); return n; }

    // ---------- the choices ----------
    function option(type, name, value) {
      var l = el('label', '', 'opt'), i = el('input'); i.type = type; i.name = name; i.value = value; l.append(i);
      if ((name === 'belt' || name === 'want') && value !== 'any') { l.classList.add('b-' + value); l.append(svg('tied')); }
      l.append(el('span')); return l;
    }
    function options(name, type, values) { $('[data-opts="' + name + '"]', f).replaceChildren.apply($('[data-opts="' + name + '"]', f), values.map(function (x) { return option(type, name, x); })); }
    options('belt', 'radio', BELTS.concat('none')); options('want', 'checkbox', ['any'].concat(BELTS)); options('twist', 'checkbox', Object.keys(WORDS.twists));
    function picked(name) { return Array.prototype.filter.call(f.querySelectorAll('input[name="' + name + '"]'), function (i) { return i.checked; }).map(function (i) { return i.value; }); }
    function check(name, values) { each('input[name="' + name + '"]', f, function (i) { i.checked = values.indexOf(i.value) >= 0; }); }
    check('want', ['any']);
    function mode() { return taking ? 'take' : v.kind.value; }
    function leave() { taking = null; $('[data-opts=pick]', f).replaceChildren(); }
    function typed() {
      var m = mode(), p = { kind: m === 'take' ? 'compete' : m, name: v.name.value.trim(), gym: v.gym.value.trim(), lang: lang, website: v.website.value };
      if (m !== 'watch') { p.weight = v.weight.value.trim(); p.phone = v.phone.value.trim(); }
      if (m === 'compete' || m === 'take') p.belt = picked('belt')[0] || '';
      if (m === 'take') { p.takes = taking.id; p.pick = picked('pick')[0] || ''; }
      if (m === 'compete') { p.want = picked('want').filter(function (x) { return x !== 'any'; }); p.twist = picked('twist')[0] || ''; p.women = v.women.checked; if (p.twist === 'own') p.own = v.own.value.trim(); }
      return p;
    }

    // ---------- a card ----------
    function tape(name) { var b = el('b', name, 'nametape'); if (name.length > 15) b.style.fontSize = Math.max(17, Math.round(33 * 15 / name.length)) + 'px'; return b; }
    function tie(p) { var d = el('div', '', 'tie b-' + (p.belt || 'none')); d.append(el('i', '', 'sash'), svg('knot'), tape(p.name)); return d; }
    function facts(p) { return el('p', [p.belt ? cap(beltName(p.belt, lang)) : '', p.weight ? p.weight + ' kg' : '', p.gym].filter(Boolean).join(', '), 'facts-line'); }
    function card(p, live) {
      var a = el('article', '', 'dare' + (p.on ? ' matched' : '') + (p.id && p.id === fresh ? ' new' : '')), line; if (p.id) a.id = 'c-' + p.id;
      a.append(tie(p), facts(p));
      if (p.on) { a.append(el('b', t('vs'), 'vs'), tie(p.on), facts(p.on)); }
      a.append(el('p', p.own ? '“' + p.own + '”' : says(p, lang), 'say'));
      if (p.own) a.append(el('p', says(p, lang), 'also'));
      if (p.ownSoon) a.append(el('p', t('ownSoon'), 'also'));
      if (p.on && (line = deal(p, p.on, lang))) a.append(el('p', line, 'deal'));
      if (!live && p.ups && p.ups.length) { line = el('p', '', 'also'); line.append(el('b', t('ups')), ' ' + p.ups.map(function (u) { var k = pickName(p.twist, u.pick, lang); return u.name + (k ? ' (' + k + ')' : ''); }).join(', ')); a.append(line); }
      if (live) return a;
      var acts = el('div', '', 'acts'), vote = el('button', '', 'btn vote'), send = el('button', t(p.on ? 'send' : 'dare'), 'plain-btn'), take;
      if (!p.on && !closed) { take = el('button', t('take'), 'btn primary'); take.type = 'button'; take.setAttribute('aria-label', t('take') + ': ' + p.name); take.addEventListener('click', function () { accept(p); }); acts.append(take); }
      vote.type = send.type = 'button'; vote.append(el('span', t('vote'))); if (p.votes) vote.append(' ', el('b', String(p.votes))); vote.setAttribute('aria-pressed', voted(p.id)); vote.disabled = closed;
      vote.addEventListener('click', function () { cast(p); }); send.addEventListener('click', function () { pass(p.on ? p.name + ' ' + t('vs') + ' ' + p.on.name + '. ' + t('posterCome') : p.name + ': “' + (p.own || says(p, lang)) + '” ' + t('sendW'), '#c-' + p.id, send); });
      acts.append(vote, send); a.append(acts); return a;
    }

    // ---------- the wall ----------
    function people(list) { return list.map(function (p) {
      var li = el('li'); li.append(tape(p.young ? t('young') : p.name), el('span', [p.gym, p.belt ? beltName(p.belt, lang) : '', p.watch ? t('watching') : ''].filter(Boolean).join(', ')));
      return li;
    }); }
    function fillIn(q, nodes) { var n = $(q, wall); n.replaceChildren.apply(n, nodes); n.closest('[data-part]').hidden = !nodes.length; }
    function draw() {
      var d = data, FIRST = 12, best = function (a, b) { return (b.id === fresh) - (a.id === fresh) || b.votes - a.votes || b.n - a.n; };
      if (!d) return;
      d.shots.forEach(function (p, i) { p.n = i; });
      var on = d.shots.filter(function (p) { return p.on; }).sort(best), open = d.shots.filter(function (p) { return !p.on; }).sort(best), more = $('[data-all]', wall), wait = $('.waiting', s);
      fillIn('.on-list', on.map(function (p) { return card(p); })); fillIn('.open-list', (all ? open : open.slice(0, FIRST)).map(function (p) { return card(p); })); fillIn('.tapes', people(d.tapes.slice().reverse()));
      $('[data-part=open]', wall).hidden = false; $('.empty', wall).hidden = !!open.length; $('.empty', wall).textContent = closed ? t('over') : t('empty');
      more.hidden = all || open.length <= FIRST; more.textContent = t('all', { n: open.length });
      $('.tally', wall).textContent = [d.compete ? t('nCompete', { n: d.compete }) : '', d.watch ? t('nWatch', { n: d.watch }) : '', d.gyms ? t(d.gyms === 1 ? 'nGym1' : 'nGym', { n: d.gyms }) : ''].filter(Boolean).join(', ');
      wait.hidden = !open.length || closed; $('a', wait).textContent = t(open.length === 1 ? 'see1' : 'see', { n: open.length });
    }
    function load() {
      fetch('/api/dalat', { cache: 'no-store' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { if (going || fresh) return; data = d; draw(); jump(); })
        .catch(function () { if (!data) { $('[data-part=open]', wall).hidden = false; $('.empty', wall).textContent = t('down'); } });
    }
    // A link to one challenge: /da-lat-superfights/#c-4k7m2x9q
    function jump() {
      var id = location.hash.slice(1), n = /^c-[0-9a-z]{8}$/.test(id) && document.getElementById(id);
      if (!n && /^c-/.test(id) && data && !all) { all = true; draw(); n = document.getElementById(id); }
      if (n) { n.classList.add('hey'); n.scrollIntoView({ block: 'center' }); }
    }
    addEventListener('hashchange', jump);

    // ---------- "I'd watch this" ----------
    function mineVotes() { try { return JSON.parse(keep('dl-votes')) || []; } catch (e) { return []; } }
    function voted(id) { return mineVotes().indexOf(id) >= 0; }
    function voter() { var k = keep('dl-voter'); if (!/^[0-9a-z]{16}$/.test(k || '')) { k = Array.prototype.map.call(crypto.getRandomValues(new Uint8Array(16)), function (b) { return (b % 36).toString(36); }).join(''); keep('dl-voter', k); } return k; }
    function cast(p) {
      var yes = !voted(p.id), list = mineVotes().filter(function (x) { return x !== p.id; }), b, n; if (yes) list.push(p.id); keep('dl-votes', JSON.stringify(list));
      p.votes = Math.max(0, p.votes + (yes ? 1 : -1)); n = document.getElementById('c-' + p.id); b = n && $('.vote', n);
      function show() { if (!b) return; b.setAttribute('aria-pressed', yes); b.replaceChildren(el('span', t('vote'))); if (p.votes) b.append(' ', el('b', String(p.votes))); }
      show();
      fetch('/api/dalat/vote', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ id: p.id, voter: voter(), yes: yes }) }).then(function (r) { return r.ok ? r.json() : null; }).then(function (a) { if (a) { p.votes = a.votes; show(); } }).catch(function () {});
    }

    // ---------- the form ----------
    function live() {
      var p = typed(), m = mode(), c; p.name = p.name || t('you'); if (m !== 'compete' && m !== 'take') return;
      if (m === 'take') { c = Object.assign({}, taking, { on: p }); } else c = p.own ? p : Object.assign({}, p, { own: '' });
      slot.replaceChildren(card(c, true));
    }
    function set() {
      var m = mode(); f.dataset.mode = m;
      each('[data-on]', f, function (n) { n.hidden = n.dataset.on.split(' ').indexOf(m) < 0; });
      each('[data-t-kid]', f, function (n) { n.textContent = t(m === 'kid' ? n.dataset.tKid : n.dataset.t); });
      $('.own', f).hidden = picked('twist')[0] !== 'own';
      each('input[name=belt]', f, function (i) { i.disabled = !!taking && !canTake(taking.want, i.value); if (i.disabled) i.checked = false; });
      go.textContent = t(going ? 'busy' : { compete: 'goCompete', take: 'goTake', kid: 'goKid', watch: 'goWatch' }[m]);
      $('.note', f).textContent = t({ compete: 'noteCompete', take: 'noteCompete', kid: 'noteKid', watch: 'noteWatch' }[m]);
      if (taking) { $('.banner b', f).textContent = t('taking', { name: taking.name }); $('.banner p', f).textContent = (taking.own ? '“' + taking.own + '” ' : '') + says(taking, lang); $('.picking legend', f).textContent = t(taking.twist === 'start' ? 'pickStart' : 'pickSub', { name: taking.name }); $('.picking', f).hidden = !WORDS.picks[taking.twist]; }
      live(); $('.said', f).textContent = m === 'compete' || m === 'take' ? $('.say', slot).textContent + ' ' + ($('.deal', slot) || { textContent: '' }).textContent : '';
    }
    function words() {
      s.lang = wall.lang = lang; each('[data-lang]', s, function (b) { b.setAttribute('aria-pressed', b.dataset.lang === lang); });
      [s, wall].forEach(function (box) { each('[data-t]', box, function (n) { n.textContent = t(n.dataset.t); }); each('[data-tp]', box, function (n) { n.placeholder = t(n.dataset.tp); }); });
      $('.langs', s).setAttribute('aria-label', t('lang')); if (closed) $('.lede', s).textContent = t('over');
      each('.opt', f, function (l) { var i = $('input', l), n = i.name; if (n === 'kind') return; $('span', l).textContent = n === 'twist' ? WORDS.twists[i.value].chip[lang] : n === 'pick' ? pickName(taking && taking.twist, i.value, lang) : i.value === 'any' ? t('any') : word('belts', i.value, lang); });
      each('.err[data-code]', f, function (n) { n.textContent = word('err', n.dataset.code, lang); }); if (oops.dataset.code && !oops.hidden) oops.textContent = word('err', oops.dataset.code, lang);
      set(); draw(); if (last) finish(last);
    }
    function see(n) { n.scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' }); }
    function accept(p) {
      taking = p; if (WORDS.picks[p.twist]) options('pick', 'radio', Object.keys(WORDS.picks[p.twist])); else $('[data-opts=pick]', f).replaceChildren();
      last = null; done.hidden = true; f.hidden = false; each('.err', f, clear); words(); see(f); $('.banner', f).focus({ preventScroll: true });
    }
    function clear(e) { e.textContent = ''; delete e.dataset.code; var i = document.getElementById(e.id.slice(0, -2)); if (i) i.removeAttribute('aria-invalid'); }
    function wrong(field, code) {
      var e = field && document.getElementById('jn-' + field + '-e'), i = document.getElementById('jn-' + field);
      if (!e) { oops.dataset.code = code; oops.textContent = word('err', code, lang) || word('err', 'again', lang); oops.hidden = false; return; }
      e.dataset.code = code; e.textContent = word('err', code, lang); if (i) i.setAttribute('aria-invalid', 'true');
    }
    function toFirst() { var e = Array.prototype.filter.call(f.querySelectorAll('.err'), function (n) { return n.textContent; })[0], i; if (!e) return; i = document.getElementById(e.id.slice(0, -2)) || $('input:not(:disabled)', e.closest('fieldset')); i.focus({ preventScroll: true }); (i.closest('fieldset') || i.parentNode).scrollIntoView({ block: 'center', behavior: calm ? 'auto' : 'smooth' }); }

    f.addEventListener('change', function (e) {
      var i = e.target;
      // Typing is handled below. Leaving a field must not redraw anything: Safari drops a tap on a button whose words change while the finger is down.
      if (i.type !== 'radio' && i.type !== 'checkbox') return;
      if (i.name === 'want') { var w = picked('want'); if (i.value === 'any' || !w.length || w.filter(function (x) { return x !== 'any'; }).length === BELTS.length) check('want', ['any']); else check('want', w.filter(function (x) { return x !== 'any'; })); }
      if (i.name === 'twist') { check('twist', i.checked ? [i.value] : []); if (i.value === 'own' && i.checked) { set(); v.own.focus(); } }
      var e2 = document.getElementById('jn-' + i.name + '-e'); if (e2) clear(e2); oops.hidden = true; set();
    });
    f.addEventListener('input', function (e) { if (e.target.type === 'radio' || e.target.type === 'checkbox') return; var n = document.getElementById(e.target.id + '-e'); if (n) clear(n); oops.hidden = true; live(); });
    $('.dice', f).addEventListener('click', function () {
      var keys = Object.keys(WORDS.twists).filter(function (k) { return k !== 'own' && k !== picked('twist')[0]; }), any = function (list) { return list[Math.floor(Math.random() * list.length)]; }, a = Math.floor(Math.random() * 5), b = Math.min(4, a + Math.floor(Math.random() * 3));
      check('twist', [any(keys)]); check('want', Math.random() < .25 ? ['any'] : BELTS.slice(a, b + 1)); if (!picked('belt').length) check('belt', [any(BELTS)]);
      clear(document.getElementById('jn-belt-e')); set(); var c = slot.firstChild; if (c && !calm) c.classList.add('new');
    });
    $('.banner button', f).addEventListener('click', function () { leave(); words(); see(f); $('input[name=kind]:checked', f).focus({ preventScroll: true }); });
    each('[data-lang]', s, function (b) { b.addEventListener('click', function () { lang = b.dataset.lang; keep('dl-lang', lang); words(); }); });

    f.addEventListener('submit', function (e) {
      e.preventDefault(); if (going) return;
      var p = typed(), m = mode(); each('.err', f, clear); oops.hidden = true;
      if ('belt' in p && !p.belt) wrong('belt', 'belt');
      if (m === 'take' && WORDS.picks[taking.twist] && !p.pick) wrong('pick', 'pick');
      if (p.twist === 'own' && p.own.length < 4) wrong('own', 'own');
      if (p.name.length < 2) wrong('name', 'name');
      if (m === 'compete' || m === 'take' || p.weight) { var kg = parseFloat((p.weight || '').replace(',', '.')); if (!(kg >= 10 && kg <= 250)) wrong('weight', 'weight'); }
      if (m !== 'watch' && p.phone.replace(/\D/g, '').length < 8) wrong('phone', 'phone');
      if (f.querySelector('.err[data-code]')) { toFirst(); return; }
      going = true; go.setAttribute('aria-disabled', 'true'); go.textContent = t('busy');
      fetch('/api/dalat/join', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(p) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (a) { if (!r.ok) throw a; return a; }); })
        .then(function (a) { going = false; data = a; fresh = a.id || ''; last = { p: p, mode: m, id: a.id, shot: taking }; leave(); draw(); f.hidden = true; finish(last); done.focus({ preventScroll: true }); see(s); })
        .catch(function (a) { going = false; wrong(a && a.field, a && a.code || 'net'); if (a && a.code === 'gone') { leave(); load(); } set(); toFirst(); })
        .then(function () { going = false; go.removeAttribute('aria-disabled'); set(); });
    });

    // ---------- afterwards: your poster ----------
    function finish(x) {
      var p = x.p, m = x.mode, key = { compete: 'doneCompete', take: 'doneTake', kid: 'doneKid', watch: 'doneWatch' }[m], fights = m === 'compete' || m === 'take', pic = $('.mine', done), share = $('[data-share]', done), save = $('[data-save]', done);
      done.hidden = false; $('h3', done).textContent = t(key, { name: p.name }); $('.then', done).textContent = t(key + 'S'); $('.wait', done).hidden = p.twist !== 'own';
      pic.hidden = !fights; save.hidden = true; share.hidden = false; share.textContent = t(fights ? 'share' : 'tell');
      var text = fights ? m === 'take' ? mine(p.belt, lang) + ' ' + t('posterTake', { M: x.shot.name }) + ' ' + deal(x.shot, p, lang) : p.own || says(p, lang) : t('lede'), hash = m === 'compete' ? '#c-' + x.id : m === 'take' ? '#c-' + x.shot.id : '#join', file = null;
      share.onclick = function () {
        var link = location.origin + '/da-lat-superfights/' + hash;
        if (file && navigator.canShare && navigator.canShare({ files: [file] })) navigator.share({ files: [file], text: text + ' ' + link }).catch(function () {}); else pass(text, hash, share);
      };
      if (!fights) return;
      pic.replaceChildren(el('p', t('making')));
      var now = lang; poster({ lang: lang, name: p.name, belt: p.belt, text: text, vs: m === 'take' ? { name: x.shot.name, belt: x.shot.belt } : null, ask: t(m === 'take' ? 'posterCome' : 'posterAsk'), date: t('posterDate') }).then(function (blob) {
        if (now !== lang || last !== x) return;
        file = new File([blob], 'da-lat-superfights.jpg', { type: 'image/jpeg' }); var i = el('img'), u = URL.createObjectURL(blob), r = new FileReader(); i.src = u; i.alt = text; i.width = 1080; i.height = 1920; pic.replaceChildren(i);
        // Browsers inside Zalo and Facebook often ignore the save button. Holding the picture works there, if its address holds the picture itself.
        if (matchMedia('(pointer: coarse)').matches) { r.onload = function () { i.src = r.result; }; r.readAsDataURL(blob); pic.append(el('small', t('hold'))); }
        save.href = u; save.hidden = false; save.textContent = t('save'); if (!(navigator.canShare && navigator.canShare({ files: [file] }))) share.textContent = t('send');
      }).catch(function () { pic.hidden = true; });
    }
    function pass(text, hash, b) {
      var link = location.origin + '/da-lat-superfights/' + hash, was = b.textContent;
      if (navigator.share) navigator.share({ title: 'Da Lat Superfights', text: text, url: link }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(text + ' ' + link).then(function () { b.textContent = t('copied'); setTimeout(function () { b.textContent = was; }, 2600); });
      else prompt(t('send'), link);
    }
    $('[data-more]', done).addEventListener('click', function () { var gym = v.gym.value; f.reset(); v.gym.value = gym; check('want', ['any']); last = null; fresh = ''; done.hidden = true; f.hidden = false; words(); see(f); v.name.focus({ preventScroll: true }); });
    $('[data-all]', wall).addEventListener('click', function () { all = true; draw(); });

    $('.nojs', s).hidden = true; f.hidden = closed;
    lang = keep('dl-lang') || (/^vi\b/i.test(navigator.language || '') ? 'vi' : 'en'); if (lang !== 'vi') lang = 'en';
    words(); load();
