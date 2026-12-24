// Who has signed up for Da Lat Superfights, as everyone may see it.
import { json, read, shown } from "../lib/dalat.mjs";

export default async (req, context) => {
  try { return json({ people: shown(await read(context)) }); }
  catch (e) { console.error(e); return json({ error: "The list isn’t loading right now." }, 502); }
};
export const config = { path: "/api/dalat", method: "GET", rateLimit: { windowLimit: 90, windowSize: 60, aggregateBy: ["ip", "domain"] } };
