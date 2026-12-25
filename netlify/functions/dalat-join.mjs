// Signs somebody up for Da Lat Superfights, puts their challenge on the wall, takes somebody's challenge, or signs up a child. The form is on /da-lat-superfights/#join.
import { CLOSES, body, check, isShot, join, json, read, same, sameName, samePhone, sameSite, shown, tally } from "../lib/dalat.mjs";

const FULL = 1500;

export default async (req, context) => {
  if (!sameSite(req)) return json({ code: "again" }, 403);
  if (Date.now() > CLOSES) return json({ code: "closed" }, 410);
  let b; try { b = await body(req); } catch { return json({ code: "again" }, 400); }
  if (b.website) return json({ shots: [], tapes: [], compete: 0, watch: 0, gyms: 0 });      // a box people can't see; only robots fill it in
  try {
    const [list, n] = await Promise.all([read(context), tally(context)]), { person: p, code, field } = check(b, list);
    if (code) return json({ code, field }, 422);
    let old = null;
    if (p.minor) {                                                     // a parent may sign up several children, so only a double tap counts as the same one
      const twin = list.find((x) => x.minor && same(x, p) && samePhone(x, p) && x.weight === p.weight && Date.now() - Date.parse(x.at) < 120000);
      if (twin) return json({ ...shown(list, n), id: twin.id });
    } else if (p.kind === "watch") {
      const twin = list.find((x) => x.kind === "watch" && same(x, p));
      if (twin) return json({ ...shown(list, n), id: twin.id });
    } else {                                                           // same name, same phone: this replaces what they sent before (a coach can still sign up several people from one phone)
      old = list.find((x) => x.kind === "compete" && !x.minor && sameName(x, p) && samePhone(x, p) && (p.takes ? x.takes === p.takes : isShot(x)));
      if (old && (old.match || list.some((x) => x.match === old.id))) return json({ code: "locked", field: "" }, 409);
    }
    if (!old && list.length >= FULL) return json({ code: "full", field: "" }, 409);
    const done = await join(context, p, old);
    return json({ ...shown(done.list, n), id: done.id }, 201);
  } catch (e) { console.error(e); return json({ code: "again" }, 502); }
};
export const config = { path: "/api/dalat/join", method: "POST", rateLimit: { windowLimit: 20, windowSize: 60, aggregateBy: ["ip", "domain"] } };
