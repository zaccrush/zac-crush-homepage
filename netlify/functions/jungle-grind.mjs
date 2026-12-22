// The newest uploads from The Jungle Grind's YouTube channel, from the channel's public feed.
// The page already holds a saved list, so if this ever fails nothing on the page breaks.
const FEED = "https://www.youtube.com/feeds/videos.xml?channel_id=UCSsgHh7QJRJZFD9Rp3LqFVQ";
const text = (s) => s.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, "&").trim();

export default async () => {
  try {
    const r = await fetch(FEED, { signal: AbortSignal.timeout(6000) });
    if (!r.ok) throw new Error("feed answered " + r.status);
    const videos = [...(await r.text()).matchAll(/<entry>([\s\S]*?)<\/entry>/g)].map(([, e]) => {
      const pick = (re) => (e.match(re) || [])[1] || "";
      return { id: pick(/<yt:videoId>([\w-]{11})<\/yt:videoId>/), title: text(pick(/<title>([\s\S]*?)<\/title>/)), date: pick(/<published>([^<]+)<\/published>/) };
    }).filter((v) => v.id && v.title).slice(0, 12);
    if (!videos.length) throw new Error("empty feed");
    return Response.json(videos, { headers: {
      "Cache-Control": "public, max-age=300",
      "Netlify-CDN-Cache-Control": "public, durable, s-maxage=1800, stale-while-revalidate=86400",
    } });
  } catch (e) {
    return Response.json({ error: String(e.message || e) }, { status: 502, headers: { "Cache-Control": "no-store" } });
  }
};

export const config = { path: "/api/jungle-grind" };
