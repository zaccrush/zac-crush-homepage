// "One more poster was saved" or "the sums were done once more". That is all a tool ever sends: which tool, and nothing about who.
import { body, json, sameSite } from "../lib/dalat.mjs";
import { TOOLS, add } from "../lib/tools.mjs";

export default async (req, context) => {
  if (!sameSite(req)) return json({ error: "again" }, 403);
  let b; try { b = await body(req); } catch { return json({ error: "again" }, 400); }
  if (!TOOLS.includes(b.tool)) return json({ error: "again" }, 400);
  try { return json({ tool: b.tool, n: await add(context, b.tool) }); } catch (e) { console.error(e); return json({ error: "again" }, 502); }
};
// A page counts once every 20 seconds at most, so 30 a minute is a whole gym on one Wi-Fi making posters and still stops somebody running the number up.
export const config = { path: "/api/tools/made", method: "POST", rateLimit: { windowLimit: 30, windowSize: 60, aggregateBy: ["ip", "domain"] } };
