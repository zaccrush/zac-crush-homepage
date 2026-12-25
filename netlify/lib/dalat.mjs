// The Da Lat Superfights list: challenges, who took them, votes and what Zac has decided. Kept in Netlify Blobs, shared by the functions named dalat-*.
import { createHash, randomBytes, timingSafeEqual } from "node:crypto";
import { getStore } from "./blobs.mjs";
import WORDS from "./dalat-words.mjs";
import { BELTS, canTake } from "./dalat-say.mjs";

export const CLOSES = Date.parse("2027-02-21T00:00:00+07:00");        // the form shuts when the day is over
const FORGET = Date.parse("2027-03-22T00:00:00+07:00");               // 30 days after the event, phone numbers are deleted
// SHA-256 of the organiser link's key. The key itself (192 random bits) is only in Zac's link, never in this repo.
const ORGANISER = "5c4e326f9874ac14770a552369d62dfcc8a76f5677e325efa1fe039c3c2a3075";

// Test deploys keep their own list, so trying the form never touches the real one.
const open = (context, name) => getStore({ name: name + (context?.deploy?.context === "production" ? "" : "-test"), consistency: "strong" });
const people = (context) => open(context, "dalat-2027"), votes = (context) => open(context, "dalat-2027-votes");
export const json = (body, status = 200) => Response.json(body, { status, headers: { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } });

export const newId = () => Array.from(randomBytes(8), (b) => "0123456789abcdefghjkmnpqrstvwxyz"[b & 31]).join("");
export const isId = (id) => /^[0-9a-hjkmnp-tv-z]{8}$/.test(id);

// Each person is a record of their own ("p/<time>-<id>"), so people signing up at the same moment can't overwrite each other.
// What Zac decides is a key beside it: "hide/<id>", "ok/<id>" (their own words may show) and "match/<challenge>/<taker>".
// "index" is only a copy that saves opening every record; read() repairs it whenever it's behind.
export async function read(context, add) {
  const s = people(context), [{ blobs }, index] = await Promise.all([s.list(), s.get("index", { type: "json" }).catch(() => null)]);
  const keys = blobs.map((b) => b.key), have = index || {}, flag = (kind) => keys.filter((k) => k.startsWith(kind + "/")).map((k) => k.slice(kind.length + 1));
  const ids = keys.filter((k) => k.startsWith("p/") && k !== add?.instead); if (add && !ids.includes(add.key)) ids.push(add.key);
  const found = await Promise.all(ids.sort().map(async (key) => [key, add?.key === key ? add.person : have[key] || await s.get(key, { type: "json" })]));
  let all = found.filter(([, p]) => p);
  let behind = all.length !== Object.keys(have).length || all.some(([key]) => !have[key]);
  if (Date.now() > FORGET && all.some(([, p]) => p.phone)) {
    all = all.map(([key, { phone, ...p }]) => [key, p]); behind = true;
    await Promise.all(all.map(([key, p]) => s.setJSON(key, p)));
  }
  if (behind) await s.setJSON("index", Object.fromEntries(all)).catch((e) => console.error(e));
  const hidden = new Set(flag("hide")), ok = new Set(flag("ok")), on = new Map(flag("match").map((m) => m.split("/")));
  if (add?.instead) ok.delete(idOf(add.key));
  return all.map(([key, p]) => { const id = idOf(key); return { id, key, ...p, ...(hidden.has(id) ? { hidden: true } : {}), ...(ok.has(id) ? { ok: true } : {}), ...(on.has(id) ? { match: on.get(id) } : {}) }; });
}
const idOf = (key) => key.slice(key.lastIndexOf("-") + 1);

// Adds a person. With `old`, replaces what they sent before under the same id, so links, takers and votes stay with them.
export async function join(context, person, old) {
  const s = people(context), at = new Date().toISOString(), id = old ? old.id : newId(), key = `p/${Date.now().toString(36).padStart(9, "0")}-${id}`, record = { at, ...person };
  if (old) await s.delete("ok/" + id);                                   // new words need a new look from Zac
  await s.setJSON(key, record);
  if (old && old.key !== key) await s.delete(old.key);
  return { id, list: await read(context, { key, person: record, instead: old && old.key !== key ? old.key : null }) };
}
export async function act(context, id, what, taker) {
  const s = people(context), list = await read(context), p = list.find((x) => x.id === id);
  if (!p) return list;
  if (what === "hide") await s.setJSON("hide/" + id, 1);
  else if (what === "show") await s.delete("hide/" + id);
  else if (what === "ok" && p.own) await s.setJSON("ok/" + id, 1);
  else if (what === "no" && p.own) await s.delete("ok/" + id);
  else if (what === "match" && canPair(list, p, list.find((x) => x.id === taker))) { if (p.match) await s.delete(`match/${id}/${p.match}`); await s.setJSON(`match/${id}/${taker}`, 1); }
  else if (what === "unmatch" && p.match) await s.delete(`match/${id}/${p.match}`);
  else if (what === "delete") {
    const shot = list.find((x) => x.match === id), { blobs } = await votes(context).list({ prefix: id + "/" });
    await Promise.all([p.key, "hide/" + id, "ok/" + id, ...(p.match ? [`match/${id}/${p.match}`] : []), ...(shot ? [`match/${shot.id}/${id}`] : [])].map((k) => s.delete(k)));
    await Promise.all(blobs.map((b) => votes(context).delete(b.key)));
    return (await read(context)).filter((x) => x.id !== id);
  }
  return read(context);
}

