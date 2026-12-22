#!/usr/bin/env python3
"""Builds zaccrush.com with one command and no dependencies:  python3 _build/build.py

Running it twice changes nothing. If something is broken, it stops and lists what to fix.
"""
import importlib, sys
sys.dont_write_bytecode = True
import nav

SECTIONS = ["work", "cambodia", "story", "beyond", "podcast", "superfights", "texts"]

nav.sync("about/index.html")            # every other page borrows its header, footer and CSS from About
for name in SECTIONS:
    importlib.import_module(name)
for rel in nav.site_pages():            # same menu, footer links and Person data everywhere
    nav.sync(rel)
importlib.import_module("finish")       # dates and sitemap
importlib.import_module("check")        # stops here if anything is broken
