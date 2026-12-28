/* The top of /websites/: the headline is painted on, then the wall changes colour and photo with one sweep of the brush.
   The paint is in /assets/img/paint/ (drawn by _build/paint/). The words and the photo’s edges are three grey pictures on top of each other: where the paint is, when it lands, and how thick it is. The words are flat paint, so their third picture is the time again, sixteen times finer: up, down, up, down. */
(function () {
  var box = document.getElementById('paint'); if (!box) return;
  var cv = box.querySelector('canvas'), pw = box.querySelector('.ptop-words'), pic = box.querySelector('picture'), hold = box.querySelector('.hold'), dabs = [].slice.call(box.querySelectorAll('.dab'));
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches, small = matchMedia('(max-width: 960px)'), save = navigator.connection && navigator.connection.saveData;
  var gl = cv.getContext('webgl', { alpha: false, antialias: false, depth: false, preserveDrawingBuffer: matchMedia('(prefers-reduced-motion: reduce)').matches }), D = '/assets/img/paint/', V = '?v=' + box.dataset.v, Q = JSON.parse(box.dataset.looks);
  function give() { box.classList.remove('wait', 'wet'); }                       // no drawing here: the finished words are a picture
  if (!gl) return give();
  // No graphics chip (a search engine's renderer, Google's speed test, a few old phones): the processor would draw every frame and the page would stall.
  // There the finished painting is shown instead. Google's phone test, Dec 28, 2026: 9 seconds of blocking without this, on a page that sells websites.
  var info = gl.getExtension('WEBGL_debug_renderer_info'), chip = info ? String(gl.getParameter(info.UNMASKED_RENDERER_WEBGL)) : '';
  if (/swiftshader|llvmpipe|software|basic render/i.test(chip)) return give();
  var FS = 'precision highp float;varying vec2 p;uniform vec2 R;uniform vec4 bw,bp;uniform vec3 g0,g1,f0,f1,s0,s1;uniform float S,T,P,Z,flat_;uniform vec4 c0,c1;uniform sampler2D W,L,E,A,B;' +
    'vec4 cov(sampler2D t,vec2 u,vec4 c){float a=bp.z/bp.w,z=1./c.w;vec2 k=a>c.x?vec2(1.,c.x/a):vec2(a/c.x,1.);k*=z;vec2 o=(1.-k)*vec2(c.y,c.z);return texture2D(t,o+u*k);}' +
    'vec4 pk(sampler2D t,vec2 q){q.y=clamp(q.y,.003,.997);return vec4(texture2D(t,vec2(q.x,(q.y+2.)/3.)).r,texture2D(t,vec2(q.x,(q.y+1.)/3.)).r,0.,texture2D(t,vec2(q.x,q.y/3.)).r);}' +
    'void main(){vec4 w=texture2D(W,p/R);float d=S-w.g;float s=mix(smoothstep(0.,.025,d),S,flat_);float wet=s*(1.-smoothstep(.0,.16,d))*(1.-flat_)*step(S,1.15);' +
    'vec3 c=mix(g0,g1,s)*(.93+.14*w.r)+wet*.10*(w.r-.2);' +
    'vec2 u=(p-bp.xy)/bp.zw;if(u.x>0.&&u.y>0.&&u.x<1.&&u.y<1.){vec4 e=pk(E,u);float m=clamp((e.a-.06)/.88,0.,1.)*smoothstep(0.,.03,P-e.g*.96);float x=mix(smoothstep(0.,.03,S*1.25-.22-e.g*.96),S,flat_);' +
    'vec3 h=x<.003?cov(A,u,c0).rgb:x>.997?cov(B,u,c1).rgb:mix(cov(A,u,c0).rgb,cov(B,u,c1).rgb,x);c=mix(c,h,m);}' +
    'vec2 q=(p-bw.xy)/bw.zw;if(q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.){vec4 l=pk(L,q);float n=min(floor(l.g*16.),15.),g=(n+mix(l.r,1.-l.r,mod(n,2.)))/16.,m=clamp((l.a-.06)/.88,0.,1.)*smoothstep(0.,.006,T-g*.985);c=mix(c,mix(mix(f0,f1,s),mix(s0,s1,s),step(Z,g)),m);}' +
    'gl_FragColor=vec4(c,1.);}';
  function sh(t, s) { var o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; }
  var G = gl.createProgram(); gl.attachShader(G, sh(gl.VERTEX_SHADER, 'attribute vec2 a;varying vec2 p;uniform vec2 R;void main(){p=vec2(a.x*.5+.5,.5-a.y*.5)*R;gl_Position=vec4(a,0.,1.);}')); gl.attachShader(G, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(G);
  if (!gl.getProgramParameter(G, gl.LINK_STATUS)) return give();
  gl.useProgram(G); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(G, 0, 'a'); gl.vertexAttribPointer(gl.getAttribLocation(G, 'a'), 2, gl.FLOAT, false, 0, 0);
  var loc = {}; function U(n) { return loc[n] || (loc[n] = gl.getUniformLocation(G, n)); }
  ['W', 'L', 'E', 'A', 'B'].forEach(function (n, i) { gl.uniform1i(U(n), i); });
  function rgb(h) { return [1, 3, 5].map(function (i) { return parseInt(h.slice(i, i + 2), 16) / 255; }); }
  function get(src) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = src; }); }
  function tex(img, unit) {
    var t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + (unit || 0)); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img); [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); }); return t;
  }
  function use(t, unit) { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); }
  var photo = [], edge = {};
  function load(i) { return photo[i] || (photo[i] = get(Q[i].src + '-' + (small.matches ? Q[i].small : Q[i].big) + '.webp').then(function (im) { return { t: tex(im, 3), r: im.naturalWidth / im.naturalHeight }; })); }
  function edges() { var k = small.matches ? 'tall' : 'wide'; return edge[k] || (edge[k] = get(D + 'edge-' + k + '.webp' + V).then(function (im) { return tex(im, 2); })); }

  var now = 0, last = 0, from = 0, to = 0, S = 0, T = still ? 1.1 : 0, P = still ? 1.1 : 0, A, B, za = 0, zb = 0, wait = 0, auto = !still && !save, seen = true, raf = 0, words, ed, dpr = 1, moving = false;
  function look(i) { var q = Q[i]; for (var k in q.css) box.style.setProperty('--' + k, q.css[k]); dabs.forEach(function (d, j) { d.setAttribute('aria-pressed', String(j === i)); }); }
  function size() { var r = cv.getBoundingClientRect(); dpr = Math.min(devicePixelRatio || 1, 2); var w = Math.round(r.width * dpr), h = Math.round(r.height * dpr); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; gl.viewport(0, 0, w, h); } draw(); }
  function draw() {
    if (!A || !words || !ed) return;
    var c = cv.getBoundingClientRect(), w = pw.getBoundingClientRect(), b = pic.getBoundingClientRect(), up = small.matches, lift = Math.min(b.height * .24, 130);
    var x = b.left - c.left - (up ? 0 : b.width * .17), y = b.top - c.top - (up ? lift : 0), bw = b.width * (up ? 1 : 1.17), bh = b.height + (up ? lift : 0);
    gl.uniform2f(U('R'), cv.width, cv.height); gl.uniform4f(U('bw'), (w.left - c.left) * dpr, (w.top - c.top) * dpr, w.width * dpr, w.height * dpr); gl.uniform4f(U('bp'), x * dpr, y * dpr, bw * dpr, bh * dpr);
    var a = Q[from], n = Q[to]; [['g', 'bg'], ['f', 'fg'], ['s', 'story']].forEach(function (k) { gl.uniform3fv(U(k[0] + '0'), rgb(a[k[1]])); gl.uniform3fv(U(k[0] + '1'), rgb(n[k[1]])); });
    gl.uniform1f(U('S'), S); gl.uniform1f(U('T'), T); gl.uniform1f(U('P'), P); gl.uniform1f(U('flat_'), still ? 1 : 0);
    function fit(u, o, q, z) { var f = up && q.pos2 || q.pos; gl.uniform4f(U(u), o.r, f[0], f[1], 1 + .07 * (1 - Math.exp(-z / 7))); }      // the photo comes closer, slowly
    fit('c0', A, a, za); fit('c1', B || A, n, zb); use(words, 1); use(ed, 2); use(A.t, 3); use((B || A).t, 4); use(wall, 0); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  var slow = 0;
  function step(t) {
    // A chip that can't keep up (twenty frames in a row slower than 16 a second, once the words are on): the painting stops repainting by itself. The play button starts it again.
    if (auto && !moving && T >= 1.1) { slow = t - last > 60 ? slow + 1 : 0; if (slow > 20) { auto = false; sign(); } }
    raf = 0; var d = Math.min(.05, (t - last) / 1000 || 0); last = t;
    if (P < 1.1) P += d / 1.35; if (P > .3 && T < 1.1) T += d / 4.1;
    if (moving) { S += d / (still ? .45 : 1.75); if (S > .6 && !moving.said) { moving.said = 1; look(to); } if (S >= (still ? 1 : 1.2)) { from = to; A = B; za = zb; S = 0; moving = false; wait = 0; load((from + 1) % Q.length); } }
    if (auto) { za += d; zb += moving && S > .2 ? d : 0; if (!moving && T >= 1.1) { wait += d; if (wait > 5) go((from + 1) % Q.length); } }
    draw(); next();
  }
  function next() { if (!raf && seen && !document.hidden && (auto || moving || T < 1.1 || P < 1.1)) { raf = requestAnimationFrame(step); } }
  function wake() { last = performance.now(); next(); }
  function go(i) { if (moving || i === from) return; moving = { said: 0 }; load(i).then(function (o) { to = i; B = o; zb = 0; S = 0; wake(); }, function () { moving = false; }); wait = 0; }
  function sign() { hold.setAttribute('aria-pressed', String(!auto)); hold.setAttribute('aria-label', auto ? 'Pause the painting' : 'Play the painting'); }
  hold.addEventListener('click', function () { auto = !auto; sign(); wake(); });
  dabs.forEach(function (d, i) { d.addEventListener('click', function () { auto = false; sign(); go(i); }); });

  var kind = box.dataset.words, name = 'words' + (kind ? '-' + kind : ''), wall;
  Promise.all([get(D + name + (small.matches ? '-s' : '') + '.webp' + V), get(D + 'wall.webp' + V), edges(), load(0)]).then(function (r) {
    pw.style.setProperty('--a', r[0].naturalWidth / r[0].naturalHeight * 3); gl.uniform1f(U('Z'), JSON.parse(box.dataset.last)[kind || '']); words = tex(r[0], 1); wall = tex(r[1], 0); ed = r[2]; A = r[3];
    box.classList.add('wet'); box.classList.remove('wait'); sign(); size(); wake(); load(1);
    if (window.ResizeObserver) new ResizeObserver(size).observe(cv); else addEventListener('resize', size);
    small.addEventListener('change', function () { edges().then(function (e) { ed = e; draw(); }); });
    if (window.IntersectionObserver) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; wake(); }).observe(box);
    document.addEventListener('visibilitychange', wake);
    cv.addEventListener('webglcontextlost', function () { auto = false; give(); });
  }).catch(give);
})();
