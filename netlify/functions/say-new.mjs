// A comment or a suggestion from a visitor. It waits for Zac's yes. No account, no email, and nothing about the visitor is kept.
import { body, json, sameSite } from "../lib/dalat.mjs";
import { add, check } from "../lib/say.mjs";

const AGAIN = "That didn’t send. Your words are still here, so try again.";
export default async (req, context) => {
  if (!sameSite(req)) return json({ error: AGAIN }, 403);
  let b; try { b = await body(req); } catch { return json({ error: AGAIN }, 400); }
  if (b.website) return json({ id: "00000000" }, 201);                 // a box people can't see; only robots fill it in
  const { say, field, error } = check(b); if (error) return json({ field, error }, 422);
  try {
    const id = await add(context, say);
    return id ? json({ id }, 201) : json({ error: "The box is full right now. Zac has some reading to do. Try again tomorrow." }, 409);
  } catch (e) { console.error(e); return json({ error: AGAIN }, 502); }
};
export const config = { path: "/api/say/new", method: "POST", rateLimit: { windowLimit: 20, windowSize: 60, aggregateBy: ["ip", "domain"] } };
