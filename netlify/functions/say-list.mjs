// The comments, suggestions and reactions everyone may see. Kept for a few seconds at Netlify's edge, so a busy day doesn't open the list for every visitor.
import { json } from "../lib/dalat.mjs";
import { read, shown, tally } from "../lib/say.mjs";

export default async (req, context) => {
  try {
    const [list, n] = await Promise.all([read(context), tally(context)]);
    return Response.json(shown(list, n), { headers: { "Cache-Control": "public, max-age=0, must-revalidate", "Netlify-CDN-Cache-Control": "public, s-maxage=15, stale-while-revalidate=60", "X-Robots-Tag": "noindex" } });
  } catch (e) { console.error(e); return json({ error: "down" }, 502); }
};
export const config = { path: "/api/say", method: "GET", rateLimit: { windowLimit: 600, windowSize: 60, aggregateBy: ["ip", "domain"] } };
