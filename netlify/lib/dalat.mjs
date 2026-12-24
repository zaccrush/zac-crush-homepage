// The Da Lat Superfights sign-up list: kept in Netlify Blobs, shared by the functions named dalat-*.
import { createHash, randomUUID, timingSafeEqual } from "node:crypto";
import { getStore } from "./blobs.mjs";

export const CLOSES = Date.parse("2027-02-21T00:00:00+07:00");        // the form shuts when the day is over
const FORGET = Date.parse("2027-03-22T00:00:00+07:00");               // 30 days after the event, phone numbers are deleted
// SHA-256 of the organiser link's key. The key itself (192 random bits) is only in Zac's link, never in this repo.
const ORGANISER = "5c4e326f9874ac14770a552369d62dfcc8a76f5677e325efa1fe039c3c2a3075";

// Test deploys keep their own list, so trying the form never touches the real one.
const store = (context) => getStore({ name: context?.deploy?.context === "production" ? "dalat-2027" : "dalat-2027-test", consistency: "strong" });
export const json = (body, status = 200) => Response.json(body, { status, headers: { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } });

// Each person is a record of their own ("p/<time>-<id>"), so people signing up at the same moment can't overwrite each other.
// Hiding someone adds "hide/<key>". "index" is only a copy that saves opening every record; read() repairs it whenever it's behind.
export async function read(context, add) {
  const s = store(context), [{ blobs }, index] = await Promise.all([s.list(), s.get("index", { type: "json" }).catch(() => null)]);
  const keys = blobs.map((b) => b.key), have = index || {}, off = new Set(keys.filter((k) => k.startsWith("hide/")).map((k) => k.slice(5)));
  const ids = keys.filter((k) => k.startsWith("p/")); if (add && !ids.includes(add.id)) ids.push(add.id);
  const found = await Promise.all(ids.sort().map(async (id) => [id, add?.id === id ? add.person : have[id] || await s.get(id, { type: "json" })]));
  let people = found.filter(([, p]) => p);
  let behind = people.length !== Object.keys(have).length || people.some(([id]) => !have[id]);
  if (Date.now() > FORGET && people.some(([, p]) => p.phone)) {
    people = people.map(([id, { phone, ...p }]) => [id, p]); behind = true;
    await Promise.all(people.map(([id, p]) => s.setJSON(id, p)));
  }
  if (behind) await s.setJSON("index", Object.fromEntries(people)).catch((e) => console.error(e));
  return people.map(([id, p]) => ({ id, ...p, ...(off.has(id) ? { hidden: true } : {}) }));
}
export async function join(context, person) {
  const at = new Date().toISOString(), id = `p/${at}-${randomUUID()}`, record = { at, ...person };
  await store(context).setJSON(id, record);
  return read(context, { id, person: record });
}
export async function act(context, id, what) {
  const s = store(context);
  if (!/^p\/[\w:.-]+$/.test(id) || !(await s.get(id))) return read(context);
  if (what === "hide") await s.setJSON("hide/" + id, 1);
  else if (what === "show") await s.delete("hide/" + id);
  else if (what === "delete") { await s.delete(id); await s.delete("hide/" + id); }
  return (await read(context)).filter((p) => what !== "delete" || p.id !== id);
}
// What everyone may see. Never a phone number, and for anyone under 18 no name and no weight.
export const shown = (list) => list.filter((p) => !p.hidden).map((p) => p.minor
  ? { young: true, gym: p.gym, kind: p.kind }
  : { name: p.name, gym: p.gym, kind: p.kind, ...(p.weight ? { weight: p.weight } : {}) });

export function isOrganiser(req) {
  const given = (req.headers.get("authorization") || "").replace(/^Bearer /, "");
  return timingSafeEqual(createHash("sha256").update(given).digest(), Buffer.from(ORGANISER, "hex"));
}
export const sameSite = (req) => { try { return new URL(req.headers.get("origin")).host === new URL(req.url).host; } catch { return false; } };

const LINKS = /https?:|www\.|\.(?:com|net|org|vn|io|ru|xyz|top|shop)\b|[<>{}\\@]/i;
const RUDE = /\b(fuck\w*|shit\w*|cunt\w*|bitch\w*|nigg\w*|fag\w*|porn\w*|casino|viagra|địt|đụ|lồn|cặc|đéo|đĩ)(?![\p{L}])/iu;
const tidy = (v, max) => String(v ?? "").normalize("NFC").replace(/[\p{Cc}\p{Cf}\p{Zl}\p{Zp}]/gu, "").replace(/\s+/g, " ").trim().slice(0, max + 1);

// Returns { person } or { error, field }.
export function check(b) {
  const minor = b.minor === true, kind = b.kind === "watch" ? "watch" : "compete";
  const name = tidy(b.name, 40), gym = tidy(b.gym, 50), phone = tidy(b.phone, 24), kilos = Number(String(b.weight ?? "").replace(",", ".").replace(/\s*kg$/i, ""));
  const no = (field, error) => ({ field, error });
  if (name.length < 2 || !/\p{L}/u.test(name)) return no("name", "Please type a name.");
  if (name.length > 40) return no("name", "That name is too long. Use 40 letters or fewer.");
  if (LINKS.test(name) || RUDE.test(name) || /\d{4}/.test(name)) return no("name", "Please use a real name.");
  if (gym.length > 50) return no("gym", "Please shorten the gym’s name.");
  if (LINKS.test(gym) || RUDE.test(gym) || /\d{6}/.test(gym)) return no("gym", "Please use your gym’s name.");
  const person = { name, gym, kind, minor };
  if (kind === "compete") {
    if (String(b.weight ?? "").trim() && !(kilos >= 10 && kilos <= 250)) return no("weight", "Type the weight in kilos, like 65.");
    if (kilos) person.weight = Math.round(kilos * 10) / 10;
    const digits = phone.replace(/\D/g, "");
    if (!/^[+\d][\d\s().-]*$/.test(phone) || digits.length < 8 || digits.length > 15) return no("phone", "Please check the phone number.");
    person.phone = phone;
  }
  return { person };
}
