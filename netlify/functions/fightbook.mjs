// FightBook MMA's newest stories, plus any that name Zac Crush or The Jungle Grind, from their site's public WordPress feed.
// The page already holds a saved list, so if this ever fails nothing on the page breaks.
const API = "https://www.fightbookmma.com/wp-json/wp/v2/posts";
// Their gambling, casino, games, business and general sports sections stay off Zac's page.
const SKIP = [29168, 38726, 29223, 34383, 32755, 29151];
const BETS = /\b(odds|bets?|betting|casino|sportsbook|lottery|poker|slots?|gambling)\b/i;
const TAGS = [[34430, "KF Arena"], [33994, "UFC"], [34182, "ONE Championship"], [29150, "Bare knuckle"], [2036, "Muay Thai"], [132, "Kickboxing"], [29844, "Jiu-jitsu"], [15179, "Karate"], [5822, "Wrestling"], [78, "Boxing"], [88, "MMA"]];
const NAMED = { "&amp;": "&", "&lt;": "<", "&gt;": ">", "&quot;": '"', "&nbsp;": " " };
const text = (s) => s.replace(/<[^>]+>/g, " ").replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&(amp|lt|gt|quot|nbsp);/g, (m) => NAMED[m]).replace(/\s+/g, " ").trim();
const story = (p) => ({ title: text(p.title.rendered), link: p.link, date: p.date.slice(0, 10), tag: (TAGS.find(([id]) => p.categories.includes(id)) || [0, "Combat sports"])[1] });
const ours = (p) => /^https:\/\/www\.fightbookmma\.com\//.test(p.link);

async function posts(query) {
  const r = await fetch(API + "?" + new URLSearchParams(query), { signal: AbortSignal.timeout(8000) });
  if (!r.ok) throw new Error("FightBook answered " + r.status);
  return (await r.json()).filter(ours);
}
// Their search matches loose words, so read each story and keep it only if the full name is in it.
async function naming(words, name) {
  const found = await posts({ search: words, per_page: 40, _fields: "date,link,title,categories,content" });
  return found.filter((p) => name.test(text(p.title.rendered + " " + p.content.rendered))).map(story);
}

export default async () => {
  try {
    const [latest, zac, jungle] = await Promise.all([
      posts({ per_page: 20, categories_exclude: SKIP.join(), _fields: "date,link,title,categories" }),
      naming("zac crush", /\bZac\s+Crush\b/i), naming("jungle grind", /\bJungle\s+Grind\b/i),
    ]);
    const fresh = latest.map(story).filter((s) => !BETS.test(s.title)).slice(0, 6);
    if (!fresh.length) throw new Error("empty feed");
    return Response.json({ latest: fresh, zac, jungle }, { headers: {
      "Cache-Control": "public, max-age=300",
      "Netlify-CDN-Cache-Control": "public, durable, s-maxage=1800, stale-while-revalidate=86400",
    } });
  } catch (e) {
    return Response.json({ error: String(e.message || e) }, { status: 502, headers: { "Cache-Control": "no-store" } });
  }
};

export const config = { path: "/api/fightbook" };
