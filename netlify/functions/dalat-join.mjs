// Adds one person to the Da Lat Superfights list. The form is on /da-lat-superfights/#join.
import { CLOSES, check, join, json, read, sameSite, shown } from "../lib/dalat.mjs";

const FULL = 1500;
const same = (a, b) => a.toLocaleLowerCase("vi") === b.toLocaleLowerCase("vi");

export default async (req, context) => {
  if (!sameSite(req)) return json({ error: "Please use the form on zaccrush.com." }, 403);
  if (Date.now() > CLOSES) return json({ error: "Sign-up is closed. The event is over." }, 410);
  let body;
  try { const t = await req.text(); if (t.length > 2000) throw 0; body = JSON.parse(t); if (!body || typeof body !== "object") throw 0; } catch { return json({ error: "Please try again." }, 400); }
  if (body.website) return json({ people: [] });                       // a box people can't see; only robots fill it in
  const { person, error, field } = check(body);
  if (error) return json({ error, field }, 422);
  try {
    const list = await read(context);
    if (list.length >= FULL) return json({ error: "The list is full. Message Zac on WhatsApp." }, 409);
    // Tapping twice shouldn't add you twice. A parent may sign up several children.
    if (!person.minor && list.some((p) => !p.minor && same(p.name, person.name) && same(p.gym, person.gym) && p.kind === person.kind)) return json({ people: shown(list) });
    return json({ people: shown(await join(context, person)) }, 201);
  } catch (e) { console.error(e); return json({ error: "That didn’t save. Please try again." }, 502); }
};
export const config = { path: "/api/dalat/join", method: "POST", rateLimit: { windowLimit: 20, windowSize: 60, aggregateBy: ["ip", "domain"] } };
