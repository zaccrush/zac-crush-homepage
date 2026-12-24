// Zac's private list for Da Lat Superfights: phone numbers, hide or remove a name, download everything. Opens only with the key in his link.
import { act, isOrganiser, json, read, sameSite } from "../lib/dalat.mjs";

const PAGE = (nonce) => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="color-scheme" content="only light"><title>Da Lat Superfights: my list</title>
<style nonce="${nonce}">@font-face{font-family:Archivo;src:url(/assets/fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}*{box-sizing:border-box}body{margin:0;padding:24px 16px 80px;max-width:760px;margin-inline:auto;font:400 17px/1.45 Archivo,system-ui,sans-serif;color:#0a1f3a;background:#fff}
h1{font-weight:900;font-size:40px;line-height:.95;letter-spacing:-.03em;margin:0 0 10px}p{margin:0 0 18px}ul{list-style:none;margin:0;padding:0}li{padding:16px 0;border-top:1px solid #cfd6df}li.off{opacity:.55}b{font-size:20px}li p{margin:2px 0 10px}
button,.b{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;margin:0 6px 6px 0;border:2px solid #0a1f3a;background:#fff;color:#0a1f3a;font:700 16px/1 Archivo,system-ui,sans-serif;text-decoration:none;cursor:pointer}.main{background:#d2142c;border-color:#d2142c;color:#fff}:focus-visible{outline:3px solid #1249c6;outline-offset:2px}</style></head>
<body><h1>Who’s in</h1><p id="sum" role="status">Loading…</p><p id="top" hidden><button class="main" id="csv" type="button">Download for Excel</button><button id="again" type="button">Refresh</button></p><ul id="list"></ul>
<script nonce="${nonce}">
var key=location.hash.slice(1),list=[],$=function(i){return document.getElementById(i)};
function el(t,x,c){var n=document.createElement(t);if(x!=null)n.textContent=x;if(c)n.className=c;return n}
function call(body){return fetch('/api/dalat/organiser',{method:body?'POST':'GET',cache:'no-store',headers:Object.assign({Authorization:'Bearer '+key},body?{'Content-Type':'application/json'}:{}),body:body?JSON.stringify(body):undefined}).then(function(r){return r.json().then(function(d){if(!r.ok)throw new Error(d.error);list=d.people;draw()})}).catch(function(e){$('sum').textContent=e.message||'That didn’t work. Check your connection.'})}
function wa(p){var d=p.phone.replace(/\\D/g,'');if(p.phone[0]!=='+'&&d[0]==='0'&&d[1]!=='0')d='84'+d.slice(1);return d.replace(/^00/,'')}
function draw(){var f=list.filter(function(p){return p.kind==='compete'}).length;$('sum').textContent=list.length+' signed up: '+f+' to compete, '+(list.length-f)+' to watch.';$('top').hidden=false;
$('list').replaceChildren.apply($('list'),list.slice().reverse().map(function(p){var li=el('li',null,p.hidden?'off':'');li.append(el('b',p.minor?'Under 18. Parent: '+p.name:p.name));
li.append(el('p',[p.gym||'No gym',p.kind==='compete'?'competing':'watching',p.weight?p.weight+' kg':'',p.phone||'',new Date(p.at).toLocaleString('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'}),p.hidden?'hidden from the site':''].filter(Boolean).join(', ')));
if(p.phone){var a=el('a','WhatsApp','b');a.href='https://wa.me/'+wa(p);a.target='_blank';a.rel='noopener noreferrer';var c=el('a','Call','b');c.href='tel:'+p.phone.replace(/[^+\\d]/g,'');li.append(a,c)}
var h=el('button',p.hidden?'Show on site':'Hide from site');h.type='button';h.onclick=function(){call({id:p.id,act:p.hidden?'show':'hide'})};
var x=el('button','Delete');x.type='button';x.onclick=function(){if(x.dataset.sure)call({id:p.id,act:'delete'});else{x.dataset.sure=1;x.textContent='Tap again to delete for good'}};li.append(h,x);return li}))}
$('again').onclick=function(){call()};
$('csv').onclick=function(){var q=function(v){v=String(v==null?'':v);if(/^[=+\\-@\\t]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'};
var rows=[['Name','Under 18','Gym','Coming to','Weight kg','Phone','Signed up','Hidden']].concat(list.map(function(p){return [p.minor?'Parent: '+p.name:p.name,p.minor?'yes':'no',p.gym,p.kind,p.weight,(p.phone||'').replace(/^(\\d{4})(\\d{3})(\\d+)$/,'$1 $2 $3'),p.at,p.hidden?'yes':'no']}));
var a=el('a');a.href=URL.createObjectURL(new Blob(['\\ufeff'+rows.map(function(r){return r.map(q).join(',')}).join('\\r\\n')],{type:'text/csv'}));a.download='da-lat-superfights.csv';a.click()};
if(key)call();else $('sum').textContent='Open this page with your full private link.';
</script></body></html>`;

export default async (req, context) => {
  if (new URL(req.url).pathname === "/dalat-organiser") {
    const nonce = crypto.randomUUID();
    return new Response(PAGE(nonce), { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex", "Referrer-Policy": "no-referrer", "X-Frame-Options": "DENY",
      "Content-Security-Policy": `default-src 'none'; connect-src 'self'; font-src 'self'; style-src 'nonce-${nonce}'; script-src 'nonce-${nonce}'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'` } });
  }
  if (!isOrganiser(req)) return json({ error: "This link doesn’t open the list. Use the full private link." }, 401);
  try {
    if (req.method === "GET") return json({ people: await read(context) });
    if (req.method !== "POST" || !sameSite(req)) return json({ error: "Not allowed." }, 405);
    const b = await req.json();
    return json({ people: await act(context, String(b.id), b.act) });
  } catch (e) { console.error(e); return json({ error: "That didn’t work. Try again." }, 502); }
};
export const config = { path: ["/dalat-organiser", "/api/dalat/organiser"], rateLimit: { windowLimit: 60, windowSize: 60, aggregateBy: ["ip", "domain"] } };