// Any two adults who signed up and have no match yet, whether or not one took the other's challenge. Under-18s are never paired here: Zac talks to their parents.
const canPair = (list, p, t) => !!t && t.id !== p.id && isShot(p) && t.kind === "compete" && !t.minor && !t.match && !list.some((x) => x.match === p.id || (x.match === t.id && x.id !== p.id));

// One key per phone and challenge ("<challenge>/<phone's random number>"), so two taps from one phone count once.
export async function tally(context) {
  const n = new Map(); for (const { key } of (await votes(context).list()).blobs) { const id = key.split("/")[0]; n.set(id, (n.get(id) || 0) + 1); } return n;
}
export async function vote(context, id, voter, yes) {
  const s = votes(context), key = id + "/" + voter, mine = async () => (await s.list({ prefix: id + "/" })).blobs.map((b) => b.key);
  if (yes) { if ((await mine()).length < 3000) await s.set(key, "1"); } else await s.delete(key);
  const now = new Set(await mine()); if (yes) now.add(key); else now.delete(key);
  return now.size;
}

const low = (s) => s.toLocaleLowerCase("vi"), digits = (s) => String(s || "").replace(/\D/g, "").slice(-9);
export const sameName = (a, b) => low(a.name) === low(b.name), same = (a, b) => sameName(a, b) && low(a.gym) === low(b.gym);
export const samePhone = (a, b) => digits(a.phone) === digits(b.phone);
export const isShot = (p) => p.kind === "compete" && !p.minor && !p.takes;
// Signed up and nothing more: no belts named, no twist. Most people. Nothing is ever quoted as theirs, because they didn’t call anything.
export const isPlain = (p) => !p.want?.length && !p.twist && !p.women && !p.own;

// What everyone may see. Never a phone number, never somebody's own words before Zac has read them, and for anyone under 18 no name, belt or weight.
export function shown(list, n = new Map()) {
  const seen = list.filter((p) => !p.hidden), inside = new Set(seen.map((p) => p.match).filter(Boolean)), key = (p) => low(p.name) + "|" + low(p.gym), card = (p) => ({ name: p.name, gym: p.gym, belt: p.belt, weight: p.weight, ...(p.pick ? { pick: p.pick } : {}) });
  // Somebody in a match shows once, on that match's card.
  const busy = new Set(seen.filter((p) => p.match || inside.has(p.id)).map(key));
  // Nor does signing up again to fix a phone number put the same name up twice: same name, gym, belt and weight shows once.
  const asked = new Set(seen.map((p) => p.takes)), exact = (p) => [key(p), p.belt, p.weight].join("|"), keep = new Map();
  for (const p of seen) if (isShot(p) && !inside.has(p.id) && !keep.get(exact(p))?.more) keep.set(exact(p), { id: p.id, more: !!p.match || !isPlain(p) || asked.has(p.id) });
  const shots = seen.filter((p) => isShot(p) && !inside.has(p.id) && (p.match || !isPlain(p) || !busy.has(key(p)) && (asked.has(p.id) || keep.get(exact(p)).id === p.id))).map((p) => {
    const ups = seen.filter((t) => t.takes === p.id && !inside.has(t.id)), on = p.match && seen.find((t) => t.id === p.match);
    return { id: p.id, ...card(p), want: p.want, ...(p.twist ? { twist: p.twist } : {}), ...(p.women ? { women: true } : {}), ...(p.own ? p.ok ? { own: p.own } : { ownSoon: true } : {}), votes: n.get(p.id) || 0, ...(on ? { on: card(on) } : { ups: ups.map(card) }) };
  });
  const open = new Set(shots.filter((s) => !s.on).map((s) => s.id));
  // Then a strip of tape for everyone who isn't named on a card already.
  const names = new Set(), once = (p) => names.has(key(p)) ? false : !!names.add(key(p));
  shots.forEach((s) => { once(s); if (s.on) once(s.on); });
  const tapes = seen.filter((p) => !isShot(p) && !(p.takes && open.has(p.takes)) && !inside.has(p.id) && (p.minor || once(p)))
    .map((p) => p.minor ? { young: true, gym: p.gym } : { name: p.name, gym: p.gym, ...(p.kind === "watch" ? { watch: true } : { belt: p.belt }) });
  const fighting = seen.filter((p) => p.kind === "compete"), who = new Set(fighting.filter((p) => !p.minor).map(key));
  return { shots, tapes, compete: who.size + fighting.filter((p) => p.minor).length, watch: seen.filter((p) => p.kind === "watch").length, gyms: new Set(seen.map((p) => low(p.gym)).filter(Boolean)).size };
}

