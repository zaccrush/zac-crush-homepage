// Turns the taps on the Da Lat Superfights form into sentences: "I’m a black belt. Anyone under brown belt can choose how I must submit them."
// The functions use this file, and _build/dalat.py puts the same code in the page, so the wall, the live card and Zac's list always say the same thing.
// No imports besides the words, and nothing that needs a browser or a server.
import WORDS from "./dalat-words.mjs";

export const BELTS = ["white", "blue", "purple", "brown", "black"];
export function fill(s, vars) { return s.replace(/\{(\w+)\}/g, function (all, k) { return vars && k in vars ? vars[k] : all; }); }
export function word(group, key, lang) { var w = WORDS[group][key]; return w ? w[lang] || w.en : ""; }
export function ui(key, lang, vars) { return fill(word("ui", key, lang), vars); }
function lower(b, lang) { return word("belts", b, lang).toLowerCase(); }
function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
// "blue belt", "đai xanh dương", "no belt"
export function beltName(b, lang) { return b === "none" ? lower(b, lang) : ui("belt", lang, { b: lower(b, lang) }); }

// An empty list means anyone. Belts in a row read the way people say it: "anyone under brown belt", "any purple belt or higher".
export function whom(want, lang) {
  var at = BELTS.map(function (b, i) { return want.indexOf(b) < 0 ? -1 : i; }).filter(function (i) { return i >= 0; });
  var names = at.map(function (i) { return lower(BELTS[i], lang); }), n = at.length, first = at[0], last = at[n - 1], row = last - first === n - 1, vi = lang === "vi";
  if (!n || n === BELTS.length) return vi ? "bất kỳ ai" : "anyone";
  if (n > 1 && row && first === 0) return (vi ? "bất kỳ ai dưới đai " : "anyone under ") + lower(BELTS[last + 1], lang) + (vi ? "" : " belt");
  if (n > 2 && row && last === BELTS.length - 1) return vi ? "bất kỳ ai từ đai " + names[0] + " trở lên" : "any " + names[0] + " belt or higher";
  var list = n > 1 ? names.slice(0, -1).join(", ") + (vi ? " hoặc " : " or ") + names[n - 1] : names[0];
  return vi ? "bất kỳ ai đai " + list : "any " + list + " belt";
}
export function mine(belt, lang) { return belt === "none" ? ui("meNone", lang) : ui("me", lang, { b: lower(belt, lang) }); }
// The whole challenge. Somebody's own words are kept apart (p.own), because Zac reads those first.
export function says(p, lang) {
  var w = whom(p.want || [], lang), t = WORDS.twists[p.twist], line = !t ? WORDS.plain : p.belt === "none" && t.none ? t.none : t.says;
  return [p.belt ? mine(p.belt, lang) : "", fill(line[lang] || line.en, { w: w, W: cap(w) }), p.women ? ui("womenSays", lang) : ""].filter(Boolean).join(" ");
}
export function pickName(twist, pick, lang) { var p = (WORDS.picks[twist] || {})[pick]; return p ? p.chip[lang] || p.chip.en : ""; }
// What the taker's choice means for the match: "Minh can only win by triangle."
export function deal(shot, taker, lang) {
  var p = (WORDS.picks[shot.twist] || {})[taker.pick]; if (!p) return "";
  var who = { M: shot.name, L: taker.name };
  if (p.deal) return fill(p.deal[lang] || p.deal.en, who);
  var name = p.chip[lang] || p.chip.en; if (name !== "Ezekiel") name = name.toLowerCase();
  return ui("dealSub", lang, { M: shot.name, p: name });
}
// Someone with no belt can take what a white belt can.
export function canTake(want, belt) { return !want.length || want.indexOf(belt === "none" ? "white" : belt) >= 0; }
