// Zac's private page for website, sponsor and investor requests: read them, mark them answered, delete them, and connect Telegram alerts. Opens only with the key in his link.
import { body, isId, json, sameSite } from "../lib/dalat.mjs";
import { EXTRAS, KINDS, TIERS, WANTS, act, alerts, findChat, isZac, read, setToken, shownAlerts, stopAlerts } from "../lib/story.mjs";

const PAGE = String.raw`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="color-scheme" content="only light"><title>Requests</title><link rel="icon" href="/zac-crush-helmet.svg">
<style nonce="@@N@@">@font-face{font-family:Archivo;src:url(/assets/fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}
*{box-sizing:border-box}[hidden]{display:none!important}body{margin:0 auto;padding:24px 16px 80px;max-width:680px;font:400 17px/1.45 Archivo,system-ui,sans-serif;color:#0a1f3a;background:#fff}
h1,h2{font-weight:900;line-height:.98;letter-spacing:-.03em}h1{font-size:40px;margin:0 0 10px}h2{font-size:29px;margin:44px 0 14px}p{margin:0 0 14px}ul,ol{margin:0 0 14px;padding:0}ul{list-style:none}ol{padding-left:22px}
li.c{padding:18px 18px 12px;margin:0 0 10px;background:#f1f4f8}.q{font-weight:800;font-size:22px;line-height:1.2;margin:0 0 6px;overflow-wrap:anywhere}.s{white-space:pre-line;overflow-wrap:anywhere}.w{color:#4d5d73}
input{display:block;width:100%;min-height:52px;margin:4px 0 10px;padding:12px 14px;border:2px solid #0a1f3a;border-radius:0;font:inherit;color:inherit}
button,.b{display:inline-flex;align-items:center;min-height:48px;padding:0 16px;margin:0 6px 6px 0;border:2px solid #0a1f3a;background:#fff;color:#0a1f3a;font:700 16px/1.1 Archivo,system-ui,sans-serif;text-decoration:none;cursor:pointer}button:disabled{opacity:.5}.main{background:#d2142c;border-color:#d2142c;color:#fff}:focus-visible{outline:3px solid #1249c6;outline-offset:2px}</style></head>
<body><h1>Requests</h1><p id="sum" role="status">Loading</p><p id="top" hidden><button id="again" type="button">Refresh</button><a class="b" href="/websites/">Websites page</a><a class="b" href="/sponsor/">Sponsor page</a></p><div id="all"></div>
<div id="tg" hidden><h2>Telegram alerts</h2><p id="tgs"></p><div id="tgsetup"><ol><li>In Telegram, open @BotFather and send /newbot. Give it any name.</li><li>Copy the token it gives you and paste it here.</li></ol>
<label for="tok">Bot token</label><input id="tok" autocomplete="off" spellcheck="false"><button id="save" class="main" type="button">Save the token</button></div>
<div id="tgfind" hidden><p>Now open your bot in Telegram and press Start. Then:</p><button id="find" class="main" type="button">Find me</button></div><button id="stop" type="button" hidden>Turn alerts off</button></div>
<script nonce="@@N@@">
var key=location.hash.slice(1),list=[],al={},T=@@T@@,X=@@X@@,K=@@K@@,W=@@W@@,$=function(i){return document.getElementById(i)};
function el(t,x,c){var n=document.createElement(t);if(x!=null)n.textContent=x;if(c)n.className=c;return n}
function call(b){return fetch('/api/story/desk',{method:b?'POST':'GET',cache:'no-store',headers:Object.assign({Authorization:'Bearer '+key},b?{'Content-Type':'application/json'}:{}),body:b?JSON.stringify(b):undefined}).then(function(r){return r.json().then(function(d){if(!r.ok)throw new Error(d.error);list=d.leads;al=d.alerts;draw()})}).catch(function(e){$('sum').textContent=e.message||'That didn’t work. Check your connection.';$('sum').scrollIntoView();document.querySelectorAll('button').forEach(function(x){x.disabled=false})})}
function btn(t,go,c){var b=el('button',t,c);b.type='button';b.onclick=function(){go(b)};return b}
function reach(r){var d=r.replace(/\D/g,'');if(/^0\d{9}$/.test(d))d='84'+d.slice(1);if(/@.+\./.test(r))return 'mailto:'+r;if(/^\+?[\d\s().-]+$/.test(r)&&d.length>6)return (/^84/.test(d)?'https://zalo.me/':'https://wa.me/')+d;return 'https://t.me/'+r.replace(/^@/,'')}
function box(p){var li=el('li',null,'c');li.append(el('p',p.name+(p.biz?', '+p.biz:''),'q'));if(p.about==='sponsor')li.append(el('p',(p.want.some(function(x){return x.indexOf('invest')===0})?'Investor':'Sponsor')+(p.want.length?': '+p.want.map(function(x){return W[x]}).join(', '):'')+(p.lang==='vi'?' (in Vietnamese)':''),''));else li.append(el('p','Website: '+T[p.tier]+(p.extras&&p.extras.length?' + '+p.extras.map(function(x){return X[x]}).join(', '):''),''));
if(K[p.kind])li.append(el('p',K[p.kind].name+(p.goals&&p.goals.length?': '+p.goals.map(function(x){return K[p.kind].goals[x]}).join(', '):''),''));
if(p.story)li.append(el('p',p.story,'s'));if(p.link)li.append(el('p',p.link,'w'));
li.append(el('p',p.reach+', '+new Date(p.at).toLocaleString('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'}),'w'));
var a=el('a','Answer','b main');a.href=reach(p.reach);a.target='_blank';a.rel='noopener noreferrer';li.append(a);
li.append(btn(p.done?'Mark as new':'Answered',function(b){b.disabled=true;call({id:p.id,act:'done'})}));
li.append(btn('Delete',function(b){if(b.dataset.sure){b.disabled=true;call({id:p.id,act:'delete'})}else{b.dataset.sure=1;b.textContent='Tap again to delete for good'}}));return li}
function part(t,items){if(!items.length)return;var ul=el('ul');ul.append.apply(ul,items.map(box));$('all').append(el('h2',t+' ('+items.length+')'),ul)}
function draw(){var w=list.filter(function(p){return !p.done});$('top').hidden=false;$('tg').hidden=false;$('all').replaceChildren();
$('sum').textContent=!list.length?'Nobody has asked yet.':w.length?w.length+' waiting for an answer.':'All answered.';
part('Waiting for you',w);part('Answered',list.filter(function(p){return p.done}));
$('tgs').textContent=al.on?'On. Requests go to you through @'+al.bot+'.':al.bot?'@'+al.bot+' is saved. One step left.':'Off. Connect a bot and every request lands in your Telegram the moment it’s sent.';
$('tgsetup').hidden=!!al.bot;$('tgfind').hidden=!al.bot||al.on;$('stop').hidden=!al.bot}
$('again').onclick=function(){call()};$('save').onclick=function(){this.disabled=true;call({act:'tg-token',token:$('tok').value.trim()});$('tok').value=''};
$('find').onclick=function(){this.disabled=true;call({act:'tg-find'})};$('stop').onclick=function(){this.disabled=true;call({act:'tg-stop'})};
if(key)call();else $('sum').textContent='Open this page with your full private link.';
</script></body></html>`.replace("@@T@@", JSON.stringify(TIERS)).replace("@@X@@", JSON.stringify(EXTRAS)).replace("@@K@@", JSON.stringify(KINDS)).replace("@@W@@", JSON.stringify(WANTS));

