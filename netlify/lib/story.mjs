// Requests for a website from /websites/, and from sponsors and investors on /sponsor/. Kept in Netlify Blobs; only Zac reads them, on /website-desk, which opens with his private link.
// When somebody asks, his Telegram gets a message, once he has connected a bot on that page. The bot's token lives in the store, never in this repo.
import { createHash, timingSafeEqual } from "node:crypto";
import { getStore } from "./blobs.mjs";
import { newId, tidy } from "./dalat.mjs";
import KINDS from "./story-kinds.mjs";

// SHA-256 of the key in Zac's private link. The key itself (192 random bits) is only in his link.
const ZAC = "c618a5dfbe1969e849733630def5f2315f9e893573abedd34b0bee287aa8fc2f";
export const TIERS = { page: "The page", story: "The story", film: "The film", unsure: "Not sure yet", rescue: "Control back" };
export const EXTRAS = { lang: "A second language", form: "A sign-up form", answers: "Ten answer pages", day: "Another day of filming", rush: "Ahead of other work" };
export { KINDS };
// What a sponsor or an investor can tick. The words on the page are in _build/data/sponsor_text.py, in both languages; these are for Zac's page and his alerts. Don't rename a key.
export const WANTS = { gym: "Da Lat: the gym wall", match: "Da Lat: a match", title: "Da Lat: the whole event", partner: "All year, category partner", presenting: "All year, presenting partner", show: "A show", other: "Something else",
  "invest-event": "Invest: fund an event or a show", "invest-company": "Invest: come into Crush Combat" };
const FULL = 600;                                                      // more than this unread, and the form says to message him instead

// Test deploys keep their own list, so trying the form never touches the real one.
const open = (context) => getStore({ name: "story" + (context?.deploy?.context === "production" ? "" : "-test"), consistency: "strong" });

export function isZac(req) {
  const given = (req.headers.get("authorization") || "").replace(/^Bearer /, "");
  return timingSafeEqual(createHash("sha256").update(given).digest(), Buffer.from(ZAC, "hex"));
}

const digits = (x) => x.replace(/\D/g, "").length;
const reachable = (x) => REACH.test(x) && (!/^@?[\w.]+$/.test(x) || /[a-z]/i.test(x) || digits(x) >= 7);
const REACH = /^[^\s@]+@[^\s@]+\.[^\s@]+$|^@?[\w.]{3,40}$|^\+?[\d\s().-]{7,24}$/;   // an email, a handle or a phone number
export function check(b) {
  const no = (field, error) => ({ field, error });
  const name = tidy(b.name, 60), reach = tidy(b.reach, 80), link = tidy(b.link, 160);
  const story = String(b.story ?? "").normalize("NFC").replace(/\r/g, "").replace(/[^\S\n]+/g, " ").replace(/\n{3,}/g, "\n\n").trim();
  const tier = Object.hasOwn(TIERS, b.tier) ? b.tier : "unsure";
  const extras = Array.isArray(b.extras) ? [...new Set(b.extras.filter((x) => Object.hasOwn(EXTRAS, x)))] : [];
  const kind = typeof b.kind === "string" && Object.hasOwn(KINDS, b.kind) ? b.kind : "";                      // who it's for; empty when an older page sent it
  const goals = kind && Array.isArray(b.goals) ? [...new Set(b.goals.filter((x) => typeof x === "string" && Object.hasOwn(KINDS[kind].goals, x)))] : [];
  if (name.length < 2 || name.length > 60) return no("name", "Tell me your name.");
  if (!reachable(reach)) return no("reach", "Give me a WhatsApp number, an email or a Telegram name, so I can answer.");
  if (link.length > 160) return no("link", "That link is too long.");
  if (story.length > 600) return no("story", "Keep it under 600 characters. We’ll talk about the rest.");
  return { lead: { name, reach, tier, extras, ...(kind ? { kind } : {}), ...(goals.length ? { goals } : {}), ...(link ? { link } : {}), ...(story ? { story } : {}) } };
}

// A sponsor or an investor. The page has its own words for each mistake, in its own language, so only the name of the box matters here.
export function checkSponsor(b) {
  const no = (field) => ({ field, error: "Have another look at that box." });
  const name = tidy(b.name, 60), biz = tidy(b.biz, 60), reach = tidy(b.reach, 80), link = tidy(b.link, 160);
  const story = String(b.story ?? "").normalize("NFC").replace(/\r/g, "").replace(/[^\S\n]+/g, " ").replace(/\n{3,}/g, "\n\n").trim().slice(0, 600);
  const want = Array.isArray(b.want) ? [...new Set(b.want.filter((x) => typeof x === "string" && Object.hasOwn(WANTS, x)))] : [];
  if (name.length < 2 || name.length > 60) return no("name");
  if (!reachable(reach)) return no("reach");
  if (link.length > 160) return no("link");
  return { lead: { about: "sponsor", name, reach, want, lang: b.lang === "vi" ? "vi" : "en", ...(biz ? { biz: biz.slice(0, 60) } : {}), ...(link ? { link } : {}), ...(story ? { story } : {}) } };
}

