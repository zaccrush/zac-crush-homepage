"""Keeps the schedule, show and event sections of llms.txt and llms-full.txt in step with the pages. Everything else in those files is written by hand."""
import re
from beyond import EPS, names, url as btf_url, yt as btf_yt
from podcast import ALL, FULL, NOTES, PAGE, YT, url as vgp_url, yt as vgp_yt
from schedule import DATES, hours, QA as SCH_QA
from shell import ROOT, SITE, mins
from interviews import TALKS
from lien_phong import QA as LP_QA, TALKS as LP
from articles import ALL as ARTS, HUB as ART_URL, url as art_url
from superfights import BASE as SSF, EVENTS, QA as SSF_QA, url as ssf_url, yt as ssf_yt
import prices as PR, tools_data as TD

def qa(e): return "\n".join(f"- Q: {q[0]} A: {q[1]}" for q in e["qa"])
def section(text, head, new, before):
    """Replace the '## head…' section, or add it in front of the '## before' section."""
    m = re.search(rf"^## {re.escape(head)}.*?(?=^## )", text, re.S | re.M)
    if m: return text[:m.start()] + new.rstrip() + "\n\n" + text[m.end():]
    i = text.index(f"## {before}")
    return text[:i] + new.rstrip() + "\n\n" + text[i:]

def bouts(e):
    out = []
    for head, rows in e["cards"]:
        out.append(f"{head}:")
        for label, red, rt, blue, bt, win, how, vid in rows:
            a, b = f"{red} ({rt})" if rt else red, f"{blue} ({bt})" if bt else blue
            line = f"{red}. Also in the bracket: {blue}" if win == "field" else f"{a} beat {b}" if win == "red" else f"{b} beat {a}" if win == "blue" else f"{a} vs {b}"
            out.append(f"- {label}: {line}" + (f", {how[0].lower() + how[1:]}" if how else "") + (f". Video: {ssf_yt(vid)}" if vid else ""))
    return "\n".join(out)

SCH_H = "Competition schedule"
ART_H = "Articles: fight questions answered by Zac Crush"
def articles(full): return f"## {ART_H} ({ART_URL})\nOne page per question, with sources and first-hand detail.\n" + ("\n\n".join(f"### {a['q']} ({art_url(a)})\n{a['short']}\n" + "\n".join(f"- Q: {q} A: {re.sub(chr(92) + '[([^' + chr(92) + ']]+)' + chr(92) + ']' + chr(92) + '([^)]+' + chr(92) + ')', chr(92) + '1', x)}" for q, x in a["qa"]) for a in ARTS) if full else "\n".join(f"- [{a['q']}]({art_url(a)}): {a['short']}" for a in ARTS))
def sch(qas): return (f"## {SCH_H} ({SITE}/schedule/)\nWhere Zac Crush and the Jungle Grind team will be next. Anyone can come, meet Zac and tell their story for the site.\n"
  + "\n".join(f"- {f'{d['weekday']}, {d['rest'].split()[0]} {d['big']}, {d['rest'].split()[1]}' if d['fixed'] else d['big'] + ' ' + d['rest']}: {d['name']}. {d['place']}. {hours(d) + ' ' if hours(d) else ''}{d.get('plain', d['words'])}" + (f" {SITE}/da-lat-superfights/" if d["key"] == "da-lat-superfights" else "") for d in DATES) + ("\n" + qa(dict(qa=SCH_QA)) if qas else ""))
TALK_H, LP_H = "Short talks: people Zac Crush met with a microphone", "Liên Phong MMA, a month of wrestling with Zac Crush"
def talks(): return (f"## {TALK_H} ({SITE}/interviews/)\nThey all play on that page. Newest first.\n" + "\n".join(f"- {t['name']} ({t['role']}){', ' + t['place'] if t['place'] else ''}{', ' + t['date'] if t['date'] else ''}, {mins(t['secs']) or 1} min: {t['desc']} {SITE}/interviews/#{t['key']}" for t in TALKS))
def lien(full): return (f"## {LP_H} ({SITE}/gyms/vietnam/lien-phong/)\nZac Crush taught wrestling at Johnny Tri Nguyen's gym in Ho Chi Minh City in September 2024. The page has 12 interviews filmed on September 27, 2024, training clips and five matches.\n"
  + "\n".join(f"- {t.get('who') or t['b'].strip('“”')}{', later ' + t['belt'] if t.get('belt') else ''}: {t['desc']}" for t in LP) + ("\n" + "\n".join(f"- Q: {q} A: {a}" for q, a in LP_QA) if full else ""))