export default async (req, context) => {
  if (new URL(req.url).pathname === "/website-desk") {
    const nonce = crypto.randomUUID();
    return new Response(PAGE.replaceAll("@@N@@", nonce), { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex", "Referrer-Policy": "no-referrer", "X-Frame-Options": "DENY",
      "Content-Security-Policy": `default-src 'none'; connect-src 'self'; font-src 'self'; img-src 'self'; style-src 'nonce-${nonce}'; script-src 'nonce-${nonce}'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'` } });
  }
  if (!isZac(req)) return json({ error: "This link doesn’t open the page. Use the full private link." }, 401);
  try {
    let shown = null;
    if (req.method === "POST") {
      if (!sameSite(req)) return json({ error: "Not allowed." }, 403);
      const b = await body(req);
      try {
        if (b.act === "tg-token") shown = await setToken(context, String(b.token || ""));
        else if (b.act === "tg-find") shown = await findChat(context);
        else if (b.act === "tg-stop") shown = await stopAlerts(context);
        else if (isId(String(b.id))) await act(context, b);
      } catch (e) { return json({ error: e.message }, 422); }
    } else if (req.method !== "GET") return json({ error: "Not allowed." }, 405);
    const list = await read(context);
    return json({ leads: list.map(({ key, ...p }) => p), alerts: shown || shownAlerts(await alerts(context)) });
  } catch (e) { console.error(e); return json({ error: "That didn’t work. Try again." }, 502); }
};
export const config = { path: ["/website-desk", "/api/story/desk"], rateLimit: { windowLimit: 90, windowSize: 60, aggregateBy: ["ip", "domain"] } };
