// The weekly email form on the homepage (#weekly). Passes a sign-up to The Jungle Grind's own form, which saves it and hands it to Kit, so both sites feed one list. Nothing is stored here.
// On a test copy it knocks on the same door with the "robots only" box filled in: that proves the connection, and nothing is saved.
import { json, sameSite } from "../lib/dalat.mjs";

const LIST = "https://thejunglegrind.com/api/subscribe", GUIDE = "https://thejunglegrind.com/guides/train-in-cambodia.pdf";
const clip = (v, n) => (typeof v === "string" ? v.trim().slice(0, n) : "");

export default async (req, context) => {
  if (!sameSite(req)) return json({ error: "Not allowed." }, 403);
  let b; try { const t = await req.text(); b = t.length > 2000 ? null : JSON.parse(t); } catch { b = null; }
  if (!b || typeof b !== "object") return json({ error: "That isn’t a form." }, 400);
  if (b.website) return json({ guide: GUIDE });                          // a box people can't see; only robots fill it in
  const email = clip(b.email, 160), live = context?.deploy?.context === "production";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ error: "Check the email." }, 422);
  try {
    const r = await fetch(LIST, { method: "POST", headers: { "Content-Type": "application/json" }, signal: AbortSignal.timeout(8000),
      body: JSON.stringify({ email, name: clip(b.name, 80), page: "zaccrush.com" + clip(b.page, 60), website: live ? "" : "test copy" }) });
    const d = await r.json().catch(() => ({}));
    if (!r.ok || !d.ok) throw new Error("list answered " + r.status);
    return json({ guide: GUIDE, ...(live ? {} : { test: true }) }, live ? 201 : 200);
  } catch (e) { console.error(e); return json({ error: "Try again." }, 502); }
};
export const config = { path: "/api/newsletter", method: "POST", rateLimit: { windowLimit: 10, windowSize: 60, aggregateBy: ["ip", "domain"] } };
