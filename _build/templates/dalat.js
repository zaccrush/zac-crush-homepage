    // Da Lat Superfights: the sign-up form, "call your shot" and the wall. One page per language, and the same script in both.
    // _build/dalat.py puts the words (WORDS, in this page's language) and dalat-say.mjs (says, deal, whom…) above this. Everything people typed is only ever written as text, never as HTML.
    // The form has four modes: compete (the quick sign-up), kid (a parent signs up a child), take (taking somebody's challenge) and call (after signing up: say who you want and how).
    var s = document.getElementById('join'), f = s.querySelector('form'), v = f.elements, done = s.querySelector('.joined'), wall = document.getElementById('wall'), go = f.querySelector('[type=submit]'), oops = f.querySelector('.oops'), slot = f.querySelector('.slot');
    var lang = document.documentElement.lang === 'vi' ? 'vi' : 'en', HOME = '/da-lat-superfights/', closed = Date.now() > Date.parse(s.dataset.closes), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var small = matchMedia('(max-width: 680px)').matches, data = null, taking = null, calling = false, going = false, all = {}, fresh = '', last = null, me = null;
    function $(q, n) { return (n || document).querySelector(q); }
    function each(q, n, fn) { Array.prototype.forEach.call((n || document).querySelectorAll(q), fn); }
    function el(t, x, c) { var n = document.createElement(t); if (x) n.textContent = x; if (c) n.className = c; return n; }
    function t(k, vars) { return ui(k, lang, vars); }
    function keep(k, val) { try { if (val === undefined) return localStorage.getItem(k); if (val === null) localStorage.removeItem(k); else localStorage.setItem(k, val); } catch (e) {} return null; }
    function svg(id) { var n = document.createElementNS('http://www.w3.org/2000/svg', 'svg'), u = document.createElementNS('http://www.w3.org/2000/svg', 'use'); u.setAttribute('href', '#' + id); n.setAttribute('viewBox', id === 'knot' ? '0 0 100 92' : '0 0 120 62'); n.setAttribute('aria-hidden', 'true'); n.append(u); return n; }
    function see(n) { n.scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' }); }

    // ---------- which language: a tap on the switch is remembered ----------
    each('.langs a', null, function (a) { a.addEventListener('click', function () { keep('dl-lang', a.lang); }); });
    if (location.hash === '#en') keep('dl-lang', 'en');

    // ---------- the choices ----------
    function option(type, name, value) {
      var l = el('label', '', 'opt'), i = el('input'); i.type = type; i.name = name; i.value = value; l.append(i);
      if ((name === 'belt' || name === 'want') && value !== 'any') { l.classList.add('b-' + value); l.append(svg('tied')); }
      l.append(el('span', name === 'twist' ? WORDS.twists[value].chip[lang] : name === 'pick' ? pickName(taking.twist, value, lang) : value === 'any' ? t('any') : word('belts', value, lang))); return l;
    }
    function options(name, type, values) { var n = $('[data-opts="' + name + '"]', f); n.replaceChildren.apply(n, values.map(function (x) { return option(type, name, x); })); }
    options('belt', 'radio', BELTS.concat('none')); options('want', 'checkbox', ['any'].concat(BELTS)); options('twist', 'checkbox', Object.keys(WORDS.twists));
    function picked(name) { return Array.prototype.filter.call(f.querySelectorAll('input[name="' + name + '"]'), function (i) { return i.checked; }).map(function (i) { return i.value; }); }
    function check(name, values) { each('input[name="' + name + '"]', f, function (i) { i.checked = values.indexOf(i.value) >= 0; }); }
    check('want', ['any']);
    function mode() { return taking ? 'take' : calling ? 'call' : v.kind.value; }
    function leave() { taking = null; calling = false; $('[data-opts=pick]', f).replaceChildren(); }
    function typed() {
      var m = mode(), p, own;
      if (m === 'call') {
        p = Object.assign({}, me, { want: picked('want').filter(function (x) { return x !== 'any'; }), twist: picked('twist')[0] || '', women: v.women.checked, own: '' });
        if (p.twist === 'own') p.own = v.own.value.trim();
      } else {
        p = { name: v.name.value.trim(), gym: v.gym.value.trim(), weight: v.weight.value.trim(), phone: v.phone.value.trim() };
        if (m !== 'kid') p.belt = picked('belt')[0] || '';
        if (m === 'take') { p.takes = taking.id; p.pick = picked('pick')[0] || ''; }
      }
      p.kind = m === 'kid' ? 'kid' : 'compete'; p.lang = lang; p.website = v.website.value; return p;
    }

    // ---------- this phone remembers who signed up, so taking a challenge or changing yours is one tap ----------
    function known(p) { return (p.name + '|' + p.gym).toLocaleLowerCase('vi'); }
    function remember(p) { me = p; keep('dl-me', p && JSON.stringify(p)); }
    try { me = JSON.parse(keep('dl-me')); } catch (e) {} if (!me || typeof me !== 'object' || !me.name || !me.phone || closed) { me = null; keep('dl-me', null); }
    function onWall(p) { return !!data && [].concat(data.tapes, data.shots, data.shots.map(function (x) { return x.on; }), [].concat.apply([], data.shots.map(function (x) { return x.ups || []; }))).some(function (x) { return x && x.name && known(x) === known(p); }); }
    function mineOn() { return data && me ? data.shots.filter(function (x) { return known(x) === known(me); })[0] : null; }
    function refill() { if (!me) return; ['name', 'gym', 'weight', 'phone'].forEach(function (k) { v[k].value = me[k] || ''; }); check('belt', [me.belt]); }

    // ---------- a card ----------
    function tape(name, tight) { var b = el('b', name, 'nametape'), size = tight ? 26 : 33, fits = tight ? 11 : 15; if (name.length > fits) b.style.fontSize = Math.max(tight ? 14 : 17, Math.round(size * fits / name.length)) + 'px'; return b; }
    function tie(p) { var d = el('div', '', 'tie b-' + (p.belt || 'none')); d.append(el('i', '', 'sash'), svg('knot'), tape(p.name)); return d; }
    function facts(p) { return [p.belt ? cap(beltName(p.belt, lang)) : '', p.weight ? p.weight + '\u00a0kg' : '', p.gym].filter(Boolean).join(', '); }
    // Bare: signed up without calling a shot, so nothing is quoted as theirs. Plain: bare, and nobody has asked for them yet, so they're a name on the list and not a card.
    function bare(p) { return !(p.want && p.want.length) && !p.twist && !p.women && !p.own && !p.ownSoon; }
    function plain(p) { return bare(p) && !p.on && !(p.ups && p.ups.length); }
    function card(p, live) {
      var a = el('article', '', 'dare' + (p.on ? ' matched' : '') + (p.id && p.id === fresh ? ' new' : '')), line; if (p.id && !live) a.id = 'c-' + p.id;
      a.append(tie(p), el('p', facts(p), 'facts-line'));
      if (p.on) a.append(el('b', t('vs'), 'vs'), tie(p.on), el('p', facts(p.on), 'facts-line'));
      if (!bare(p) || live && !p.on) a.append(el('p', p.own ? '“' + p.own + '”' : says(p, lang), 'say'));
      if (p.own) a.append(el('p', says(p, lang), 'extra'));
      if (p.ownSoon) a.append(el('p', t('ownSoon'), 'extra'));
      if (p.on && (line = deal(p, p.on, lang))) a.append(el('p', line, 'deal'));
      if (!live && p.ups && p.ups.length) { line = el('p', '', 'extra'); line.append(el('b', t('ups')), ' ' + p.ups.map(function (u) { var k = pickName(p.twist, u.pick, lang); return u.name + (k ? ' (' + k + ')' : ''); }).join(', ')); a.append(line); }
      if (live) return a;
      var acts = el('div', '', 'acts'), vote = el('button', '', 'btn vote'), send = el('button', t(p.on ? 'send' : 'dare'), 'plain-btn'), take;
      if (!p.on && !closed) { take = el('button', t('take'), 'btn primary'); take.type = 'button'; take.setAttribute('aria-label', t('take') + ': ' + p.name); take.addEventListener('click', function () { accept(p); }); acts.append(take); }
      vote.type = send.type = 'button'; vote.append(el('span', t('vote'))); if (p.votes) vote.append(' ', el('b', String(p.votes))); vote.setAttribute('aria-pressed', voted(p.id)); vote.disabled = closed;
      vote.addEventListener('click', function () { cast(p); }); send.addEventListener('click', function () { pass(p.on ? p.name + ' ' + t('vs') + ' ' + p.on.name + '. ' + t('posterCome') : p.name + (bare(p) ? ': ' + facts(p) + '. ' : ': “' + (p.own || says(p, lang)) + '” ') + t('sendW'), '#c-' + p.id, send); });
      acts.append(vote, send); a.append(acts); return a;
    }

    // ---------- the wall: matches, challenges, then everybody else's name on tape ----------
    function person(p) {
      var li = el('li', '', p.belt ? 'b-' + p.belt : ''), box = li, line = el('span', p.belt ? facts(p) : [p.gym, p.watch ? t('watching') : ''].filter(Boolean).join(', '));
      if (p.id) li.id = 'c-' + p.id; if (p.id && p.id === fresh) li.className += ' new';
      if (p.id && !closed) { box = el('button', '', 'ask'); box.type = 'button'; box.append(el('span', t('askFor'), 'sr-only')); box.addEventListener('click', function () { accept(p); }); li.append(box); }
      if (p.belt) line.prepend(svg('tied')); box.append(tape(p.young ? t('young') : p.name, small), line); return li;
    }
    function fillIn(q, list, make, first) {
      var n = $(q, wall), part = n.closest('[data-part]'), more = $('[data-all]', part), k = part.dataset.part; part.hidden = !list.length;
      n.replaceChildren.apply(n, (all[k] || !first ? list : list.slice(0, first)).map(make)); if (more) { more.hidden = !!all[k] || !first || list.length <= first; more.textContent = t('all', { n: list.length }); }
    }
    function draw() {
      var d = data, best = function (a, b) { return (b.id === fresh) - (a.id === fresh) || b.votes - a.votes || b.n - a.n; }, newest = function (a, b) { return (b.id === fresh) - (a.id === fresh) || b.n - a.n; }, open, names;
      if (!d) return;
      d.shots.forEach(function (p, i) { p.n = i; }); open = d.shots.filter(function (p) { return !p.on; }); names = open.filter(plain).sort(newest).concat(d.tapes.slice().reverse());
      fillIn('.on-list', d.shots.filter(function (p) { return p.on; }).sort(best), function (p) { return card(p); });
      fillIn('.open-list', open.filter(function (p) { return !plain(p); }).sort(best), function (p) { return card(p); }, small ? 3 : 6);
      fillIn('.tapes', names, person, small ? 12 : 30);
      $('.head-row', wall).hidden = !names.length && !!d.shots.length;   // everybody's on a card already, so there's no list to head
      $('.tip', wall).hidden = closed || !open.some(plain); $('.empty', wall).hidden = !!(d.shots.length || d.tapes.length); $('.empty', wall).textContent = t(closed ? 'over' : 'empty');
      $('.tally', wall).textContent = [d.compete ? t('nCompete', { n: d.compete }) : '', d.gyms ? t(d.gyms === 1 ? 'nGym1' : 'nGym', { n: d.gyms }) : ''].filter(Boolean).join(', ');
    }
    function load() {
      fetch('/api/dalat', { cache: 'no-store' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { if (going || fresh) return; data = d; draw(); back(); jump(); })
        .catch(function () { if (!data) { $('.empty', wall).textContent = t('down'); $('.empty', wall).hidden = false; } if (!last && f.hidden) { refill(); f.hidden = closed; } });
    }
    // Somebody who already signed up on this phone sees that they're in, not an empty form.
    function back() { var x; if (last || taking || !me) return; if (!onWall(me)) { refill(); f.hidden = closed; return; } x = mineOn(); last = { p: Object.assign({}, me, x ? { want: x.want, twist: x.twist, women: x.women, own: x.own } : {}), mode: 'back', id: x && x.id }; f.hidden = true; finish(last); }
    // A link to one challenge: /da-lat-superfights/#c-4k7m2x9q
    function jump() {
      var id = location.hash.slice(1), n = /^c-[0-9a-z]{8}$/.test(id) && document.getElementById(id);
      if (!n && /^c-/.test(id) && data && !all.open) { all = { open: true, in: true }; draw(); n = document.getElementById(id); }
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
      var p = typed(), m = mode(); if (m === 'kid') return;
      p.name = p.name || t('you'); p.want = p.want || [];
      slot.replaceChildren(card(m === 'take' ? Object.assign({}, taking, { on: p }) : p, true));
    }
    function set() {
      var m = mode(); s.dataset.mode = m;
      each('[data-on]', f, function (n) { n.hidden = n.dataset.on.split(' ').indexOf(m) < 0; });
      each('[data-t-kid]', f, function (n) { n.textContent = t(m === 'kid' ? n.dataset.tKid : n.dataset.t); });
      $('.own', f).hidden = picked('twist')[0] !== 'own';
      each('input[name=belt]', f, function (i) { i.disabled = !!taking && !canTake(taking.want, i.value); if (i.disabled) i.checked = false; });
      go.textContent = t(going ? 'busy' : { compete: 'goCompete', take: 'goTake', kid: 'goKid', call: 'goCall' }[m]);
      $('.note', f).textContent = t({ compete: 'noteCompete', take: 'noteCompete', kid: 'noteKid', call: 'noteCall' }[m]);
      if (m === 'call') { $('.banner b', f).textContent = t('callH'); $('.banner p', f).textContent = t('callL'); }
      if (m === 'take') { $('.banner b', f).textContent = t('taking', { name: taking.name }); $('.banner p', f).textContent = (taking.own ? '“' + taking.own + '” ' : '') + (bare(taking) ? facts(taking) : says(taking, lang)); $('.picking legend', f).textContent = t(taking.twist === 'start' ? 'pickStart' : 'pickSub', { name: taking.name }); $('.picking', f).hidden = !WORDS.picks[taking.twist]; }
      live(); $('.said', f).textContent = m === 'call' || m === 'take' ? [$('.say', slot), $('.deal', slot)].filter(Boolean).map(function (n) { return n.textContent; }).join(' ') : '';
    }
    function open() { last = null; done.hidden = true; s.classList.remove('in'); f.hidden = false; each('.err', f, clear); oops.hidden = true; set(); see(s); $(taking || calling ? '.banner' : 'input[name=kind]:checked', f).focus({ preventScroll: true }); }
    function accept(p) {
      calling = false; taking = p; if (WORDS.picks[p.twist]) options('pick', 'radio', Object.keys(WORDS.picks[p.twist])); else $('[data-opts=pick]', f).replaceChildren();
      if (!v.name.value) refill(); open(); if (me && !canTake(p.want, me.belt)) wrong('belt', 'notYours');
    }
    function call() { taking = null; calling = true; var x = last ? last.p : me; check('want', x.want && x.want.length ? x.want : ['any']); check('twist', x.twist ? [x.twist] : []); v.women.checked = !!x.women; v.own.value = x.own || ''; open(); }
    function clear(e) { e.textContent = ''; delete e.dataset.code; var i = document.getElementById(e.id.slice(0, -2)); if (i) i.removeAttribute('aria-invalid'); }
    function wrong(field, code) {
      var e = field && document.getElementById('jn-' + field + '-e'), i = document.getElementById('jn-' + field);
      if (!e || e.closest('[hidden]')) { oops.dataset.code = code; oops.textContent = word('err', code, lang) || word('err', 'again', lang); oops.hidden = false; return; }
      e.dataset.code = code; e.textContent = word('err', code, lang); if (i) i.setAttribute('aria-invalid', 'true');
    }
    function toFirst() { var e = Array.prototype.filter.call(f.querySelectorAll('.err'), function (n) { return n.textContent; })[0], i; if (!e) return; i = document.getElementById(e.id.slice(0, -2)) || $('input:not(:disabled)', e.closest('fieldset')); i.focus({ preventScroll: true }); (i.closest('fieldset') || i.parentNode).scrollIntoView({ block: 'center', behavior: calm ? 'auto' : 'smooth' }); }

    f.addEventListener('change', function (e) {
      var i = e.target, w, n;
      // Typing is handled below. Leaving a field must not redraw anything: Safari drops a tap on a button whose words change while the finger is down.
      if (i.type !== 'radio' && i.type !== 'checkbox') return;
      if (i.name === 'want') { w = picked('want'); if (i.value === 'any' || !w.length || w.filter(function (x) { return x !== 'any'; }).length === BELTS.length) check('want', ['any']); else check('want', w.filter(function (x) { return x !== 'any'; })); }
      if (i.name === 'twist') { check('twist', i.checked ? [i.value] : []); if (i.value === 'own' && i.checked) { set(); v.own.focus(); } }
      n = document.getElementById('jn-' + i.name + '-e'); if (n) clear(n); oops.hidden = true; if (i.name === 'kind') each('.err', f, clear); set();
    });
    f.addEventListener('input', function (e) { if (e.target.type === 'radio' || e.target.type === 'checkbox') return; var n = document.getElementById(e.target.id + '-e'); if (n) clear(n); oops.hidden = true; live(); });
    $('.dice', f).addEventListener('click', function () {
      var keys = Object.keys(WORDS.twists).filter(function (k) { return k !== 'own' && k !== picked('twist')[0]; }), any = function (list) { return list[Math.floor(Math.random() * list.length)]; }, a = Math.floor(Math.random() * 5), b = Math.min(4, a + Math.floor(Math.random() * 3)), c;
      check('twist', [any(keys)]); check('want', Math.random() < .25 ? ['any'] : BELTS.slice(a, b + 1)); set(); c = slot.firstChild; if (c && !calm) c.classList.add('new');
    });
    $('.banner button', f).addEventListener('click', function () { var was = calling; leave(); if (was || me && onWall(me)) { last = null; back(); see(s); done.focus({ preventScroll: true }); } else open(); });

    f.addEventListener('submit', function (e) {
      e.preventDefault(); if (going) return;
      var p = typed(), m = mode(), kg; each('.err', f, clear); oops.hidden = true;
      if (m === 'take' && WORDS.picks[taking.twist] && !p.pick) wrong('pick', 'pick');
      if (m === 'call') { if (p.twist === 'own' && p.own.length < 4) wrong('own', 'own'); } else {
        if (m !== 'kid' && !p.belt) wrong('belt', 'belt');
        if (p.name.length < 2) wrong('name', 'name');
        if (m !== 'kid' || p.weight) { kg = parseFloat(p.weight.replace(',', '.')); if (!(kg >= 10 && kg <= 250)) wrong('weight', 'weight'); }
        if (p.phone.replace(/\D/g, '').length < 8) wrong('phone', 'phone');
      }
      if (f.querySelector('.err[data-code]')) { toFirst(); return; }
      going = true; go.setAttribute('aria-disabled', 'true'); go.textContent = t('busy');
      fetch('/api/dalat/join', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(p) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (a) { if (!r.ok) throw a; return a; }); })
        .then(function (a) {
          going = false; data = a; fresh = (m === 'take' ? taking.id : a.id) || ''; last = { p: p, mode: m === 'call' && bare(p) ? 'compete' : m, id: a.id, shot: taking };   // what just changed goes first on the wall
          if (m !== 'kid') remember({ name: p.name, gym: p.gym, weight: p.weight, phone: p.phone, belt: p.belt });
          leave(); draw(); f.hidden = true; finish(last); done.focus({ preventScroll: true }); see(s);
        })
        .catch(function (a) { going = false; wrong(a && a.field, a && a.code || 'net'); if (a && a.code === 'gone') { leave(); load(); } set(); toFirst(); })
        .then(function () { going = false; go.removeAttribute('aria-disabled'); set(); });
    });

    // ---------- afterwards: you're in, call your shot, your poster ----------
    function finish(x) {
      var m = x.mode, key = { compete: 'doneCompete', back: 'doneCompete', call: 'doneCall', take: 'doneTake', kid: 'doneKid' }[m], called = m === 'call' || m === 'back' && !bare(x.p), callIt = $('[data-call]', done), share = $('[data-share]', done), save = $('[data-save]', done), pic = $('.mine', done);
      done.hidden = false; s.classList.add('in'); $('h2', done).textContent = t(key, { name: x.p.name }); $('.then', done).textContent = t(key + 'S'); $('.wait', done).hidden = !(m === 'call' && x.p.twist === 'own');
      $('.ownmatch', done).hidden = m === 'kid' || m === 'take' || called; callIt.hidden = m === 'kid' || m === 'take'; callIt.textContent = t(called ? 'recall' : 'call'); callIt.classList.toggle('primary', !called);
      pic.hidden = true; pic.replaceChildren(); save.hidden = true; share.hidden = false; share.classList.toggle('primary', called || m === 'take' || m === 'kid');
      if (m === 'kid') { share.textContent = t('tell'); share.onclick = function () { pass(t('tellW'), '#join', share); }; return; }
      if (m === 'back') { share.textContent = t('poster'); share.onclick = function () { draw9x16(x, share, save, pic); }; return; }
      draw9x16(x, share, save, pic);
    }
    function draw9x16(x, share, save, pic) {
      var p = x.p, take = x.mode === 'take', quiet = !take && bare(p), file = null, hash = take ? '#c-' + x.shot.id : x.id ? '#c-' + x.id : '#wall';
      var text = take ? mine(p.belt, lang) + ' ' + t('posterTake', { M: x.shot.name }) + ' ' + deal(x.shot, p, lang) : quiet ? mine(p.belt, lang) + ' ' + t('posterIn') : p.own || says(p, lang), ask = t(take ? 'posterCome' : quiet ? 'posterYou' : 'posterAsk'), send = quiet ? text + ' ' + ask : text;
      share.textContent = t('share'); pic.hidden = false; pic.replaceChildren(el('p', t('making')));
      share.onclick = function () {
        if (file && navigator.canShare && navigator.canShare({ files: [file] })) navigator.share({ files: [file], text: send + ' ' + location.origin + HOME + hash }).catch(function () {}); else pass(send, hash, share);
      };
      poster({ lang: lang, name: p.name, belt: p.belt, text: text.trim(), vs: take ? { name: x.shot.name, belt: x.shot.belt } : null, ask: ask, date: t('posterDate') }).then(function (blob) {
        if (last !== x) return;
        file = new File([blob], 'da-lat-superfights.jpg', { type: 'image/jpeg' }); var i = el('img'), u = URL.createObjectURL(blob), r = new FileReader(); i.src = u; i.alt = text; i.width = 1080; i.height = 1920; pic.replaceChildren(i);
        // Browsers inside Zalo and Facebook often ignore the save button. Holding the picture works there, if its address holds the picture itself.
        if (matchMedia('(pointer: coarse)').matches) { r.onload = function () { i.src = r.result; }; r.readAsDataURL(blob); pic.append(el('small', t('hold'))); }
        save.href = u; save.hidden = false; if (!(navigator.canShare && navigator.canShare({ files: [file] }))) share.textContent = t('send');
      }).catch(function () { pic.hidden = true; });
    }
    // Links go to the page that picks the language of whoever opens it.
    function pass(text, hash, b) {
      var link = location.origin + HOME + hash, was = b.textContent;
      if (navigator.share) navigator.share({ title: 'Da Lat Superfights', text: text, url: link }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(text + ' ' + link).then(function () { b.textContent = t('copied'); setTimeout(function () { b.textContent = was; }, 2600); });
      else prompt(t('send'), link);
    }
    $('[data-call]', done).addEventListener('click', call);
    $('[data-more]', done).addEventListener('click', function () { var gym = last ? last.p.gym : ''; remember(null); leave(); f.reset(); v.gym.value = gym; check('want', ['any']); fresh = ''; open(); });
    each('[data-all]', wall, function (b) { b.addEventListener('click', function () { all[b.closest('[data-part]').dataset.part] = true; draw(); }); });

    $('.nojs', s).hidden = true; f.hidden = closed || !!me; if (closed) $('.lede', s).textContent = t('over');
    set(); load();
