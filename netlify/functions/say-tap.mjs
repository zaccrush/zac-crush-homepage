// Respect, Haha and Take me with you on a day, and "Do it" on a suggestion. For fun, not an election: one tap per phone.
import { body, json, sameSite } from "../lib/dalat.mjs";
import { isTap, read, tap } from "../lib/say.mjs";

export default async (req, context) => {
  if (!sameSite(req)) return json({ error: "again" }, 403);
  let b; try { b = await body(req); } catch { return json({ error: "again" }, 400); }
  const on = String(b.on), kind = String(b.kind);
  if (!isTap(on, kind) || !/^[0-9a-z]{16}$/.test(String(b.voter))) return json({ error: "again" }, 400);
  try {
    if (kind === "up" && !(await read(context)).some((p) => p.id === on && p.ok)) return json({ error: "gone" }, 404);
    return json({ on, kind, n: await tap(context, on, kind, b.voter, b.yes === true) });
  } catch (e) { console.error(e); return json({ error: "again" }, 502); }
};
export const config = { path: "/api/say/tap", method: "POST", rateLimit: { windowLimit: 200, windowSize: 60, aggregateBy: ["ip", "domain"] } };
