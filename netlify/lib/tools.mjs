// Two counts for the free tools (/fight-poster-maker/, /website-cost-calculator/): posters saved and sums done. A number each and nothing else.
// Nothing about the visitor is kept: no address, no name, no words, no photo. The counts are what a sponsor of a tool is shown.
import { getStore } from "./blobs.mjs";

export const TOOLS = ["poster", "cost"], SINCE = "2026-12-27";
// The first poster and the first sum on the live site were the test on the day it opened. They are left out, so the numbers shown are visitors only.
const TESTS = { poster: 1, cost: 1 }, shown = (context, tool, n) => Math.max(0, n - (context?.deploy?.context === "production" ? TESTS[tool] || 0 : 0));
// Test deploys keep their own counts, so trying a tool there never moves the real ones.
const open = (context) => getStore({ name: "tools" + (context?.deploy?.context === "production" ? "" : "-test"), consistency: "strong" });

export async function counts(context) {
  const s = open(context), out = { since: SINCE };
  await Promise.all(TOOLS.map(async (t) => { out[t] = shown(context, t, Number(await s.get(t, { type: "json" }).catch(() => 0)) || 0); }));
  return out;
}
// One more. The write only goes through if nobody else has written since we read, so two people saving in the same second both count.
export async function add(context, tool) {
  const s = open(context);
  for (let i = 0; i < 10; i++) {
    const now = await s.getWithMetadata(tool, { type: "json" }), n = (Number(now?.data) || 0) + 1;
    const done = await s.setJSON(tool, n, now ? { onlyIfMatch: now.etag } : { onlyIfNew: true });
    if (done?.modified) return shown(context, tool, n);
    await new Promise((go) => setTimeout(go, 20 + Math.random() * 60 * (i + 1)));   // somebody else got in first: wait a moment and read again
  }
  throw new Error("busy");
}