export function isOrganiser(req) {
  const given = (req.headers.get("authorization") || "").replace(/^Bearer /, "");
  return timingSafeEqual(createHash("sha256").update(given).digest(), Buffer.from(ORGANISER, "hex"));
}
export const sameSite = (req) => { try { return new URL(req.headers.get("origin")).host === new URL(req.url).host; } catch { return false; } };
export async function body(req) {
  const t = await req.text(), b = t.length > 3000 ? null : JSON.parse(t);
  if (!b || typeof b !== "object" || Array.isArray(b)) throw new Error("not a form");
  return b;
}

const LINKS = /https?:|www\.|\.(?:com|net|org|vn|io|ru|xyz|top|shop|me)\b|[<>{}\\@]/i;
// Whole words only: Pornchai, Pornthip, Fagundes, Fagner and Slutsky are real names, and Shito-ryu is a style.
export const RUDE = /(?<![\p{L}])(fuck\p{L}*|motherfuck\p{L}*|(?:bull)?shits?|shitty|cunts?|bitch(?:es|y)?|nigg(?:er|a)s?|fag(?:got)?s?|retard(?:s|ed)?|whores?|sluts?|rap(?:e[ds]?|ists?|ing)|porno?|casinos?|viagra|địt|đụ|lồn|cặc|đéo|đĩ|đcm|đkm|vcl|clgt)(?![\p{L}])/iu;
export const tidy = (v, max) => String(v ?? "").normalize("NFC").replace(/[\p{Cc}\p{Cf}\p{Zl}\p{Zp}]/gu, "").replace(/\s+/g, " ").trim().slice(0, max + 1);

// Returns { person }, or { code, field } naming what's wrong. The words for each code are in dalat-words.mjs under "err".
export function check(b, list) {
  const no = (field, code) => ({ field, code }), kind = b.kind === "watch" || b.kind === "kid" ? b.kind : "compete";
  const name = tidy(b.name, 40), gym = tidy(b.gym, 50), lang = b.lang === "vi" ? "vi" : "en", person = { name, gym, kind: kind === "kid" ? "compete" : kind, lang };
  if (kind === "kid") person.minor = true;
  if (kind === "compete") {
    if (!BELTS.includes(b.belt) && b.belt !== "none") return no("belt", "belt");
    person.belt = b.belt;
    if (b.takes) {
      const shot = list.find((p) => p.id === b.takes && isShot(p) && !p.hidden && !p.match && !list.some((x) => x.match === p.id));
      if (!shot) return no("", "gone");
      if (same(shot, person)) return no("", "self");
      if (!canTake(shot.want, person.belt)) return no("belt", "notYours");
      person.takes = shot.id;
      const picks = WORDS.picks[shot.twist];
      if (picks) { if (typeof b.pick !== "string" || !Object.hasOwn(picks, b.pick)) return no("pick", "pick"); person.pick = b.pick; }
    } else {
      person.want = BELTS.filter((x) => Array.isArray(b.want) && b.want.includes(x)); if (person.want.length === BELTS.length) person.want = [];
      if (b.women === true) person.women = true;
      if (typeof b.twist === "string" && Object.hasOwn(WORDS.twists, b.twist)) person.twist = b.twist;
      if (person.twist === "own") {
        const own = tidy(b.own, 140);
        if (own.length < 4) return no("own", "own");
        if (own.length > 140 || LINKS.test(own) || RUDE.test(own) || /\d[\d\s.-]{6,}\d/.test(own)) return no("own", "ownReal");
        person.own = own;
      }
    }
  }
  if (name.length < 2 || !/\p{L}/u.test(name)) return no("name", "name");
  if (name.length > 40 || LINKS.test(name) || RUDE.test(name) || /\d{4}/.test(name)) return no("name", "nameReal");
  if (gym.length > 50 || LINKS.test(gym) || RUDE.test(gym) || /\d{6}/.test(gym)) return no("gym", "gymReal");
  if (kind === "watch") return { person };
  const said = String(b.weight ?? "").trim(), kilos = Number(said.replace(",", ".").replace(/\s*kg$/i, ""));
  if (said || kind === "compete") { if (!(kilos >= 10 && kilos <= 250)) return no("weight", "weight"); person.weight = Math.round(kilos * 10) / 10; }
  const phone = tidy(b.phone, 24), count = phone.replace(/\D/g, "").length;
  if (!/^[+\d(][\d\s().-]*$/.test(phone) || count < 8 || count > 15) return no("phone", "phone");
  person.phone = phone;
  return { person };
}