TOOLS_H = "Free tools by Zac Crush"
def tools(full):
    """The fight poster maker and the website cost calculator (tools.py). The five lists are articles, so they are in the Articles section."""
    return (f"## {TOOLS_H} ({SITE}/tools/)\nFree to use, with no account. Each tool has one sponsor spot, a line under the headline, at ${PR.TOOL_SPOT[0]} ({PR.TOOL_SPOT[1] / 1e6:g} million VND) a month.\n"
      + f"- [Fight poster maker]({SITE}/fight-poster-maker/): two names, a date, a place and photos make a fight poster in three looks, 1080 by 1920 for a story and 1080 by 1350 for a post. It is drawn on the visitor’s own phone or computer, so photos are never uploaded.\n"
      + f"- [Website cost calculator]({SITE}/website-cost-calculator/): adds up one to five years of a website on {', '.join(r['name'] for r in TD.COST[:4])}, on WordPress with your own hosting, with a freelancer, or built by Zac Crush, and can count the visitor’s own hours. Prices read on {TD.CHECKED}.\n"
      + f"- Five lists of what to use instead of Riverside, StreamYard, Smoothcomp, Tiger Muay Thai and Wix: {SITE}/tools/#lists"
      + ("\n" + "\n".join(f"- Q: {q} A: {a}" for k in ("poster", "cost") for q, a in TD.QA[k]) if full else ""))
BTF_H, VGP_H, SSF_H = "GMA Beyond The Fight, all 13 episodes", "Vietnam Grappling Podcast, all 54 episodes", "Saigon Superfights, every event"
short = [
 (ART_H, articles(False)),
 (SCH_H, sch(False)), (TALK_H, talks()), (LP_H, lien(False)),
 (BTF_H, f"## {BTF_H} ({SITE}/beyond-the-fight/)\nThe Gods of Martial Arts podcast, hosted by Zac Crush, March to August 2025. Each page has the video, chapters and answers.\n"
  + "\n".join(f"- [Ep. {e['n']}: {names(e)}]({btf_url(e)}) ({e['date']}, {mins(e['secs'])} min): {e['desc']}" for e in EPS)),
 (VGP_H, f"## {VGP_H} ({SITE}/vietnam-grappling-podcast/)\nZac Crush's first show, launched in 2024 as The Saigon Saga Podcast. 54 episodes, about 32 hours, on jiu-jitsu, grappling and combat sports in Vietnam and Southeast Asia. Co-hosted on many episodes by his friend Adam.\n"
  + "\n".join(f"- [Ep. {n}: {ALL[n][0]}]({vgp_url(PAGE[n]) if n in PAGE else vgp_yt(YT[n]['id'])}) ({mins(YT[n]['secs'])} min): {ALL[n][1]}" for n in range(1, 55))),
 (SSF_H, f"## {SSF_H} ({SSF})\nGrassroots grappling events in Ho Chi Minh City, created by Zac Crush in 2024. Five numbered events, a Thursday-night series and a sister event in Hội An, the Vietnam Grappling Invitational. Each page has the card or results, video and answers.\n"
  + "\n".join(f"- [{e['name']}]({ssf_url(e)}) ({e['when']}, {e['venue']['name']}): {e['desc']}" for e in EVENTS)),
 (TOOLS_H, tools(False)),
]
full = [
 (ART_H, articles(True)),
 (SCH_H, sch(True)), (TALK_H, talks()), (LP_H, lien(True)),
 (BTF_H, f"## {BTF_H} ({SITE}/beyond-the-fight/)\nThe Gods of Martial Arts podcast, hosted by Zac Crush, March to August 2025. Answers below summarize what each guest said on the show.\n\n"
  + "\n\n".join(f"### Ep. {e['n']}: {names(e)} ({btf_url(e)})\nStreamed {e['date']}, {mins(e['secs'])} minutes. Guest: {'; '.join(g['job'] for g in e['guests'])}. Video: {btf_yt(e)}\n{e['dek']}\n{qa(e)}" for e in EPS)),
 (VGP_H, None),
 (SSF_H, f"## {SSF_H} ({SSF})\nGrassroots grappling events in Ho Chi Minh City, created by Zac Crush in 2024.\n{qa(dict(qa=SSF_QA))}\n\n"
  + "\n\n".join(f"### {e['name']} ({ssf_url(e)})\n{e['when']}, {e['venue']['name']}, {e['venue']['area']}. Video: {ssf_yt(e['video'])}\n{e['dek']}\n{bouts(e)}\n{e['note']}\n{qa(e)}" for e in EVENTS)),
 (TOOLS_H, tools(True)),
]
t = (ROOT / "llms-full.txt").read_text()
m = re.search(rf"^## {re.escape(VGP_H)}[^\n]*\n(.*?)\n\n### ", t, re.S | re.M)
full[5] = (VGP_H, f"## {VGP_H} ({SITE}/vietnam-grappling-podcast/)\n{m[1]}\n\n"
  + "\n\n".join(f"### Ep. {e['n']}: {ALL[e['n']][0]} ({vgp_url(e)})\n{e['dek']}\n{qa(e)}" for e in sorted(FULL + NOTES, key=lambda e: e["n"]))
  + "\n\n### Other episodes\n" + "\n".join(f"- Ep. {n}: {ALL[n][0]}. {ALL[n][1]} {vgp_yt(YT[n]['id'])}" for n in range(1, 55) if n not in PAGE and n not in [e["n"] for e in NOTES]))
for name, parts in (("llms.txt", short), ("llms-full.txt", full)):
    p = ROOT / name; t = old = p.read_text()
    for head, new in parts: t = section(t, head, new, "Match film")
    if t != old: p.write_text(t)
print("llms files in step")
