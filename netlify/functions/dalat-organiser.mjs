// Zac's private list for Da Lat Superfights: who signed up, who took whose challenge, pairing any two people, phone numbers, their own words waiting for his OK, and a download. Opens only with the key in his link.
import WORDS from "../lib/dalat-words.mjs";
import { act, body, isId, isOrganiser, isPlain, isShot, json, read, sameSite, tally } from "../lib/dalat.mjs";
import { beltName, deal, fill, says } from "../lib/dalat-say.mjs";

const PAGE = String.raw`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="color-scheme" content="only light"><title>Da Lat Superfights: my list</title>
<style nonce="@@N@@">@font-face{font-family:Archivo;src:url(/assets/fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}@font-face{font-family:Archivo;src:url(/assets/fonts/archivo-vi.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}
*{box-sizing:border-box}body{margin:0 auto;padding:24px 16px 80px;max-width:760px;font:400 17px/1.45 Archivo,system-ui,sans-serif;color:#0a1f3a;background:#fff}
h1,h2{font-weight:900;line-height:.98;letter-spacing:-.03em}h1{font-size:40px;margin:0 0 10px}h2{font-size:29px;margin:44px 0 14px}p{margin:0 0 14px}ul{list-style:none;margin:0;padding:0}
li{padding:18px;margin:0 0 10px;background:#f1f4f8}li.off{opacity:.6}li li{margin:14px 0 0;background:#fff;padding:16px}b{font-size:20px}li p{margin:2px 0 10px}.q{font-weight:800;font-size:19px;line-height:1.25}
select{width:100%;min-height:50px;margin:4px 0 6px;padding:0 12px;border:2px solid #0a1f3a;border-radius:0;background:#fff;color:#0a1f3a;font:700 16px/1.1 Archivo,system-ui,sans-serif}button,.b{display:inline-flex;align-items:center;min-height:46px;padding:0 16px;margin:0 6px 6px 0;border:2px solid #0a1f3a;background:#fff;color:#0a1f3a;font:700 16px/1.1 Archivo,system-ui,sans-serif;text-decoration:none;cursor:pointer}.main{background:#d2142c;border-color:#d2142c;color:#fff}:focus-visible{outline:3px solid #1249c6;outline-offset:2px}</style></head>
<body><h1>My list</h1><p id="sum" role="status">Loading</p><p id="top" hidden><button id="csv" type="button">Download for Excel</button><button id="again" type="button">Refresh</button></p><div id="all"></div>
<script nonce="@@N@@">
var key=location.hash.slice(1),PAIR=@@P@@,BELTS=['none','white','blue','purple','brown','black'],list=[],$=function(i){return document.getElementById(i)};
function el(t,x,c){var n=document.createElement(t);if(x!=null)n.textContent=x;if(c)n.className=c;return n}
function call(b){return fetch('/api/dalat/organiser',{method:b?'POST':'GET',cache:'no-store',headers:Object.assign({Authorization:'Bearer '+key},b?{'Content-Type':'application/json'}:{}),body:b?JSON.stringify(b):undefined}).then(function(r){return r.json().then(function(d){if(!r.ok)throw new Error(d.error);list=d.people;draw()})}).catch(function(e){$('sum').textContent=e.message||'That didn’t work. Check your connection.'})}
function intl(p){var d=p.phone.replace(/\D/g,'');if(p.phone[0]!=='+'&&d[0]==='0'&&d[1]!=='0')d='84'+d.slice(1);return d.replace(/^00/,'')}
function link(t,href){var a=el('a',t,'b');a.href=href;a.target='_blank';a.rel='noopener noreferrer';return a}
function btn(t,go,c){var b=el('button',t,c);b.type='button';b.onclick=function(){go(b)};return b}
function reach(p,msg){var o=[];if(!p.phone)return o;var n=intl(p);o.push(link('WhatsApp','https://wa.me/'+n+'?text='+encodeURIComponent(msg)));
if(n.slice(0,2)==='84'){var z=link('Zalo','https://zalo.me/'+n);z.onclick=function(){if(navigator.clipboard)navigator.clipboard.writeText(msg).catch(function(){});z.textContent='Zalo (message copied)'};o.push(z)}
var c=el('a','Call','b');c.href='tel:+'+n;o.push(c);return o}
function facts(p){return [p.beltName,p.weight?p.weight+' kg':'',p.gym||'no gym',p.phone||'',p.lang==='vi'?'uses Vietnamese':'',new Date(p.at).toLocaleString('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'}),p.hidden?'hidden from the site':''].filter(Boolean).join(', ')}
function off(p){var x=btn('Delete',function(b){if(b.dataset.sure)call({id:p.id,act:'delete'});else{b.dataset.sure=1;b.textContent='Tap again to delete for good'}});return [btn(p.hidden?'Show on site':'Hide from site',function(){call({id:p.id,act:p.hidden?'show':'hide'})}),x]}
function box(p,name){var li=el('li',null,p.hidden?'off':'');li.append(el('b',name||p.name),el('p',facts(p)));return li}
function busy(p){return !!p.match||list.some(function(x){return x.match===p.id})}
// One person can be on the list twice: their own sign-up, and a challenge they took.
function one(p){return (p.name+'|'+p.gym).toLowerCase()}
function booked(p){return list.some(function(x){return one(x)===one(p)&&busy(x)})}
// Closest first: a belt apart counts like five kilos apart.
function near(p){var got={},gap=function(t){return Math.abs(t.weight-p.weight)+5*Math.abs(BELTS.indexOf(t.belt)-BELTS.indexOf(p.belt))};list.forEach(function(t){if(t.takes===p.id)got[one(t)]=1});
return list.filter(function(t){return t.kind==='compete'&&!t.minor&&one(t)!==one(p)&&!booked(t)}).sort(function(a,b){return !!a.takes-!!b.takes}).filter(function(t){return !got[one(t)]&&(got[one(t)]=1)}).sort(function(a,b){return gap(a)-gap(b)})}
function ask(p,t){return link('Ask '+p.name,'https://wa.me/'+intl(p)+'?text='+encodeURIComponent(p.hi+' '+PAIR[p.lang||'en'].replace('{who}',function(){return t.who[p.lang||'en']+(t.line?'. '+t.line[p.lang||'en']:'')})))}
function pair(p,li){var c=near(p);if(!c.length)return;var s=el('select'),ul=el('ul');s.setAttribute('aria-label','Match '+p.name+' with');s.append(new Option('Match '+p.name+' with…',''));c.forEach(function(t){s.append(new Option(t.who.en,t.id))});
s.onchange=function(){ul.replaceChildren();var t=c.find(function(x){return x.id===s.value});if(!t)return;var u=box(t,p.name+' and '+t.name+'?');if(p.phone)u.append(ask(p,t));if(t.phone)u.append(ask(t,p));u.append(btn('Make this match',function(){call({id:p.id,act:'match',taker:t.id})},'main'));ul.append(u)};li.append(s,ul)}
function shot(p){var li=box(p),ups=list.filter(function(t){return t.takes===p.id&&(t.id===p.match||!busy(t))||t.id===p.match});if(p.says||p.votes)li.append(el('p',p.says+(p.votes?' ('+p.votes+' would watch this)':''),'q'));
if(p.own){li.append(el('p','“'+p.own+'”','q'));li.append(btn(p.ok?'Take their words off the wall':'Put their words on the wall',function(){call({id:p.id,act:p.ok?'no':'ok'})},p.ok?'':'main'))}
li.append.apply(li,reach(p,p.msg).concat(off(p)));if(ups.length){var ul=el('ul');ups.forEach(function(t){var u=box(t,(p.match===t.id?'It’s on with ':'Stepped up: ')+t.name);if(t.deal)u.append(el('p',t.deal,'q'));
if(p.match===t.id)u.append(btn('Undo this match',function(){call({id:p.id,act:'unmatch'})}));else{u.append.apply(u,[btn('Make this match',function(){call({id:p.id,act:'match',taker:t.id})},'main')]);if(p.phone)u.append(link('Ask '+p.name,'https://wa.me/'+intl(p)+'?text='+encodeURIComponent(t.ask)))}
u.append.apply(u,reach(t,t.msg).concat(off(t)));ul.append(u)});li.append(ul)}if(!booked(p))pair(p,li);return li}
function part(title,items){if(!items.length)return;var ul=el('ul');ul.append.apply(ul,items);$('all').append(el('h2',title+' ('+items.length+')'),ul)}
function draw(){var shots=list.filter(function(p){return p.shot&&!list.some(function(x){return x.match===p.id})}).reverse(),took=function(p){return list.some(function(t){return t.takes===p.id})},f=list.filter(function(p){return p.kind==='compete'}).length;
$('sum').textContent=list.length+' on the list: '+f+' to compete, '+(list.length-f)+' to watch.';$('top').hidden=false;$('all').replaceChildren();
var wait=shots.filter(function(p){return !p.match&&(took(p)||p.own&&!p.ok)});
part('Waiting for you',wait.map(shot));part('Matches made',shots.filter(function(p){return p.match}).map(shot));part('Need a match',shots.filter(function(p){return !p.match&&wait.indexOf(p)<0}).map(shot));
var row=function(p){var li=box(p,p.minor?'Under 18. Parent: '+p.name:p.name);li.append.apply(li,reach(p,p.msg).concat(off(p)));return li};
part('Kids to match',list.filter(function(p){return p.minor}).reverse().map(row));part('Looking for a new match',list.filter(function(p){return p.takes&&!busy(p)&&!list.some(function(s){return s.id===p.takes})}).reverse().map(row));part('Watching',list.filter(function(p){return p.kind==='watch'}).reverse().map(row))}
$('again').onclick=function(){call()};
$('csv').onclick=function(){var q=function(v){v=String(v==null?'':v);if(/^[=+\-@\t]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'},nm=function(id){var p=list.find(function(x){return x.id===id});return p?p.name:''};
var rows=[['Name','Under 18','Gym','Coming to','Belt','Weight kg','Phone','Challenge','Own words','Took the challenge of','Their choice','Match made with','Votes','Signed up','Hidden']].concat(list.map(function(p){return [p.minor?'Parent: '+p.name:p.name,p.minor?'yes':'no',p.gym,p.kind,p.beltName,p.weight,(p.phone||'').replace(/^(\d{4})(\d{3})(\d+)$/,'$1 $2 $3'),p.shot?p.says:'',p.own,nm(p.takes),p.deal,nm(p.match),p.votes,p.at,p.hidden?'yes':'no']}));
var a=el('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+rows.map(function(r){return r.map(q).join(',')}).join('\r\n')],{type:'text/csv'}));a.download='da-lat-superfights.csv';a.click()};
if(key)call();else $('sum').textContent='Open this page with your full private link.';
</script></body></html>`;

