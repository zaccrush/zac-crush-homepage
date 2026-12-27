// "I’d watch this" on a Da Lat Superfights challenge. For fun, not an election: one tap per phone.
import { CLOSES, body, isId, isShot, json, read, sameSite, vote } from "../lib/dalat.mjs";

export default async (req, context) => {
  if (!sameSite(req)) return json({ code: "again" }, 403);
  if (Date.now() > CLOSES) return json({ code: "closed" }, 410);
  let b; try { b = await body(req); } catch { return json({ code: "again" }, 400); }
  if (!isId(String(b.id)) || !/^[0-9a-z]{16}$/.test(String(b.voter))) return json({ code: "again" }, 400);
  try {
    if (!(await read(context)).some((p) => p.id === b.id && isShot(p) && !p.hidden)) return json({ code: "gone" }, 404);
    return json({ id: b.id, votes: await vote(context, b.id, b.voter, b.yes === true) });
  } catch (e) { console.error(e); return json({ code: "again" }, 502); }
};
export const config = { path: "/api/dalat/vote", method: "POST", rateLimit: { windowLimit: 400, windowSize: 60, aggregateBy: ["ip", "domain"] } };
