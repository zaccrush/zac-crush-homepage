// Comments, suggestions and reactions on Where is Zac today. Kept in Netlify Blobs, shared by the functions named say-*.
// Nothing somebody writes is public until Zac says yes on his private page. Taps on Respect, Haha and Take me with you count at once.
import { createHash, timingSafeEqual } from "node:crypto";
import { getStore } from "./blobs.mjs";
import { RUDE, isId, newId, tidy } from "./dalat.mjs";

// SHA-256 of the key in Zac's private link. The key itself (192 random bits) is only in his link, never in this repo.
const ZAC = "6a3279cf0228a09b059794da3e09ca0bf1c2bcc895f2bbfce2f25794092c0d7a";
const LINKS = /https?:|www\.|[\w-]\.(?:com|net|org|vn|io|ru|xyz|top|shop|info|biz)\b|[<>{}\\]/i;
export const REACTS = ["respect", "haha", "take"], STATES = ["on", "done"];
const FULL = 400;                                                      // more than this waiting for a yes, and the box shuts until he has read some

// Test deploys keep their own list, so trying it never touches the real one.
const open = (context, name) => getStore({ name: name + (context?.deploy?.context === "production" ? "" : "-test"), consistency: "strong" });
const words = (context) => open(context, "say"), taps = (context) => open(context, "say-taps");

// "c/<time>-<id>" is what somebody wrote; "z/<id>" is what Zac decided about it: { ok, reply, state }. One record each, so nobody overwrites anybody.
// "index" is only a copy that saves opening every record. Each entry carries the record's etag, so read() sees which ones have changed.
export async function read(context) {
  const s = words(context), [{ blobs }, index] = await Promise.all([s.list(), s.get("index", { type: "json" }).catch(() => null)]);
  const have = index || {}, now = blobs.filter((b) => b.key !== "index");
  let behind = now.length !== Object.keys(have).length;
  const all = Object.fromEntries((await Promise.all(now.map(async ({ key, etag }) => {
    if (have[key]?.[0] === etag) return [key, have[key]];
    behind = true; const v = await s.get(key, { type: "json" }).catch(() => null); return [key, v && [etag, v]];
  }))).filter(([, v]) => v));
  if (behind) await s.setJSON("index", all).catch((e) => console.error(e));
  return Object.keys(all).filter((k) => k.startsWith("c/")).sort().reverse().map((key) => { const id = key.slice(key.lastIndexOf("-") + 1); return { id, key, ...all[key][1], ...(all["z/" + id]?.[1] || {}) }; });
}

export const isDay = (d) => /^20\d\d-\d\d-\d\d(-\d)?$/.test(d) && Date.parse(d.slice(0, 10)) < Date.now() + 864e5;
export function check(b) {
  const text = String(b.text ?? "").normalize("NFC").replace(/\r/g, "").replace(/[^\S\n]+/g, " ").replace(/ ?\n ?/g, "\n").replace(/\n{3,}/g, "\n\n").replace(/[\p{Cf}\p{Zl}\p{Zp}]/gu, (c) => (c === "\u200d" ? c : "")).trim();
  const name = tidy(b.name, 30), kind = b.kind === "idea" ? "idea" : "comment", no = (field, error) => ({ field, error });
  if (text.length < 2) return no("text", kind === "idea" ? "Write your suggestion first." : "Write your comment first.");
  if (text.length > 500) return no("text", "That’s a bit long. Keep it under 500 characters.");
  if (LINKS.test(text)) return no("text", "Links don’t work here. Say it in words.");
  if (RUDE.test(text)) return no("text", "Keep it clean. Kids watch these with their parents.");
  if (/\d[\d\s().-]{7,}\d/.test(text)) return no("text", "Leave phone numbers out. Everyone can read this.");
  if (name.length > 30 || LINKS.test(name) || RUDE.test(name) || /\d{5}/.test(name)) return no("name", "Use a name or a nickname, up to 30 letters.");
  return { say: { text, ...(name ? { name } : {}), kind, ...(isDay(String(b.day)) ? { day: String(b.day) } : {}) } };
}
export async function add(context, say) {
  const list = await read(context), twin = list.find((x) => x.text === say.text && (x.name || "") === (say.name || "") && Date.now() - Date.parse(x.at) < 600000);
  if (twin) return twin.id;                                            // a double tap, or somebody trying again on a bad connection
  if (list.filter((x) => !x.ok).length >= FULL) return null;
  const id = newId(); await words(context).setJSON(`c/${Date.now().toString(36).padStart(9, "0")}-${id}`, { at: new Date().toISOString(), ...say }); return id;
}
export async function act(context, b) {
  const s = words(context), p = (await read(context)).find((x) => x.id === b.id); if (!p) return;
  const z = { ...(p.ok ? { ok: 1 } : {}), ...(p.reply ? { reply: p.reply } : {}), ...(p.state ? { state: p.state } : {}) };
  if (b.act === "delete") {
    const { blobs } = await taps(context).list({ prefix: b.id + "/" });
    await Promise.all([s.delete(p.key), s.delete("z/" + p.id), ...blobs.map((x) => taps(context).delete(x.key))]); return;
  }
  if (b.act === "ok") z.ok = 1; else if (b.act === "no") delete z.ok;
  else if (b.act === "reply") { const t = String(b.text ?? "").trim().slice(0, 500); if (t) { z.reply = t; z.ok = 1; } else delete z.reply; }
  else if (b.act === "state") { if (STATES.includes(b.state)) { z.state = b.state; z.ok = 1; } else delete z.state; }
  else return;
  await s.setJSON("z/" + p.id, z);
}

// Taps: one key per phone and thing ("<day>/respect/<phone's random number>", or "<suggestion>/up/<…>"), so two taps from one phone count once.
export async function tally(context) {
  const n = {}; for (const { key } of (await taps(context).list()).blobs) { const [on, kind] = key.split("/"); (n[on] ||= {})[kind] = (n[on][kind] || 0) + 1; } return n;
}
export async function tap(context, on, kind, voter, yes) {
  const s = taps(context), at = `${on}/${kind}/`, mine = async () => (await s.list({ prefix: at })).blobs.map((b) => b.key);
  if (yes) { if ((await mine()).length < 5000) await s.set(at + voter, "1"); } else await s.delete(at + voter);
  const now = new Set(await mine()); if (yes) now.add(at + voter); else now.delete(at + voter);
  return now.size;
}
export const isTap = (on, kind) => (kind === "up" ? isId(on) : isDay(on) && REACTS.includes(kind));

// What everyone may see: only what Zac has said yes to.
export function shown(list, n) {
  const days = Object.fromEntries(Object.entries(n).filter(([k]) => isDay(k)));
  return { says: list.filter((p) => p.ok).slice(0, 300).map(({ id, at, name, text, kind, day, reply, state }) => ({ id, at: at.slice(0, 10), name, text, kind, day, reply, state, ...(kind === "idea" ? { up: n[id]?.up || 0 } : {}) })), days };
}
export function isZac(req) {
  const given = (req.headers.get("authorization") || "").replace(/^Bearer /, "");
  return timingSafeEqual(createHash("sha256").update(given).digest(), Buffer.from(ZAC, "hex"));
}