const who = (p, lang) => p.name + " (" + [p.belt ? beltName(p.belt, lang) : "", p.weight ? p.weight + " kg" : "", p.gym].filter(Boolean).join(", ") + ")";
const tell = (key, p, other) => fill(WORDS.zac.hi[p.lang || "en"], { name: p.name }) + (key ? " " + fill(WORDS.zac[key][p.lang || "en"], { who: who(other, p.lang || "en") }) : "");
// What they called, for whoever Zac pairs them with: the other one should know about a twist before saying yes.
const line = (p, lang) => fill(WORDS.zac.toPairSay[lang], { say: [says(p, lang), p.own].filter(Boolean).join(" ").replace(/\.$/, "") });
// Adds the sentences Zac reads and the messages he sends, in the language each person signed up in.
const full = (list, n) => list.map(({ key, ...p }) => {
  const shot = isShot(p), on = p.takes && list.find((x) => x.id === p.takes);
  return { ...p, shot, who: { en: who(p, "en"), vi: who(p, "vi") }, line: shot && !isPlain(p) ? { en: line(p, "en"), vi: line(p, "vi") } : null, hi: tell("", p), votes: n.get(p.id) || 0, beltName: p.belt ? beltName(p.belt, "en") : "", says: shot && !isPlain(p) ? says(p, "en") : "", deal: on ? deal(on, p, "en") : "", msg: on ? tell("toUp", p, on) : tell("", p), ask: on ? tell("toShot", on, p) : "" };
});

