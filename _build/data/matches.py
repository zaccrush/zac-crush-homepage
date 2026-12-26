# id, opponent line, event line, tags, channel name, channel url, short title for JSON-LD
MATCHES = [
  ("LUoRhPot8Fc", "Larry Marsella", "UFC Fight Pass, Saigon Grappling vs Bangkok Fight Lab", ["UFC Fight Pass", "No-gi"], "Vietnam Grappling Podcast", "https://www.youtube.com/@vietnam-grappling-podcast"),
  ("x8qRViODQzk", "Leonardo Souza", "ADCC Thailand, −80 kg", ["ADCC Thailand", "−80 kg"], "ADCC Thailand", "https://www.youtube.com/@ADCCTHAILAND"),
  ("MOakDTVDxVM", "Vietnam's champion", "No-gi jiu-jitsu, Absolute division, Win", ["Absolute", "Win"], "VietnamSport", "https://www.youtube.com/@vietnamsportvn1"),
  ("-iZd_s33PlY", "Rafael Raimond (Dagestan)", "Jiu-Jitsu Wave Warrior, Superfight", ["Superfight"], "SEA Combat", "https://www.youtube.com/@SEACombat"),
  ("wNddH1HgB14", "Rafael Raimond", "Saigon Fight Factory 008, Main event", ["Main event"], "Vietnam Grappling Podcast", "https://www.youtube.com/@vietnam-grappling-podcast"),
  ("NEWBPBOIaxs", "Ricardo Marte", "Roll Pro 1, Submission only", ["Sub only"], "ED2 Timebox", "https://www.youtube.com/@ed2timebox"),
  ("_kTdlWF3VBk", "Hiep Nguyen", "C88 Jiu-Jitsu Championship, No-gi 77 kg", ["No-gi", "77 kg"], "C88 Jiu-Jitsu Championship", "https://www.youtube.com/@C88Jiu-JitsuChampionship"),
  ("pXC1csavOVg", "Cory Ou", "Saigon Superfights, The Saigon Saga", ["Saigon Superfights"], "Vietnam Grappling Podcast", "https://www.youtube.com/@vietnam-grappling-podcast"),
  ("iDCKg2yT3FY", "Michael Cox", "Saigon Grappling Thursday Night Superfights, RAM Muay Thai", ["Superfight"], "Vietnam Grappling Podcast", "https://www.youtube.com/@vietnam-grappling-podcast"),
  ("XE9HoJyN6cg", "Omar A Sathar", "Grappling Industries Asia 2025, Kuala Lumpur", ["Grappling Industries"], "Vietnam Grappling Podcast", "https://www.youtube.com/@vietnam-grappling-podcast"),
  ("z4XI1MNfCf8", "Hiệp Nguyễn", "NoGi Beach Battle, ELAB Sport, Vũng Tàu", ["NoGi Beach Battle"], "ELAB Sport Vung Tau", "https://www.youtube.com/@ELABSportVungtau"),
]
# When each went up on YouTube, and how long it is in seconds. Read from YouTube on Dec 26, 2026. Google refuses a video without a full upload date, so a new match needs a line here too.
YT = {
  "LUoRhPot8Fc": ("2024-12-26T18:00:10-08:00", 554),
  "x8qRViODQzk": ("2026-04-10T02:25:05-07:00", 332),
  "MOakDTVDxVM": ("2023-12-17T04:30:11-08:00", 723),
  "-iZd_s33PlY": ("2026-01-11T20:37:20-08:00", 420),
  "wNddH1HgB14": ("2025-10-04T23:22:36-07:00", 516),
  "NEWBPBOIaxs": ("2021-04-11T18:56:22-07:00", 723),
  "_kTdlWF3VBk": ("2023-10-12T01:59:37-07:00", 492),
  "pXC1csavOVg": ("2024-05-16T01:00:34-07:00", 383),
  "iDCKg2yT3FY": ("2025-03-12T07:32:29-07:00", 468),
  "XE9HoJyN6cg": ("2025-02-24T09:52:38-08:00", 335),
  "z4XI1MNfCf8": ("2024-03-26T09:08:06-07:00", 199),
}
def title(m):
    i, opp = m[0], m[1]
    if i == "MOakDTVDxVM": return "Zac Crush beats Vietnam's champion"
    return f"Zac Crush vs {opp}"
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def tape_items(ms, cls="tape-item"):
    out = []
    for k, m in enumerate(ms):
        i, opp, ev, tags, ch, chu = m
        cur = ' aria-current="true"' if k == 0 else ''
        out.append(f'''            <li><a class="{cls}" href="https://www.youtube.com/watch?v={i}" data-play="{i}" data-title="{esc(title(m))}"{cur} target="_blank" rel="noopener">
              <img src="https://i.ytimg.com/vi/{i}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy">
              <span class="ti"><b>{esc(title(m))}</b><span>{esc(ev)}</span><small>Video: {esc(ch)}</small></span>
            </a></li>''')
    return "\n".join(out)