export async function read(context) {
  const s = open(context), { blobs } = await s.list({ prefix: "l/" });
  const all = await Promise.all(blobs.map(async ({ key }) => { const v = await s.get(key, { type: "json" }).catch(() => null); return v && { key, id: key.slice(key.lastIndexOf("-") + 1), ...v }; }));
  return all.filter(Boolean).sort((a, b) => (a.key < b.key ? 1 : -1));
}
export async function add(context, lead) {
  const list = await read(context), low = (x) => String(x || "").toLowerCase();
  const twin = list.find((x) => low(x.name) === low(lead.name) && low(x.reach) === low(lead.reach) && Date.now() - Date.parse(x.at) < 600000);
  if (twin) return { id: twin.id, twin: true };                        // a double tap, or somebody trying again on a bad connection
  if (list.filter((x) => !x.done).length >= FULL) return { id: null };
  const id = newId(); await open(context).setJSON(`l/${Date.now().toString(36).padStart(9, "0")}-${id}`, { at: new Date().toISOString(), ...lead });
  return { id };
}
export async function act(context, b) {
  const s = open(context), p = (await read(context)).find((x) => x.id === b.id); if (!p) return;
  const { key, id, ...rest } = p;
  if (b.act === "delete") return s.delete(key);
  if (b.act === "done") return s.setJSON(key, { ...rest, done: !rest.done });
}

// What a request looks like as a message. Plain text, so nothing somebody typed can turn into a link or a command.
export function words(p) {
  if (p.about === "sponsor") return [p.want.some((x) => x.startsWith("invest")) ? "New investor request" : "New sponsor request", "", p.name + (p.biz ? ", " + p.biz : ""), "Reach: " + p.reach, ...(p.want.length ? ["Wants: " + p.want.map((x) => WANTS[x]).join(", ")] : []),
    ...(p.lang === "vi" ? ["Wrote from the Vietnamese page"] : []), ...(p.link ? ["Link: " + p.link] : []), ...(p.story ? ["", p.story] : [])].join("\n");
  return ["New website request", "", p.name, "Reach: " + p.reach, ...(p.kind ? ["For: " + KINDS[p.kind].name.toLowerCase()] : []), ...(p.goals?.length ? ["Goals: " + p.goals.map((x) => KINDS[p.kind].goals[x].toLowerCase()).join(", ")] : []), "Wants: " + TIERS[p.tier] + (p.extras?.length ? " + " + p.extras.map((x) => EXTRAS[x]).join(", ") : ""),
    ...(p.link ? ["Link: " + p.link] : []), ...(p.story ? ["", p.story] : [])].join("\n");
}

// Telegram. Zac makes a bot with @BotFather, pastes its token on his page, sends the bot a message, and the page finds him.
const TG = "https://api.telegram.org/bot";
const tg = async (token, method, body) => {
  const r = await fetch(`${TG}${token}/${method}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body || {}), signal: AbortSignal.timeout(8000) });
  const d = await r.json().catch(() => ({})); if (!d.ok) throw new Error(d.description || "Telegram said no"); return d.result;
};
export const alerts = async (context) => (await open(context).get("cfg", { type: "json" }).catch(() => null)) || {};
export const shownAlerts = (c) => ({ bot: c.bot || "", on: Boolean(c.token && c.chat) });   // the token never leaves the server
export async function setToken(context, token) {
  if (!/^\d{6,12}:[\w-]{30,50}$/.test(token)) throw new Error("That doesn’t look like a bot token. Copy the whole line BotFather gave you.");
  const me = await tg(token, "getMe"); await open(context).setJSON("cfg", { token, bot: me.username }); return { bot: me.username, on: false };
}
export async function findChat(context) {
  const c = await alerts(context); if (!c.token) throw new Error("Paste the bot token first.");
  const ups = await tg(c.token, "getUpdates", { allowed_updates: ["message"] });
  const m = ups.map((u) => u.message).filter((x) => x?.chat?.type === "private").pop();
  if (!m) throw new Error(`I can’t see a message yet. Open @${c.bot} in Telegram, press Start, then try again.`);
  await open(context).setJSON("cfg", { ...c, chat: m.chat.id });
  await tg(c.token, "sendMessage", { chat_id: m.chat.id, text: "Alerts are on. Every website, sponsor and investor request from zaccrush.com will land here." });
  return { bot: c.bot, on: true };
}
export async function stopAlerts(context) { await open(context).delete("cfg"); return { bot: "", on: false }; }
export async function tell(context, lead) {
  try { const c = await alerts(context); if (c.token && c.chat) await tg(c.token, "sendMessage", { chat_id: c.chat, text: words(lead), disable_web_page_preview: true }); }
  catch (e) { console.error("telegram:", e.message); }                // the request is saved either way
}
