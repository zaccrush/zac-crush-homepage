// The Da Lat Superfights wall, as everyone may see it: challenges, matches and who's in.
import { json, read, shown, tally } from "../lib/dalat.mjs";

export default async (req, context) => {
  try { const [list, n] = await Promise.all([read(context), tally(context)]); return json(shown(list, n)); }
  catch (e) { console.error(e); return json({ code: "down" }, 502); }
};
export const config = { path: "/api/dalat", method: "GET", rateLimit: { windowLimit: 1200, windowSize: 60, aggregateBy: ["ip", "domain"] } };
