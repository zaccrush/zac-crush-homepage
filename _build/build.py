#!/usr/bin/env python3
"""Builds zaccrush.com with one command and no dependencies:  python3 _build/build.py

Running it twice changes nothing. If something is broken, it stops and lists what to fix.
"""
import importlib, sys
sys.dont_write_bytecode = True
import nav

SECTIONS = ["offers", "home", "travels", "work", "cambodia", "malaysia", "schedule", "crushnews", "byrequest", "story", "beyond", "podcast", "superfights", "interviews", "vietnam", "countries", "grappling", "gyms", "lienphong", "oceanclub", "vngyms", "kickcenter", "khgyms", "films", "smallplans", "highlights", "techniques", "seminars", "highschool", "johnny", "jungle", "bam", "fightbook", "matrix", "jason", "vpw", "sponsor", "crushcombat", "vortex", "vortexpro", "bambam", "khmer", "play", "afc", "articles", "newsstory", "junglestory", "websites", "pay", "tools", "faqpage", "moments", "texts"]

nav.sync("about/index.html")            # every other page borrows its Person data from About
for name in SECTIONS:
    importlib.import_module(name)
for rel in nav.site_pages():            # same menu, footer links and Person data everywhere
    nav.sync(rel)
nav.sync("404.html")
importlib.import_module("finish")       # dates and sitemap
importlib.import_module("check")        # stops here if anything is broken
