#!/bin/sh
# Joins the game's files into assets/play/story.js. Run by hand after changing anything in _build/play/, then run the build.
# Needs, once, in any folder: npm i three@0.188 esbuild   and that folder's node_modules in NODE_PATH.
cd "$(dirname "$0")" && mkdir -p ../../assets/play && "${ESBUILD:-esbuild}" game.js --bundle --minify --format=esm --target=es2020,safari15 --legal-comments=eof --outfile=../../assets/play/story.js && ls -l ../../assets/play/story.js
