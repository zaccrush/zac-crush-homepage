// How many posters have been saved and how many times the sums have been done, for the line on each tool and for anyone who wants to check. Kept for five minutes.
import { counts } from "../lib/tools.mjs";

export default async (req, context) => {
  try { return Response.json(await counts(context), { headers: { "Cache-Control": "public, max-age=300", "X-Robots-Tag": "noindex" } }); }
  catch (e) { console.error(e); return Response.json({ error: "again" }, { status: 502, headers: { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } }); }
};
export const config = { path: "/api/tools/count", method: "GET", rateLimit: { windowLimit: 300, windowSize: 60, aggregateBy: ["ip", "domain"] } };
