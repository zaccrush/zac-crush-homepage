// Somebody asks for a website on /websites/#start, or about sponsoring or investing on /sponsor/. Saved for Zac's private page, and his Telegram hears about it if he has connected a bot there.
import { body, json, sameSite } from "../lib/dalat.mjs";
import { add, check, checkSponsor, tell } from "../lib/story.mjs";

const AGAIN = "That didn’t send. Your words are still here, so try again, or message me.";
export default async (req, context) => {
  if (!sameSite(req)) return json({ error: AGAIN }, 403);
  let b; try { b = await body(req); } catch { return json({ error: AGAIN }, 400); }
  if (b.website) return json({ ok: true }, 201);                       // a box people can't see; only robots fill it in
  const { lead, field, error } = b.about === "sponsor" ? checkSponsor(b) : check(b); if (error) return json({ field, error }, 422);
  try {
    const { id, twin } = await add(context, lead);
    if (!id) return json({ error: "My list is full right now. Message me on WhatsApp instead." }, 409);
    if (!twin) await tell(context, lead);
    return json({ ok: true, ...(context?.deploy?.context === "production" ? {} : { test: true }) }, 201);
  } catch (e) { console.error(e); return json({ error: AGAIN }, 502); }
};
export const config = { path: "/api/story/new", method: "POST", rateLimit: { windowLimit: 10, windowSize: 60, aggregateBy: ["ip", "domain"] } };
