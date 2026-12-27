// The game behind /play/: buttons, chapters, and the trip through the sky that joins them. Bundled into /assets/play/story.js by bundle.sh.
import { LOOK, stage, clamp, lerp, ease, min, max, abs, sin, PI, Group } from './kit.js';
import { sounds } from './sound.js';
import { BAM } from './bam.js';
import { ZAC } from './zac.js';
const STORIES = { 'bam-bam': BAM, 'zac-crush': ZAC }, STOP = Symbol('stop');
const el = (t, c, txt) => { const e = document.createElement(t); if (c) e.className = c; if (txt !== undefined) e.textContent = txt; return e; };

export function open(dlg, story, from = 0, opt = {}) {
  const S = STORIES[story], still = opt.still, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, $ = q => dlg.querySelector(q);
  const canvas = $('canvas'), top = $('.pg-ch'), say = $('.pg-say'), ctl = $('.pg-ctl'), card = $('.pg-card'), bar = $('.pg-dots');
  const G = stage(canvas), snd = opt.ctx ? sounds(opt.ctx) : sounds(null); G.snd = snd; G.bot = opt.bot; G.calm = calm; LOOK.blink = !still;
  let live = true, set = null, raf = 0, last = 0, waits = [], hear = [], chapter = from, slow = 0, frames = 0, spent = 0;

  // ---- time: everything runs on the game's own clock, so it stops when the phone is locked
  G.until = f => new Promise((ok, no) => waits.push({ f, ok, no })); G.wait = s => { const t = G.t + s; return G.until(() => G.t >= t); };
  G.glide = (s, f, e = ease) => { const t0 = G.t; return G.until(() => { const k = clamp((G.t - t0) / s); f(e(k)); return k >= 1; }); };
  // ---- buttons: left, right, tap, and where the finger is
  const send = (k, d) => hear.slice().forEach(f => f(k, d)); G.on = f => { hear.push(f); return () => { hear = hear.filter(x => x !== f); }; };
  G.held = false; G.steer = 0; G.send = send; const keys = {};
  const press = e => { if (e.target.closest('button:not([data-pad]), a, .pg-card')) return; if (e.cancelable) e.preventDefault(); const r = canvas.getBoundingClientRect(), x = (e.clientX - r.left) / r.width; G.held = true; G.steer = clamp(x * 2 - 1, -1, 1) * 1.15; G.drag = true; send(x < .5 ? 'left' : 'right'); send('tap'); };
  const move = e => { if (G.drag) { const r = canvas.getBoundingClientRect(); G.steer = clamp(((e.clientX - r.left) / r.width * 2 - 1) * 1.15, -1, 1); } }, lift = () => { G.held = false; G.drag = false; };
  const KEY = { ArrowLeft: 'left', a: 'left', A: 'left', ArrowRight: 'right', d: 'right', D: 'right' };
  const down = e => { if (e.repeat || !card.hidden) return; const k = KEY[e.key]; if (k) { keys[k] = 1; send(k); e.preventDefault(); } if ((e.key === ' ' || e.key === 'Enter') && !e.target.closest('.pg-top button')) { G.held = true; send('tap'); e.preventDefault(); } }, up = e => { const k = KEY[e.key]; if (k) keys[k] = 0; if (e.key === ' ' || e.key === 'Enter') G.held = false; };
  dlg.addEventListener('pointerdown', press); dlg.addEventListener('pointermove', move); addEventListener('pointerup', lift); addEventListener('pointercancel', lift); addEventListener('keydown', down); addEventListener('keyup', up);

  // ---- words on the screen
  G.say = (text, who) => { say.replaceChildren(); say.hidden = !text; if (!text) return; if (who) say.append(el('b', '', who)); say.append(el('span', '', text)); say.classList.remove('in'); void say.offsetWidth; say.classList.add('in'); };
  G.tell = async (text, who, s) => { G.say(text, who); await G.wait(s || 1.2 + text.length * .047); };
  const clear = () => { ctl.replaceChildren(); ctl.className = 'pg-ctl'; };
  G.count = t => { let c = $('.pg-count'); c.hidden = t === undefined || t === null; c.textContent = t ?? ''; };
  // ---- the four things you can be asked to do
  G.pads = (a, b) => { clear(); ctl.classList.add('two'); const mk = (n, t) => { const x = el('button', 'pg-pad ' + n); x.type = 'button'; x.dataset.pad = n; x.tabIndex = -1; x.append(el('span', '', t)); return x; }; const L = mk('left', a), R = mk('right', b); ctl.append(L, R); return s => { L.classList.toggle('on', s === 'left' || s === 'both'); R.classList.toggle('on', s === 'right' || s === 'both'); }; };
  G.turns = async (n, a, b, hit, miss, free) => {               // left, right, left, right
    const light = G.pads(a, b); let i = 0, want = 'left', at = G.t; light(want);
    const off = G.on(k => { if (k !== 'left' && k !== 'right') return; if (k === want || free) { i++; hit(i, k, G.t - at); at = G.t; want = k === 'left' ? 'right' : 'left'; light(want); if (navigator.vibrate) try { navigator.vibrate(8); } catch (e) {} } else miss && miss(k); });
    await G.until(() => { if (G.bot && G.t - at > .2) send(want); return i >= n; }); off(); clear();
  };
  G.timing = async (label, lead = 1.1, win = .2) => {            // a ring closes on a button: press when they meet
    clear(); ctl.classList.add('mid'); const b = el('button', 'pg-ring'); b.type = 'button'; b.dataset.pad = 'tap'; b.tabIndex = -1; const o = el('i'); b.append(o, el('span', '', label)); ctl.append(b); const t0 = G.t; let res = null;
    const off = G.on(k => { if (k !== 'tap' || res !== null) return; const d = G.t - t0 - lead; res = d < -lead * .55 ? null : abs(d) <= win; });
    await G.until(() => { const k = (G.t - t0) / lead; o.style.transform = `scale(${max(.9, lerp(2.7, 1, k)).toFixed(3)})`; b.classList.toggle('now', abs(G.t - t0 - lead) <= win); if (G.bot && k >= 1 && res === null) send('tap'); if (res === null && G.t - t0 > lead + win) res = false; return res !== null; });
    off(); b.classList.add(res ? 'yes' : 'no'); snd.hit(res ? 'good' : 'bad'); await G.wait(.18); clear(); return res;
  };
  G.hold = async (label, per, f, drop = .5) => {                 // press and keep pressing
    clear(); ctl.classList.add('mid'); const b = el('button', 'pg-hold'); b.type = 'button'; b.dataset.pad = 'tap'; b.tabIndex = -1; const i = el('i'); b.append(i, el('span', '', label)); ctl.append(b); let v = 0;
    await G.until(() => { const on = G.held || G.bot; v = clamp(v + G.dt * (on ? 1 / per : -drop / per)); i.style.transform = `scaleX(${v.toFixed(4)})`; b.classList.toggle('on', on); f && f(v, on); return v >= 1; }); clear();
  };
  G.mash = async (n, label, f) => { clear(); ctl.classList.add('mid'); const b = el('button', 'pg-hold'); b.type = 'button'; b.dataset.pad = 'tap'; b.tabIndex = -1; const i = el('i'); b.append(i, el('span', '', label)); ctl.append(b); let c = 0, at = 0; const off = G.on(k => { if (k === 'tap') { c++; f && f(c / n); snd.hit('tick'); i.style.transform = `scaleX(${min(1, c / n)})`; } }); await G.until(() => { if (G.bot && G.t - at > .1) { at = G.t; send('tap'); } return c >= n; }); off(); clear(); };
  G.lane = () => (keys.right ? 1 : 0) - (keys.left ? 1 : 0); G.steerHint = (a, b) => G.pads(a, b)('both'); G.clear = clear;
  G.button = async t => { clear(); ctl.classList.add('mid'); const b = el('button', 'btn primary pg-one'); b.type = 'button'; b.append(el('span', '', t)); ctl.append(b); let ok = G.bot; b.onclick = () => { ok = true; }; await G.until(() => ok); clear(); };

  // ---- between two places the camera looks up, and it's another day when it looks down again
  async function travel(c, first) {
    const make = () => { if (set) G.wipe(set.root); G.shake = 0; set = { root: new Group(), tick() {} }; G.scene.add(set.root); c.build(G, set); G.set = set; G.cut(!first); };
    if (first) { make(); G.air(c.sky); G.airMix(1); G.lift = 1; } else { snd.whoosh(); G.air(c.sky, 0); if (calm) { make(); G.airMix(1); return; } await G.glide(1.5, k => { G.lift = k; G.airMix(k * .5); }, k => k); make(); }
    snd.place(c.sound || 'day'); if (first && calm) { G.lift = 0; return; }
    await G.glide(first ? 1.9 : 1.7, k => { G.lift = 1 - k; G.airMix(first ? 1 : .5 + k * .5); }, k => k); G.lift = 0;
  }
  function dots() { bar.replaceChildren(...S.chapters.map((c, i) => { const d = el('i'); if (i < chapter) d.className = 'done'; if (i === chapter) d.className = 'on'; return d; })); }
  function showCard(c, end) {
    card.replaceChildren(); const h = el('h2', '', c.card.h); h.tabIndex = -1; card.append(h); [].concat(typeof c.card.p === 'function' ? c.card.p(G) : c.card.p).forEach(t => card.append(el('p', '', t)));
    const row = el('div', 'btns'), go = (t, k, f) => { const b = el('button', 'btn' + (k ? ' ' + k : '')); b.type = 'button'; b.append(el('span', '', t)); b.onclick = f; row.append(b); return b; }; let next = null;
    const p = new Promise(ok => { next = () => ok('next'); go(end ? S.end.again : 'Next', 'primary', () => ok(end ? 'again' : 'next')); if (c.card.clip) go(c.card.clipName || 'Watch the real one', '', () => film(c.card)); if (end && S.end.other) go(S.end.other[1], '', () => ok(S.end.other[0])); (c.card.links || []).forEach(([t, u]) => { const a = el('a', 'btn'); a.href = u; a.append(el('span', '', t)); row.append(a); }); });
    card.append(row); card.hidden = false; dlg.classList.add('carded'); if (!G.bot) h.focus({ preventScroll: true }); if (G.bot && !end) setTimeout(next, 0); return p.then(r => { card.hidden = true; dlg.classList.remove('carded'); canvas.focus({ preventScroll: true }); return r; });
  }
  function film(c) {                                              // the real clip, over the game
    const box = $('.pg-film'), v = el('video'), x = el('button', 'btn'); v.controls = v.autoplay = v.playsInline = true; v.setAttribute('playsinline', ''); v.src = '/assets/video/' + c.clip + '.mp4'; v.setAttribute('aria-label', c.clipAbout); if (c.words) { const t = el('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = 'English'; t.src = '/assets/video/' + c.clip + '.vtt'; v.append(t); }
    x.type = 'button'; x.append(el('span', '', 'Back to the story')); x.onclick = shut; box.replaceChildren(v, x); box.hidden = false; card.inert = true; snd.quiet(true); x.focus(); v.onended = shut;
    function shut() { v.pause(); v.removeAttribute('src'); v.load(); box.replaceChildren(); box.hidden = true; card.inert = false; snd.quiet(false); const h = card.querySelector('h2'); if (h) h.focus({ preventScroll: true }); }
    G.shutFilm = shut;
  }
  async function run() {
    let first = true;
    for (;;) {
      const c = S.chapters[chapter]; dots(); top.textContent = c.name; dlg.setAttribute('aria-label', S.name + ': ' + c.name); G.count(null); G.say(''); clear(); opt.onChapter && opt.onChapter(chapter);
      await travel(c, first); first = false; await c.play(G, set); clear(); G.count(null); G.say('');
      const end = chapter === S.chapters.length - 1, r = await showCard(c, end); if (!live) return;
      if (r === 'next') chapter++; else if (r === 'again') chapter = 0; else { shut(); opt.other && opt.other(r); return; }
    }
  }
  // ---- one step of the clock
  G.step = dt => {
    G.dt = dt; G.t += dt; if (set) set.tick(dt); G.look(dt); snd.tick(dt);
    waits = waits.filter(w => { let r; try { r = w.f(); } catch (e) { w.no(e); return false; } if (r) w.ok(); return !r; });
  };
  function frame(now) { raf = requestAnimationFrame(frame); const dt = min(.05, (now - last) / 1000 || .016); last = now; if (document.hidden) return; G.step(dt); G.paint();
    if (dt < .05) { spent += dt; if (++frames >= 50) { const f = spent / frames; frames = spent = 0; if (f > .024 && ++slow <= 5) { if (G.ratio > 1) G.ratio = max(1, G.ratio * .78); else if (G.sun.shadow.mapSize.x > 512) { G.sun.shadow.mapSize.set(512, 512); if (G.sun.shadow.map) { G.sun.shadow.map.dispose(); G.sun.shadow.map = null; } } else G.ratio = max(.7, G.ratio * .85); G.size(); } } } }
  const size = () => { G.size(); if (still) G.paint(); }, watch = new ResizeObserver(size); watch.observe(canvas); G.size();
  function shut() { if (!live) return; live = false; cancelAnimationFrame(raf); watch.disconnect(); if (G.shutFilm && !$('.pg-film').hidden) G.shutFilm(); waits.forEach(w => w.no(STOP)); waits = []; dlg.removeEventListener('pointerdown', press); dlg.removeEventListener('pointermove', move); removeEventListener('pointerup', lift); removeEventListener('pointercancel', lift); removeEventListener('keydown', down); removeEventListener('keyup', up); clear(); card.hidden = true; card.inert = false; dlg.classList.remove('carded'); G.say(''); snd.stop(); if (set) G.wipe(set.root); G.R.dispose(); G.R.forceContextLoss(); const n = canvas.cloneNode(); canvas.replaceWith(n); }
  run().catch(e => { if (e !== STOP) { console.error(e); opt.oops && opt.oops(e); } });
  if (!still) raf = requestAnimationFrame(t => { last = t; frame(t); });
  return { shut, mute: m => snd.mute(m), G, chapters: S.chapters.length, at: () => chapter };
}
export const names = Object.fromEntries(Object.entries(STORIES).map(([k, s]) => [k, s.chapters.map(c => c.name)]));