export default async (req, context) => {
  if (new URL(req.url).pathname === "/dalat-organiser") {
    const nonce = crypto.randomUUID();
    return new Response(PAGE.replaceAll("@@N@@", nonce).replace("@@P@@", () => JSON.stringify(WORDS.zac.toPair)), { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex", "Referrer-Policy": "no-referrer", "X-Frame-Options": "DENY",
      "Content-Security-Policy": `default-src 'none'; connect-src 'self'; font-src 'self'; style-src 'nonce-${nonce}'; script-src 'nonce-${nonce}'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'` } });
  }
  if (!isOrganiser(req)) return json({ error: "This link doesn’t open the list. Use the full private link." }, 401);
  try {
    const n = await tally(context);
    if (req.method === "GET") return json({ people: full(await read(context), n) });
    if (req.method !== "POST" || !sameSite(req)) return json({ error: "Not allowed." }, 405);
    const b = await body(req);
    return json({ people: full(isId(String(b.id)) ? await act(context, b.id, b.act, b.taker) : await read(context), n) });
  } catch (e) { console.error(e); return json({ error: "That didn’t work. Try again." }, 502); }
};
export const config = { path: ["/dalat-organiser", "/api/dalat/organiser"], rateLimit: { windowLimit: 60, windowSize: 60, aggregateBy: ["ip", "domain"] } };
