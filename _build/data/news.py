"""Crush News Now, under the opening film on the homepage (Zac, Dec 29, 2026: "put like a Crush News Now ... section near the top").

To change the story: write a new block and point NEWS at it. The old ones stay here. Nothing else needs touching.
  tag     what kind of news, two or three words        date   the day it happened
  head    the headline: who did what                   facts  up to four (label, answer); leave it empty for a story without a result
  text    one or two short sentences                   pic    a name from images.json; pos moves the crop to the faces
  links   the first one is the main button and the photo's link

A result: the official one comes first. Only what Zac has confirmed. NEWS = None takes the section off.
"""
VORTEX = dict(
    tag="Road to Vortex results", date="2026-12-28",
    head="Bam Bam goes three rounds, loses the decision and wins Takedown of the Night",
    facts=[("Winner", "Varantak Chanreach"), ("How", "Decision, three rounds"), ("Weight", "53 kg"), ("Takedown of the Night", "Bam Bam")],
    text="It was his first professional MMA fight. Thank you to Hun ChanReach, the promoter, who let Bam Bam in and treated our team well.",
    pic="vx-faceoff", pos="62% 84%",
    links=[("/road-to-vortex/#result", "How it went"), ("/articles/how-long-to-train-before-first-mma-fight/", "Two months to a pro fight")])

NEWS = VORTEX
