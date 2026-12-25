// Zac's private page for comments and suggestions: say yes, answer, mark a suggestion as done, or delete. Opens only with the key in his link.
import { body, isId, json, sameSite } from "../lib/dalat.mjs";
import { act, isZac, read, tally } from "../lib/say.mjs";

const PAGE = String.raw`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="color-scheme" content="only light"><title>What people say</title><link rel="icon" href="/zac-crush-helmet.svg">
<style nonce="@@N@@">@font-face{font-family:Archivo;src:url(/assets/fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}@font-face{font-family:Archivo;src:url(/assets/fonts/archivo-vi.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}
*{box-sizing:border-box}body{margin:0 auto;padding:24px 16px 80px;max-width:680px;font:400 17px/1.45 Archivo,system-ui,sans-serif;color:#0a1f3a;background:#fff}
h1,h2{font-weight:900;line-height:.98;letter-spacing:-.03em}h1{font-size:40px;margin:0 0 10px}h2{font-size:29px;margin:44px 0 14px}p{margin:0 0 14px}ul{list-style:none;margin:0;padding:0}
li{padding:18px 18px 12px;margin:0 0 10px;background:#f1f4f8}.q{font-weight:700;font-size:21px;line-height:1.3;white-space:pre-line;overflow-wrap:anywhere;margin:0 0 8px}.a{padding-left:14px;border-left:4px solid #1249c6;white-space:pre-line;overflow-wrap:anywhere}.w{color:#4d5d73}
textarea{display:block;width:100%;min-height:92px;margin:4px 0 10px;padding:12px 14px;border:2px solid #0a1f3a;border-radius:0;font:inherit;color:inherit}
button,.b{display:inline-flex;align-items:center;min-height:48px;padding:0 16px;margin:0 6px 6px 0;border:2px solid #0a1f3a;background:#fff;color:#0a1f3a;font:700 16px/1.1 Archivo,system-ui,sans-serif;text-decoration:none;cursor:pointer}button:disabled{opacity:.5}.main{background:#d2142c;border-color:#d2142c;color:#fff}.on{background:#0a1f3a;color:#fff}:focus-visible{outline:3px solid #1249c6;outline-offset:2px}</style></head>
<body><h1>What people say</h1><p id="sum" role="status">Loading</p><p id="top" hidden><button id="again" type="button">Refresh</button><a class="b" href="/where-is-zac/#say">See it on the site</a></p><div id="all"></div>
<script nonce="@@N@@">
var key=location.hash.slice(1),list=[],$=function(i){return document.getElementById(i)};
function el(t,x,c){var n=document.createElement(t);if(x!=null)n.textContent=x;if(c)n.className=c;return n}
function call(b){return fetch('/api/say/desk',{method:b?'POST':'GET',cache:'no-store',headers:Object.assign({Authorization:'Bearer '+key},b?{'Content-Type':'application/json'}:{}),body:b?JSON.stringify(b):undefined}).then(function(r){return r.json().then(function(d){if(!r.ok)throw new Error(d.error);list=d.says;draw()})}).catch(function(e){$('sum').textContent=e.message||'That didn’t work. Check your connection.';$('sum').scrollIntoView();document.querySelectorAll('button').forEach(function(x){x.disabled=false})})}
function btn(t,go,c){var b=el('button',t,c);b.type='button';b.onclick=function(){go(b)};return b}
function say(p,b){return function(x){x.disabled=true;call(Object.assign({id:p.id},b))}}
function box(p){var li=el('li');li.append(el('p',p.text,'q'),el('p',[p.name||'No name',p.day?'about '+p.day:'',new Date(p.at).toLocaleString('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'}),p.up?p.up+' say do it':''].filter(Boolean).join(', '),'w'));
if(p.reply)li.append(el('p','You: '+p.reply,'a'));
li.append(p.ok?btn('Take it down',say(p,{act:'no'})):btn('Put it on the site',say(p,{act:'ok'}),'main'));
li.append(btn(p.reply?'Change your answer':'Answer',function(b){if(li.querySelector('textarea')){li.querySelector('textarea').focus();return}var t=el('textarea');t.maxLength=500;t.value=p.reply||'';t.setAttribute('aria-label','Your answer');var s=btn(p.ok?'Post the answer':'Post both',function(x){x.disabled=true;call({id:p.id,act:'reply',text:t.value})},'main');b.after(t,s);t.focus()}));
if(p.kind==='idea')[['on','I’m on it'],['done','Done']].forEach(function(s){li.append(btn(s[1],say(p,{act:'state',state:p.state===s[0]?'':s[0]}),p.state===s[0]?'on':''))});
li.append(btn('Delete',function(b){if(b.dataset.sure){b.disabled=true;call({id:p.id,act:'delete'})}else{b.dataset.sure=1;b.textContent='Tap again to delete for good'}}));return li}
function part(t,items){if(!items.length)return;var ul=el('ul');ul.append.apply(ul,items.map(box));$('all').append(el('h2',t+' ('+items.length+')'),ul)}
function draw(){var w=list.filter(function(p){return !p.ok});$('top').hidden=false;$('all').replaceChildren();
$('sum').textContent=!list.length?'Nobody has written yet.':w.length?w.length+' waiting for you. Nothing shows on the site until you say yes.':'All read. Nothing is waiting.';
part('Waiting for you',w);part('Suggestions on the site',list.filter(function(p){return p.ok&&p.kind==='idea'}));part('Comments on the site',list.filter(function(p){return p.ok&&p.kind!=='idea'}))}
$('again').onclick=function(){call()};
if(key)call();else $('sum').textContent='Open this page with your full private link.';
</script></body></html>`;

export default async (req, context) => {
  if (new URL(req.url).pathname === "/comments-desk") {
    const nonce = crypto.randomUUID();
    return new Response(PAGE.replaceAll("@@N@@", nonce), { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex", "Referrer-Policy": "no-referrer", "X-Frame-Options": "DENY",
      "Content-Security-Policy": `default-src 'none'; connect-src 'self'; font-src 'self'; img-src 'self'; style-src 'nonce-${nonce}'; script-src 'nonce-${nonce}'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'` } });
  }
  if (!isZac(req)) return json({ error: "This link doesn’t open the page. Use the full private link." }, 401);
  try {
    if (req.method === "POST") { if (!sameSite(req)) return json({ error: "Not allowed." }, 403); const b = await body(req); if (isId(String(b.id))) await act(context, b); }
    else if (req.method !== "GET") return json({ error: "Not allowed." }, 405);
    const [list, n] = await Promise.all([read(context), tally(context)]);
    return json({ says: list.map(({ key, ...p }) => ({ ...p, up: n[p.id]?.up || 0 })) });
  } catch (e) { console.error(e); return json({ error: "That didn’t work. Try again." }, 502); }
};
export const config = { path: ["/comments-desk", "/api/say/desk"], rateLimit: { windowLimit: 90, windowSize: 60, aggregateBy: ["ip", "domain"] } };
