// The drawing kit behind /play/: sky, water, plants, people and a camera that never cuts.
// Everything is made of simple shapes in code, so there are no 3D files to load.
import {
  AdditiveBlending, BackSide, BoxGeometry, BufferAttribute, BufferGeometry, CapsuleGeometry, Color, ConeGeometry, CylinderGeometry, DirectionalLight, DoubleSide, Euler, Fog, Group,
  HemisphereLight, IcosahedronGeometry, InstancedMesh, LatheGeometry, MathUtils, Matrix4, Mesh, MeshBasicMaterial, MeshStandardMaterial, PCFShadowMap, PointLight, PerspectiveCamera, PlaneGeometry,
  Quaternion, Scene, ShaderMaterial, SphereGeometry, SRGBColorSpace, ACESFilmicToneMapping, TorusGeometry, Vector2, Vector3, WebGLRenderer
} from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

export { Group, Mesh, Vector3, Color, InstancedMesh, MathUtils, PointLight as Light };
export const LOOK = { blink: true };
export const PI = Math.PI, sin = Math.sin, cos = Math.cos, abs = Math.abs, min = Math.min, max = Math.max;
export const clamp = (v, a = 0, b = 1) => min(b, max(a, v)), lerp = (a, b, k) => a + (b - a) * k, ease = t => (t = clamp(t), t * t * t * (t * (t * 6 - 15) + 10));
export function dice(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// ---------------------------------------------------------------- shapes, joined into one mesh with a colour on every corner
const C = new Color(), M4 = new Matrix4(), Q = new Quaternion(), EU = new Euler(), V1 = new Vector3(), V2 = new Vector3();
export const PAINT = new MeshStandardMaterial({ vertexColors: true, roughness: .82, metalness: 0 });
export const FLAT = new MeshStandardMaterial({ vertexColors: true, roughness: .9, metalness: 0, flatShading: true });
export const LEAF = new MeshStandardMaterial({ vertexColors: true, roughness: .8, side: DoubleSide });
export const GOLD = new MeshStandardMaterial({ vertexColors: true, roughness: .28, metalness: .35, emissive: '#7a4a00', emissiveIntensity: .55 });
export const GLOW = new MeshBasicMaterial({ vertexColors: true, toneMapped: false });
export const ball = (r = 1, d = 16) => new SphereGeometry(r, d, Math.ceil(d * .7)), box = (x, y, z) => new BoxGeometry(x, y, z), rod = (a, b, h, n = 12) => new CylinderGeometry(a, b, h, n), pill = (r, h, n = 10) => new CapsuleGeometry(r, h, 5, n),
  ring = (r, t, arc = PI * 2, n = 24) => new TorusGeometry(r, t, 8, n, arc), cone = (r, h, n = 8) => new ConeGeometry(r, h, n), blob = (r, d = 1) => new IcosahedronGeometry(r, d), lathe = (pts, n = 18) => new LatheGeometry(pts.map(p => new Vector2(p[0], p[1])), n);
export class Bag {
  constructor() { this.list = []; }
  add(geo, colour, p = [0, 0, 0], r = [0, 0, 0], s = [1, 1, 1], colour2) {   // colour2: the colour at the bottom, for a cheap shadow under leaves and roofs
    const g = geo.clone(); if (typeof s === 'number') s = [s, s, s];
    g.applyMatrix4(M4.compose(V1.set(...p), Q.setFromEuler(EU.set(r[0], r[1], r[2], 'XYZ')), V2.set(...s)));
    const n = g.attributes.position.count, a = new Float32Array(n * 3), top = new Color(colour), low = colour2 !== undefined ? new Color(colour2) : top; let y0 = 1e9, y1 = -1e9;
    if (colour2 !== undefined) for (let i = 0; i < n; i++) { const y = g.attributes.position.getY(i); y0 = min(y0, y); y1 = max(y1, y); }
    for (let i = 0; i < n; i++) { C.copy(low); if (colour2 !== undefined) C.lerp(top, (g.attributes.position.getY(i) - y0) / (y1 - y0 || 1)); a[i * 3] = C.r; a[i * 3 + 1] = C.g; a[i * 3 + 2] = C.b; }
    g.setAttribute('color', new BufferAttribute(a, 3)); g.deleteAttribute('uv');
    if (!g.index) g.setIndex([...Array(n).keys()]);
    this.list.push(g); return this;
  }
  geo() { return mergeGeometries(this.list); }
  mesh(mat = PAINT, cast = true, get = true) { const m = new Mesh(this.geo(), mat); m.castShadow = cast; m.receiveShadow = get; return m; }
}
export const one = (geo, colour, p, r, s, mat) => new Bag().add(geo, colour, p, r, s).mesh(mat);
export function many(geo, mat, spots, cast = true) {      // spots: [x, y, z, turn, size, tint?]
  const m = new InstancedMesh(geo, mat, spots.length);
  spots.forEach((s, i) => { m.setMatrixAt(i, M4.compose(V1.set(s[0], s[1], s[2]), Q.setFromEuler(EU.set(0, s[3] || 0, 0, 'XYZ')), V2.setScalar(s[4] || 1))); if (s[5]) m.setColorAt(i, C.set(s[5])); });
  m.castShadow = cast; m.receiveShadow = true; m.computeBoundingSphere(); return m;
}

// ---------------------------------------------------------------- plants, ground, houses
function rough(geo, amt, rnd) { const p = geo.attributes.position, seen = new Map(); for (let i = 0; i < p.count; i++) { const k = [p.getX(i), p.getY(i), p.getZ(i)].map(v => v.toFixed(3)).join(); if (!seen.has(k)) seen.set(k, 1 + (rnd() - .5) * amt); const f = seen.get(k); p.setXYZ(i, p.getX(i) * f, p.getY(i) * f, p.getZ(i) * f); } geo.computeVertexNormals(); return geo; }
export function treeGeo(seed, leaf = '#3f7d33', dark = '#2a5c2e', h = 3.2) {
  const R = dice(seed), b = new Bag(); b.add(rod(.09, .2, h, 7), '#6b4d34', [0, h / 2, 0], [0, 0, (R() - .5) * .12]);
  for (let i = 0; i < 6; i++) { const a = i * 2.1 + R(), r = i ? .8 + R() * .5 : 0, s = 1.05 + R() * .55; b.add(rough(blob(s, 1), .3, R), leaf, [cos(a) * r, h + (i ? R() * 1.1 - .2 : 1.2), sin(a) * r], [R() * 3, R() * 3, 0], [1, .8, 1], dark); }
  return b.geo();
}
export function frond(len = 2.3, droop = 1.25) {            // one palm leaf: a bent spine with two rows of leaflets
  const n = 15, pos = [], col = [], a = new Color('#7fae3c'), d = new Color('#2f6a2a');
  const at = t => [len * (t - .12 * t * t), .55 * t - droop * t * t, 0];
  for (let i = 1; i < n; i++) { const t = i / n, p = at(t), q = at(t + .055), w = .62 * sin(PI * (.12 + t * .84)); for (const s of [-1, 1]) { pos.push(p[0], p[1], 0, q[0], q[1], 0, p[0] + .3 * len * .32, p[1] - .2 - w * .28, s * w); C.copy(d).lerp(a, t); for (let k = 0; k < 3; k++) col.push(C.r * (k === 2 ? 1.25 : 1), C.g * (k === 2 ? 1.2 : 1), C.b); } }
  const g = new BufferGeometry(); g.setAttribute('position', new BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('color', new BufferAttribute(new Float32Array(col), 3)); g.setIndex([...Array(pos.length / 3).keys()]); g.computeVertexNormals(); return g;
}
export const bend = (h, lean) => t => new Vector3(lean * t * t, h * t, 0);
export function palmGeo(h = 8, lean = 1.2, seed = 1, nuts = true) {
  const R = dice(seed), curve = bend(h, lean), n = Math.round(h * 5), list = [], pos = [], col = [], idx = [], S = 9, a = new Color('#a08a6c'), d = new Color('#6f5a43');
  for (let i = 0; i <= n; i++) { const t = i / n, c = curve(t), r = lerp(.19, .115, t) * (i % 2 ? 1.07 : .97) + (t < .06 ? (.06 - t) * 1.6 : 0); for (let k = 0; k < S; k++) { const w = k / S * PI * 2; pos.push(c.x + cos(w) * r, c.y, sin(w) * r); C.copy(i % 2 ? a : d); col.push(C.r, C.g, C.b); } }
  for (let i = 0; i < n; i++) for (let k = 0; k < S; k++) { const p = i * S + k, q = i * S + (k + 1) % S; idx.push(p, p + S, q, q, p + S, q + S); }
  const g = new BufferGeometry(); g.setAttribute('position', new BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('color', new BufferAttribute(new Float32Array(col), 3)); g.setIndex(idx); g.computeVertexNormals(); list.push(g);
  const T = curve(1);
  for (let i = 0; i < 13; i++) { const f = frond(2.2 + R() * .7, .9 + R() * 1.1); f.applyMatrix4(M4.compose(T, Q.setFromEuler(EU.set(0, i / 13 * PI * 2 + R() * .3, (R() - .35) * .7, 'YXZ')), V2.setScalar(1))); list.push(f); }
  if (nuts) { const b = new Bag(); for (let i = 0; i < 6; i++) { const w = i / 6 * PI * 2 + .3; b.add(ball(.15, 10), i % 3 ? '#9fb441' : '#c2b04a', [T.x + cos(w) * .26, T.y - .2 - R() * .14, sin(w) * .26], [0, 0, 0], [1, 1.18, 1], '#5d7a2b'); } list.push(b.geo()); }
  return mergeGeometries(list.map(x => { if (x.attributes.uv) x.deleteAttribute('uv'); return x; }));
}
export function tuftGeo(colour = '#7cb342', root = '#3c6e2a') {
  const R = dice(5), b = new Bag(); for (let i = 0; i < 6; i++) { const a = R() * 6.28, h = .12 + R() * .17; b.add(cone(.017, h, 3), colour, [cos(a) * .1 * R(), h / 2, sin(a) * .1 * R()], [(R() - .5) * .7, a, (R() - .5) * .7], [1, 1, 1], root); } return b.geo();
}
export function ground(w, d, colour, colour2, z = 0, seed = 3, bumps = .12) {
  const g = new PlaneGeometry(w, d, 60, 60); g.rotateX(-PI / 2); const p = g.attributes.position, col = [], a = new Color(colour), b = new Color(colour2), R = dice(seed);
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getZ(i), n = .5 + .25 * sin(x * .31 + 1.7) * cos(y * .27) + .25 * sin(x * .13 - y * .19) + (R() - .5) * .3; p.setY(i, (abs(x) < 7 ? 0 : 1) * bumps * sin(x * .4) * cos(y * .33)); C.copy(a).lerp(b, clamp(n)); col.push(C.r, C.g, C.b); }
  g.setAttribute('color', new BufferAttribute(new Float32Array(col), 3)); g.computeVertexNormals(); const m = new Mesh(g, PAINT); m.receiveShadow = true; m.position.z = z; return m;
}
export function houseGeo(wall = '#8d6a45', roof = '#9a4b36', stilts = 1.5) {
  const b = new Bag(); if (stilts) for (const x of [-1.5, 0, 1.5]) for (const z of [-1.1, 1.1]) b.add(rod(.07, .07, stilts, 6), '#5a4431', [x, stilts / 2, z]);
  b.add(box(3.6, .1, 2.8), '#6e5239', [0, stilts, 0]).add(box(3.4, 1.7, 2.6), wall, [0, stilts + .9, 0], [0, 0, 0], [1, 1, 1], '#5f4730');
  for (const s of [-1, 1]) b.add(box(4.2, .08, 1.95), roof, [0, stilts + 2.15, s * .8], [s * .62, 0, 0]);
  b.add(box(.75, 1.25, .06), '#3b2c20', [.6, stilts + .7, 1.32]).add(box(.7, .55, .06), '#33404c', [-.8, stilts + 1.05, 1.32]);
  if (stilts) b.add(box(.7, .06, 1.9), '#6e5239', [.6, stilts / 2, 2.0], [.72, 0, 0]);
  return b.geo();
}
export function hills(colour, colour2, r, h, n = 16, seed = 2, y = 0) {
  const R = dice(seed), b = new Bag(); for (let i = 0; i < n; i++) { const a = i / n * PI * 2 + R() * .2, s = h * (.55 + R() * .8); b.add(rough(blob(1, 2), .22, R), colour, [cos(a) * r, y - s * .15, sin(a) * r], [0, R() * 6, 0], [r * .3, s, r * .2], colour2); } return b.mesh(PAINT, false, false);
}

// ---------------------------------------------------------------- sky and water
const NOISE = `float h2(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);} float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);} float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}`;
export const SKIES = {
  farm:    { top: '#2f7fd6', low: '#cfe8f7', sun: [.45, .75, .5], sunC: '#fff0d2', sunI: 3.3, hs: '#cfe6ff', hg: '#8b9a5c', hi: 1.45, near: 30, far: 130, cloud: .9, star: 0, ex: 1.0 },
  river:   { top: '#2a78cf', low: '#d4ebf6', sun: [-.5, .72, .5], sunC: '#fff2d8', sunI: 3.2, hs: '#d3e9ff', hg: '#93a27a', hi: 1.5, near: 40, far: 150, cloud: .85, star: 0, ex: 1.0 },
  dawn:    { top: '#40618f', low: '#ffc58c', sun: [.5, .2, -.75], sunC: '#ffb067', sunI: 3.0, hs: '#d3c4d2', hg: '#6d6468', hi: 1.4, near: 14, far: 90, cloud: .5, star: .1, ex: 1.0 },
  morning: { top: '#3f8ad4', low: '#f3e6cf', sun: [.5, .45, -.7], sunC: '#ffe3b4', sunI: 3.2, hs: '#d9e6f4', hg: '#7d8a70', hi: 1.45, near: 25, far: 130, cloud: .7, star: 0, ex: 1.0 },
  hall:    { top: '#10151f', low: '#1c2636', sun: [.25, 1, .35], sunC: '#fff4e2', sunI: 3.4, hs: '#c3d6f2', hg: '#4a5a78', hi: 1.5, near: 22, far: 60, cloud: 0, star: 0, ex: 1.0 },
  night:   { top: '#060b1d', low: '#1c2b52', sun: [-.5, .6, .4], sunC: '#9db9ff', sunI: 1.25, hs: '#5470b5', hg: '#141a2c', hi: .9, near: 16, far: 90, cloud: .25, star: 1, ex: 1.05 },
  stage:   { top: '#070509', low: '#23090d', sun: [.35, 1, .12], sunC: '#fff0e0', sunI: 3.1, hs: '#ffc9bb', hg: '#6b4540', hi: 1.75, near: 20, far: 62, cloud: 0, star: 0, ex: 1.05 },
  city:    { top: '#3d7fcc', low: '#f3dcc0', sun: [-.22, .9, .25], sunC: '#ffe6bd', sunI: 3.1, hs: '#dbe8f7', hg: '#a19680', hi: 1.55, near: 40, far: 150, cloud: .8, star: 0, ex: 1.0 },
  mount:   { top: '#5b8fc4', low: '#dfe9ea', sun: [-.5, .55, .2], sunC: '#fff0d8', sunI: 2.9, hs: '#d2e2ee', hg: '#5f7350', hi: 1.3, near: 26, far: 120, cloud: 1, star: 0, ex: 1.0 },
  dust:    { top: '#3b7ecb', low: '#f6cf9f', sun: [.6, .5, .35], sunC: '#ffcf8f', sunI: 3.3, hs: '#efe6d8', hg: '#a8704e', hi: 1.45, near: 24, far: 115, cloud: .6, star: 0, ex: 1.0 }
};
function makeSky() {
  const mat = new ShaderMaterial({ side: BackSide, depthWrite: false, depthTest: false, uniforms: { top: { value: new Color() }, low: { value: new Color() }, sun: { value: new Vector3() }, sunC: { value: new Color() }, cloud: { value: 1 }, star: { value: 0 }, t: { value: 0 } },
    vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*vec4(mat3(modelViewMatrix)*position,1.);}',
    fragmentShader: `varying vec3 d;uniform vec3 top,low,sun,sunC;uniform float cloud,star,t;${NOISE}
      void main(){vec3 n=normalize(d);float y=max(n.y,0.);vec3 c=mix(low,top,pow(smoothstep(0.,.85,y),.62));float s=max(dot(n,normalize(sun)),0.);c+=sunC*(pow(s,420.)*1.2+pow(s,14.)*.16)*step(.001,cloud+star);
      vec2 q=n.xz/(n.y+.32)*1.5+vec2(t*.006,0.);float f=smoothstep(.5,.82,fbm(q*1.4))*smoothstep(.02,.22,n.y);c=mix(c,mix(low,vec3(1.),.65),f*cloud*.8);
      if(star>0.){vec2 g=n.xz/(n.y+.4)*70.;float h=h2(floor(g));c+=star*step(.985,h)*smoothstep(.45,.0,length(fract(g)-.5))*smoothstep(.03,.4,n.y)*(.5+.5*sin(t*2.+h*90.));}
      gl_FragColor=vec4(c,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }` });
  const m = new Mesh(new SphereGeometry(10, 32, 20), mat); m.frustumCulled = false; m.renderOrder = -10; return m;
}
export function water(G, w, d, deep = '#1d5a4c', shallow = '#3f8f76') {
  const mat = new ShaderMaterial({ uniforms: { t: { value: 0 }, deep: { value: new Color(deep) }, shal: { value: new Color(shallow) }, top: G.sky.material.uniforms.top, low: G.sky.material.uniforms.low, sun: G.sky.material.uniforms.sun, sunC: G.sky.material.uniforms.sunC, fogC: { value: G.scene.fog.color }, fn: { value: 1 }, ff: { value: 1 }, wake: { value: [0, 1, 2, 3].map(() => new Vector3(0, 0, 0)) } },
    vertexShader: 'varying vec3 w;varying float z;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;p.y+=.04*sin(p.x*.6+p.z*.8);vec4 v=viewMatrix*p;z=-v.z;gl_Position=projectionMatrix*v;}',
    fragmentShader: `varying vec3 w;varying float z;uniform float t,fn,ff;uniform vec3 deep,shal,top,low,sun,sunC,fogC;uniform vec3 wake[4];${NOISE}
      void main(){vec2 p=w.xz;float e=.07;vec2 q=p*1.1+vec2(t*.25,t*.12),r=p*2.7-vec2(t*.3,-t*.2);float a=ns(q)+.5*ns(r),b=ns(q+vec2(e,0.))+.5*ns(r+vec2(e*2.4,0.)),c=ns(q+vec2(0.,e))+.5*ns(r+vec2(0.,e*2.4));
      vec2 g=vec2(a-b,a-c)/e*.13;float foam=0.;
      for(int i=0;i<4;i++){float dd=length(p-wake[i].xy),s=wake[i].z;if(s>0.){float rg=sin(dd*9.-t*9.)*exp(-dd*1.1)*s;g+=normalize(p-wake[i].xy+.001)*rg*.35;foam+=s*smoothstep(.95,.1,dd+.35*ns(p*9.+t*3.));}}
      vec3 n=normalize(vec3(g.x,1.,g.y)),v=normalize(cameraPosition-w);float fr=.03+.75*pow(1.-max(dot(n,v),0.),4.);vec3 R=reflect(-v,n);vec3 sk=mix(low,top,pow(smoothstep(0.,.85,abs(R.y)),.62));
      vec3 col=mix(mix(deep,shal,.35+.5*a*.6),sk,fr);col+=sunC*pow(max(dot(R,normalize(sun)),0.),180.)*1.3;col=mix(col,vec3(.95,.98,1.),clamp(foam,0.,.85));
      col=mix(col,fogC,smoothstep(fn,ff,z));gl_FragColor=vec4(col,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }` });
  const m = new Mesh(new PlaneGeometry(w, d, 40, 40).rotateX(-PI / 2), mat); m.tick = dt => { const u = mat.uniforms; u.t.value += dt; u.fn.value = G.scene.fog.near; u.ff.value = G.scene.fog.far; }; m.wake = mat.uniforms.wake.value; return m;
}
export function fence(w, h) {                                  // chain link: drawn lines, see-through between them
  return new Mesh(new PlaneGeometry(w, h), new ShaderMaterial({ side: DoubleSide, transparent: true, uniforms: { s: { value: new Vector2(w, h) } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 u;uniform vec2 s;void main(){vec2 p=u*s*5.;float a=abs(fract(p.x+p.y)-.5),b=abs(fract(p.x-p.y)-.5);float l=max(smoothstep(.42,.48,a),smoothstep(.42,.48,b));if(l<.05)discard;gl_FragColor=vec4(vec3(.09,.1,.12),l*.8);}' }));
}
export const hot = colour => new MeshBasicMaterial({ color: colour, toneMapped: false });
export function beam(colour, h = 9, r = 2.2, a = .16) {      // a shaft of stage light
  const g = new CylinderGeometry(.12, r, h, 24, 1, true); g.translate(0, -h / 2, 0);
  return new Mesh(g, new ShaderMaterial({ transparent: true, depthWrite: false, side: DoubleSide, blending: AdditiveBlending, uniforms: { c: { value: new Color(colour) }, a: { value: a } }, vertexShader: 'varying float y;varying float e;void main(){y=uv.y;vec3 n=normalize(normalMatrix*normal);vec4 p=modelViewMatrix*vec4(position,1.);e=abs(dot(n,normalize(-p.xyz)));gl_Position=projectionMatrix*p;}', fragmentShader: 'varying float y;varying float e;uniform vec3 c;uniform float a;void main(){gl_FragColor=vec4(c,a*pow(y,1.6)*e*e);}' }));
}

// ---------------------------------------------------------------- people
// They face +z. Their left is +x. A pose is a list of turns; the body glides toward the pose it was last given.
const REST = { y: 0, x: 0, z: 0, body: [0, 0, 0], chest: [0, 0, 0], head: [0, 0, 0], sl: [0, 0, .12], sr: [0, 0, .12], el: -.15, er: -.15, ll: [0, 0, .04], lr: [0, 0, .04], kl: 0, kr: 0 };
export const POSES = {
  rest: {}, proud: { chest: [-.08, 0, 0], head: [-.05, 0, 0], sl: [.05, 0, .3], sr: [.05, 0, .3], el: -.5, er: -.5 },
  flex: { chest: [-.1, 0, 0], sl: [0, 0, 1.5], sr: [0, 0, 1.5], el: -2.0, er: -2.0, up: 1 },
  climbL: { sl: [-2.75, 0, .1], sr: [-1.75, 0, .2], el: -.75, er: -1.05, ll: [-1.0, 0, .55], lr: [-1.65, 0, .55], kl: 1.45, kr: 2.0, head: [-.45, .15, 0], chest: [.15, 0, .07] },
  climbR: { sr: [-2.75, 0, .1], sl: [-1.75, 0, .2], er: -.75, el: -1.05, lr: [-1.0, 0, .55], ll: [-1.65, 0, .55], kr: 1.45, kl: 2.0, head: [-.45, -.15, 0], chest: [.15, 0, -.07] },
  stance: { y: -.13, body: [.3, 0, 0], chest: [.22, 0, 0], head: [-.42, 0, 0], sl: [-.95, 0, .22], sr: [-.75, 0, .22], el: -.95, er: -1.05, ll: [-.85, 0, .22], lr: [-.35, 0, .24], kl: .78, kr: .62 },
  shoot: { y: -.4, z: .1, body: [.75, 0, 0], chest: [.3, 0, 0], head: [-.8, 0, 0], sl: [-1.7, 0, .15], sr: [-1.7, 0, .15], el: -.35, er: -.35, ll: [-1.75, 0, .15], lr: [.1, 0, .15], kl: 1.75, kr: .95 },
  sprawl: { y: -.42, z: -.25, body: [1.15, 0, 0], chest: [.05, 0, 0], head: [-.7, 0, 0], sl: [-1.35, 0, .35], sr: [-1.35, 0, .35], el: -.7, er: -.7, ll: [.12, 0, .4], lr: [.12, 0, .4], kl: .15, kr: .15 },
  down: { y: -.66, body: [-1.5, 0, 0], chest: [.1, 0, 0], head: [.25, 0, 0], sl: [-.4, 0, 1.0], sr: [-.4, 0, 1.0], el: -.6, er: -.6, ll: [-.5, 0, .25], lr: [-.15, 0, .3], kl: .9, kr: .3 },
  kneel: { y: -.38, body: [.35, 0, 0], chest: [.35, 0, 0], head: [.1, 0, 0], sl: [-.8, 0, .15], sr: [-.6, 0, .15], el: -.3, er: -.3, ll: [-1.55, 0, .1], lr: [.2, 0, .1], kl: 1.5, kr: 1.55 },
  squeeze: { y: -.52, body: [.9, 0, 0], chest: [.5, 0, 0], head: [-.3, 0, 0], sl: [-1.5, 0, -.05], sr: [-1.5, 0, -.05], el: -1.35, er: -1.35, ll: [-1.3, 0, .5], lr: [-.6, 0, .5], kl: 2.0, kr: 1.9 },
  lift: { y: -.05, body: [-.15, 0, 0], chest: [-.15, 0, 0], sl: [-1.9, 0, .1], sr: [-1.9, 0, .1], el: -.7, er: -.7, ll: [-.25, 0, .2], lr: [-.1, 0, .2], kl: .35, kr: .2 },
  carried: { body: [1.45, 0, 0], head: [-.4, 0, 0], sl: [-.9, 0, .7], sr: [-1.4, 0, .7], el: -.4, er: -.4, ll: [-.2, 0, .3], lr: [.3, 0, .2], kl: .8, kr: .5 },
  prone: { body: [PI / 2, 0, 0], head: [-.55, 0, 0] },
  sit: { y: -.33, body: [-.06, 0, 0], chest: [.06, 0, 0], sl: [-.55, 0, .1], sr: [-.55, 0, .1], el: -.75, er: -.75, ll: [-1.5, 0, .08], lr: [-1.5, 0, .08], kl: 1.5, kr: 1.5 },
  ride: { y: -.2, body: [.12, 0, 0], chest: [.1, 0, 0], head: [-.16, 0, 0], sl: [-1.02, 0, .16], sr: [-1.02, 0, .16], el: -.3, er: -.3, ll: [-1.28, 0, .3], lr: [-1.28, 0, .3], kl: 1.42, kr: 1.42 },
  mic: { sl: [-.1, 0, .16], sr: [-1.0, 0, .02], el: -.25, er: -2.05, chest: [0, 0, 0] }, askL: { sr: [-1.35, .5, -.1], er: -.6, sl: [0, 0, .15], chest: [0, .45, 0], head: [0, .35, 0] }, askR: { sr: [-1.35, -.55, .3], er: -.6, sl: [0, 0, .15], chest: [0, -.45, 0], head: [0, -.35, 0] },
  point: { sr: [-1.45, 0, -.05], er: -.12, chest: [0, .1, 0], head: [0, -.12, 0] }, shoulder: { sl: [-1.25, .2, .55], el: -.2, head: [0, .4, 0], chest: [0, .15, 0] },
  carry: { sr: [-.95, 0, .12], er: -2.05, sl: [0, 0, .14] }, wave: { sr: [0, 0, 2.55], er: -.5, head: [0, 0, .06] }, arms: { sl: [0, 0, 2.7], sr: [0, 0, 2.7], el: -.2, er: -.2, head: [-.12, 0, 0] }, talk: { sl: [-.5, 0, .3], sr: [-.7, 0, .3], el: -1.4, er: -1.2 },
  bow: { chest: [.3, 0, 0], head: [.3, 0, 0], sl: [-.3, 0, .1], sr: [-.3, 0, .1] }, tired: { y: -.05, body: [.3, 0, 0], chest: [.45, 0, 0], head: [.25, 0, 0], sl: [-.75, 0, .1], sr: [-.75, 0, .1], el: -.15, er: -.15, ll: [-.42, 0, .1], lr: [-.42, 0, .1], kl: .3, kr: .3 }
};
const TH = .36, SH = .36, HIP = .8;
export function person(o = {}) {
  const S = o.skin || '#a86f47', root = new Group(), hips = new Group(), chest = new Group(), head = new Group(), P = { root, hips, chest, head, o, k: 9, now: JSON.parse(JSON.stringify(REST)), want: REST };
  root.scale.setScalar(o.size || 1); root.add(hips); hips.position.y = HIP; hips.add(chest); chest.position.y = .1;
  const low = new Color(S).multiplyScalar(.8), body = o.shirt || S;
  const T = lathe([[.001, -.05], [.118, -.03], [.128, .06], [.148, .18], [.176, .29], [.19, .36], [.176, .42], [.12, .468], [.06, .492], [.001, .5]]);
  const c = new Bag().add(T, body, [0, 0, 0], [0, 0, 0], [1.06 * (o.wide || 1), 1, .7 * (o.wide || 1)], o.shirt ? undefined : low);
  if (!o.shirt) c.add(ball(.1, 14), S, [.072, .338, .062], [.1, 0, .1], [1, .7, .74]).add(ball(.1, 14), S, [-.072, .338, .062], [.1, 0, -.1], [1, .7, .74]);
  c.add(rod(.058, .078, .13, 14), S, [0, .5, .0]);
  if (o.badge) c.add(rod(.068, .068, .012, 20), o.badge[0], [0, .29, .128], [PI / 2 - .06, 0, 0]).add(rod(.05, .05, .014, 20), o.badge[1], [0, .3, .1295], [PI / 2 - .06, 0, 0]);
  if (o.stripe) c.add(lathe([[.15, .17], [.166, .22], [.176, .26], [.177, .262], [.151, .168]]), o.stripe, [0, 0, 0], [0, 0, 0], [1.085, 1, .73]);
  if (o.suit) c.add(cone(.055, .2, 3), '#f6f6f6', [0, .36, .122], [PI + .1, 0, 0], [1.2, 1, .45]).add(box(.026, .2, .02), '#08090c', [0, .34, .142], [.02, 0, 0]);
  if (o.beads) for (let k = 0; k < 3; k++) for (let i = 0; i < 34; i++) { const a = i / 34 * PI * 2, f = (1 - cos(a)) / 2, dr = [.1, .19, .27][k]; c.add(ball(.0125, 6), '#fbf7ec', [sin(a) * (.092 + k * .012), .505 - dr * f * f, -.075 + f * (.2 + k * .012) + sin(f * PI) * .012]); }
  if (o.strap) c.add(ring(.2, .014, PI * 2, 20), o.strap, [0, .22, 0], [0, .25, .75], [1, 1.3, .62]);
  if (o.scarf) c.add(ring(.1, .04), o.scarf, [0, .475, 0], [PI / 2, 0, 0], [1.2, 1, 1]);
  chest.add(c.mesh());
  const pel = new Bag().add(lathe([[.001, -.11], [.09, -.1], [.135, -.03], [.135, .06], [.125, .11], [.001, .12]]), o.legs || o.shorts || '#30343c', [0, 0, 0], [0, 0, 0], [1.08 * (o.wide || 1), 1, .8 * (o.wide || 1)]);
  if (o.sash) { pel.add(box(.12, .42, .03), o.sash, [.02, -.2, .115], [-.05, 0, 0]).add(ring(.128, .022), o.sash, [0, .08, 0], [PI / 2, 0, 0], [1.08, .84, 1]); pel.add(box(.12, .05, .034), '#f2f2f2', [.02, -.36, .118], [-.05, 0, 0]).add(box(.12, .03, .034), '#27408f', [.02, -.28, .118], [-.05, 0, 0]); }
  hips.add(pel.mesh());
  // head
  chest.add(head); head.position.y = .545; head.scale.setScalar(o.headSize || 1.2);
  const h = new Bag().add(ball(.148, 24), S, [0, .125, 0], [0, 0, 0], [.95, 1.08, .98]);
  for (const s of [-1, 1]) h.add(ball(.034, 10), S, [s * .14, .112, -.008], [0, 0, 0], [.5, 1.05, .8]);
  h.add(ball(.02, 10), S, [0, .095, .15], [0, 0, 0], [1.1, .85, 1]);
  const HC = o.hair || '#14110f', clump = (n, spread, r, y, z, tilt, sc) => { for (let i = 0; i < n; i++) { const a = (i - (n - 1) / 2) * spread; h.add(ball(r, 9), HC, [sin(a) * .13, y - abs(a) * .012 + (i % 2) * .006, cos(a) * z], [tilt, a, (i % 2 ? .25 : -.2)], sc); } };
  if (o.hat !== 'helmet') {
    h.add(new SphereGeometry(.163, 24, 14, 0, PI * 2, 0, PI * .53), HC, [0, .13, -.014], [-.36, 0, 0], [.98, 1.1, 1.0]);
    if (o.cut === 'fringe' && !o.headband) { clump(9, .24, .047, .212, .132, .55, [.8, 1.15, .5]); clump(7, .3, .05, .262, .1, .2, [1, .8, .9]); }
    if (o.headband) clump(8, .3, .05, .268, .1, .1, [1, .85, 1]);
    if (o.cut === 'short') { clump(9, .2, .032, .262, .108, -.5, [1, 1.3, .8]); clump(8, .22, .034, .284, .066, -.4, [1.1, .9, 1.2]); }
  }
  if (o.headband) h.add(rod(.157, .153, .062, 26), o.headband, [0, .196, -.004], [-.14, 0, 0], [.985, 1, 1.03]).add(rod(.1575, .1575, .012, 26), '#f7eee6', [0, .196, -.004], [-.14, 0, 0], [.985, 1, 1.03]).add(box(.045, .24, .015), o.headband, [-.09, .08, -.145], [.2, 0, .2]).add(box(.045, .2, .015), o.headband, [-.05, .09, -.15], [.25, 0, -.05]);
  if (o.shades) { for (const s of [-1, 1]) h.add(box(.09, .045, .02), '#101114', [s * .052, .262, .118], [-.75, s * .15, 0]); h.add(box(.03, .012, .02), '#101114', [0, .268, .12], [-.75, 0, 0]); }
  if (o.sunglasses) { for (const s of [-1, 1]) h.add(box(.105, .058, .02), '#0c0c0f', [s * .06, .132, .14], [0, s * .22, 0]).add(box(.012, .012, .13), '#0c0c0f', [s * .138, .145, .07], [0, s * -.05, 0]); h.add(box(.03, .014, .02), '#0c0c0f', [0, .145, .15]); }
  if (o.hat === 'helmet') { const hp = [0, .118, -.012], hr = [-.2, 0, 0], hs = [1, 1.08, 1.05]; h.add(new SphereGeometry(.198, 30, 20, 0, PI * 2, 0, PI * .5), '#1c5fae', hp, hr, hs).add(new SphereGeometry(.201, 30, 6, 0, PI * 2, PI * .27, PI * .1), '#f4f7fb', hp, hr, hs).add(new SphereGeometry(.197, 30, 8, PI * .77, PI * 1.46, PI * .5, PI * .17), '#1c5fae', hp, hr, hs).add(ring(.196, .01, PI * 2, 34), '#5a3d2a', [0, .118, -.012], [PI / 2 - .2, 0, 0], [1, 1.05, 1]); for (const s of [-1, 1]) h.add(rod(.008, .008, .12, 6), '#1b1b1d', [s * .1, .01, .05], [.2, 0, s * .6]); }
  h.add(new TorusGeometry(.036, .0068, 6, 14, PI * .76), '#6b2f26', [0, .072, .138], [.22, 0, PI * 1.12]);
  head.add(h.mesh());
  const face = new Group(); head.add(face); P.eyes = [];
  if (!o.sunglasses) for (const s of [-1, 1]) { const e = new Bag().add(ball(.0225, 14), '#17110e', [0, 0, 0], [0, 0, 0], [.82, 1.15, .5]).add(ball(.007, 8), '#ffffff', [.006, .01, .0095]).mesh(PAINT, false, false); e.position.set(s * .055, .128, .1365); face.add(e); P.eyes.push(e); const b = new Bag().add(pill(.0065, .038), o.brow || HC, [0, 0, 0], [0, s * .35, PI / 2 - s * .1]).mesh(PAINT, false, false); b.position.set(s * .057, .172, .139); face.add(b); }
  // arms and legs
  for (const [n, s] of [['l', 1], ['r', -1]]) {
    const sh = new Group(), el = new Group(), w = o.wide || 1; sh.position.set(s * .176 * w, .385, 0); chest.add(sh); el.position.y = -.27; sh.add(el);
    const u = new Bag().add(ball(.066, 14), o.shirt || S, [0, .0, 0], [0, 0, 0], [1, 1.08, 1]).add(pill(.05, .19), S, [0, -.13, 0], [0, 0, 0], [1, 1, 1.05]); if (o.shirt) u.add(rod(.066, .073, o.suit || o.long ? .27 : .15, 14), o.shirt, [0, o.suit || o.long ? -.13 : -.075, 0]); if (o.cuff) u.add(rod(.0745, .0745, .02, 14), o.cuff, [0, -.145, 0]); if (o.armband) u.add(rod(.0555, .0555, .035, 14), o.armband, [0, -.15, 0]); sh.add(u.mesh());
    const f = new Bag().add(pill(.041, .19), S, [0, -.115, 0]); if (o.suit || o.long) f.add(rod(.055, .05, .21, 14), o.shirt, [0, -.1, 0]);
    if (o.gloves) f.add(ball(.078, 14), o.gloves, [0, -.268, .006], [0, 0, 0], [1, 1.1, .95]).add(rod(.05, .048, .07, 12), o.gloves, [0, -.2, 0]); else f.add(ball(.056, 14), S, [0, -.262, .004], [0, 0, 0], [.78, 1.12, .95]).add(ball(.021, 8), S, [s * -.024, -.248, .046], [0, 0, 0], [1, 1.5, 1]);
    el.add(f.mesh()); P['s' + n] = sh; P['e' + n] = el;
    const th = new Group(), kn = new Group(); th.position.set(s * .082 * w, -.05, 0); hips.add(th); kn.position.y = -TH; th.add(kn);
    const t = new Bag(); if (!o.legs) t.add(pill(.07, TH - .06), S, [0, -TH / 2, 0]); if (o.legs) t.add(rod(.082, .066, TH, 12), o.legs, [0, -TH / 2, 0]); else if (o.shorts) t.add(rod(.086, .1, TH * (o.cut2 || .72), 14), o.shorts, [0, -TH * (o.cut2 || .72) / 2, 0]); th.add(t.mesh());
    const k = new Bag().add(ball(o.legs ? .068 : .056, 12), o.legs || S, [0, 0, 0]); if (!o.legs) k.add(pill(.05, SH - .08), S, [0, -SH / 2, 0]); else k.add(pill(.04, .1), S, [0, -SH + .06, 0]); if (o.legs) k.add(rod(.066, .055, SH - .05, 12), o.legs, [0, -SH / 2 + .02, 0]);
    k.add(pill(.05, .11), o.shoes || S, [0, -SH + .012, .05], [PI / 2, 0, 0], [1, 1, .85]); kn.add(k.mesh()); P['l' + n] = th; P['k' + n] = kn;
  }
  P.pose = (p, k) => { P.want = { ...REST, ...(typeof p === 'string' ? POSES[p] : p) }; if (k) P.k = k; return P; };
  P.snap = p => { P.pose(p); const w = P.want; for (const n in REST) P.now[n] = Array.isArray(w[n]) ? w[n].slice() : w[n]; apply(); return P; };
  P.at = (x, y, z, turn) => { root.position.set(x, y, z); if (turn !== undefined) root.rotation.y = turn; return P; };
  let blink = 2; P.life = Math.random() * 9;
  function apply() {
    const n = P.now; hips.position.set(n.x, HIP + n.y, n.z); hips.rotation.set(...n.body); chest.rotation.set(...n.chest); head.rotation.set(...n.head);
    P.sl.rotation.set(n.sl[0], n.sl[1], n.sl[2]); P.sr.rotation.set(n.sr[0], n.sr[1], -n.sr[2]); P.ll.rotation.set(n.ll[0], n.ll[1], n.ll[2]); P.lr.rotation.set(n.lr[0], n.lr[1], -n.lr[2]);
    const up = P.want.up ? 1 : 0; P.el.rotation.set(up ? 0 : n.el, 0, up ? -n.el : 0); P.er.rotation.set(up ? 0 : n.er, 0, up ? n.er : 0); P.kl.rotation.x = n.kl; P.kr.rotation.x = n.kr;
  }
  P.tick = dt => {
    const k = 1 - Math.exp(-P.k * dt), w = P.want, n = P.now; P.life += dt;
    for (const q in REST) if (Array.isArray(n[q])) for (let i = 0; i < 3; i++) n[q][i] = lerp(n[q][i], w[q][i], k); else n[q] = lerp(n[q], w[q], k);
    apply(); chest.rotation.x += sin(P.life * 2.1) * .014; chest.scale.setScalar(1 + sin(P.life * 2.1) * .006);
    if (P.gait) step(P.gait); blink -= dt; const shut = blink < .12 && LOOK.blink; const no = !LOOK.blink; if (no) blink = 9; if (blink < 0) blink = 2 + Math.random() * 3; P.eyes.forEach(e => { e.scale.y = shut ? .12 : 1; });
  };
  // Walking: a foot that is on the ground moves back exactly as fast as the body moves forward, so it never slides.
  function step(g) {
    const L = g.len || .95, D = .6; hips.position.y = HIP - .055 + .014 * cos(g.d / L * PI * 4);
    for (const [n, off] of [['l', 0], ['r', .5]]) { const u = ((g.d / L + off) % 1 + 1) % 1, on = u < D, s = on ? 0 : (u - D) / (1 - D), z = (on ? D / 2 - u : lerp(-D / 2, D / 2, ease(s))) * L / (o.size || 1), y = -(HIP - .055 - .05) + .028 + (on ? 0 : sin(s * PI) * .11) - (hips.position.y - HIP + .055), d = min(TH + SH - .002, Math.hypot(y, z)), kn = PI - Math.acos(clamp((2 * TH * TH - d * d) / (2 * TH * TH), -1, 1)); P['l' + n].rotation.x = -(Math.atan2(z, -y) + kn / 2); P['k' + n].rotation.x = kn; if (g.hands !== (n === 'l' ? 'r' : 'l') && g.hands !== 'both') P['s' + (n === 'l' ? 'r' : 'l')].rotation.x = -z * 1.35; }
    chest.rotation.y += sin(g.d / L * PI * 2) * .07;
  }
  P.swim = (ph, amp = .22) => { P.want = { ...REST, ...POSES.prone, sl: [ph, 0, .12], sr: [ph + PI, 0, .12], el: -.25, er: -.25, chest: [-.08, sin(ph) * .3, 0], ll: [sin(P.life * 9) * amp, 0, .05], lr: [-sin(P.life * 9) * amp, 0, .05], kl: .2, kr: .2 }; P.k = 14; };
  P.unwind = () => { for (const q of ['sl', 'sr']) P.now[q][0] = Math.atan2(sin(P.now[q][0]), cos(P.now[q][0])); };
  P.snap('rest'); return P;
}
// Over the right shoulder, the way he carried it at the weigh-in.
export function dress(P) { const x = crossbow(), b = basket(); x.position.set(-.215, .5, -.12); x.rotation.set(.75, PI, 0); b.position.set(.05, .24, -.24); P.chest.add(x, b); P.bow = x; return P; }
export function crossbow() { const b = new Bag().add(box(.045, .045, .75), '#5b3c22', [0, 0, 0]).add(rod(.012, .012, .5, 6), '#c9b187', [0, .02, .3], [0, 0, PI / 2]); for (const s of [-1, 1]) b.add(rod(.017, .009, .42, 6), '#7a5531', [s * .2, 0, .27], [0, s * -.45, PI / 2]); return b.mesh(); }
export function basket() { return new Bag().add(rod(.13, .1, .34, 10), '#c9a24a', [0, 0, 0], [0, 0, 0], [1, 1, .75], '#8a6a2c').add(ring(.13, .012), '#8a6a2c', [0, .17, 0], [PI / 2, 0, 0], [1, .75, 1]).mesh(); }
export function mic() { return new Bag().add(rod(.014, .011, .15, 8), '#15171c', [0, -.06, 0]).add(ball(.03, 12), '#9aa3ad', [0, .035, 0]).add(ring(.022, .006), '#d2142c', [0, .008, 0], [PI / 2, 0, 0]).mesh(); }
export function crowdGeo(colours = ['#3b465c', '#5a3a42', '#2f4f68', '#6a6256']) {      // three plain people: the crowd is made of copies of them
  const b = new Bag(), R = dice(4), skin = ['#8a5a3c', '#a87350', '#c08a63']; for (let i = 0; i < 3; i++) { const x = (i - 1) * .62 + (R() - .5) * .12; b.add(lathe([[.001, -.1], [.17, -.08], [.2, .28], [.16, .42], [.001, .46]], 8), colours[i % colours.length], [x, .55, 0], [0, 0, 0], [1, 1.1, .7]).add(ball(.125, 9), skin[i], [x, 1.17, 0], [0, 0, 0], [.95, 1.1, 1]).add(new SphereGeometry(.135, 9, 6, 0, 6.3, 0, 1.6), '#15120f', [x, 1.19, -.012], [-.3, 0, 0], [.95, 1.1, 1]).add(rod(.12, .13, .5, 7), '#242934', [x, .25, 0]); } return b.geo();
}
export function bike() {
  const g = new Group(), b = new Bag(), red = '#b3202c', dk = '#1b1d22', st = '#aab1b9';
  b.add(box(.2, .2, .62), red, [0, .72, -.02], [.05, 0, 0]).add(box(.24, .1, .78), dk, [0, .86, -.42], [-.04, 0, 0]).add(ball(.17, 14), red, [0, .84, .2], [.3, 0, 0], [.8, .75, 1.3]).add(box(.26, .28, .34), st, [0, .47, .02]).add(rod(.03, .03, .72, 8), st, [.13, .3, -.42], [PI / 2, 0, 0])
    .add(rod(.022, .022, .66, 8), dk, [0, 1.12, .42], [0, 0, PI / 2]).add(ball(.09, 12), '#fdf6dc', [0, .98, .62], [0, 0, 0], [1, 1, .6]).add(box(.18, .03, .42), red, [0, .68, .74], [-.1, 0, 0]).add(box(.18, .03, .4), red, [0, .72, -.82], [.2, 0, 0]).add(box(.14, .07, .04), '#e02534', [0, .8, -.86]);
  for (const s of [-1, 1]) b.add(rod(.024, .024, .74, 8), st, [s * .075, .7, .62], [-.4, 0, 0]).add(rod(.02, .02, .55, 8), dk, [s * .075, .42, -.52], [1.25, 0, 0]).add(rod(.004, .004, .2, 5), st, [s * .2, 1.24, .42], [0, 0, s * -.4]).add(ball(.05, 8), dk, [s * .25, 1.34, .42], [0, 0, 0], [1.2, .8, .3]);
  for (const s of [-1, 1]) b.add(box(.12, .34, .42), '#39513c', [s * .24, .68, -.68], [0, 0, 0], [1, 1, 1], '#24362a');
  g.add(b.mesh()); g.wheels = [];
  for (const z of [.75, -.62]) { const w = new Bag().add(ring(.29, .055, PI * 2, 22), '#141519', [0, 0, 0], [0, PI / 2, 0]).add(rod(.06, .06, .1, 10), st, [0, 0, 0], [0, 0, PI / 2]); for (let i = 0; i < 5; i++) w.add(box(.012, .5, .03), st, [0, 0, 0], [i * PI / 5, 0, 0]); const m = w.mesh(); m.position.set(0, .345, z); g.add(m); g.wheels.push(m); }
  return g;
}
export function buffaloGeo() {
  const b = new Bag(), c = '#3c3a40'; b.add(pill(.42, 1.1, 14), c, [0, 1.0, 0], [PI / 2, 0, 0], [1, 1, 1.05], '#232226').add(ball(.26, 12), c, [0, 1.12, 1.12], [.5, 0, 0], [.85, .85, 1.35]).add(ball(.13, 10), '#6b6468', [0, .93, 1.44]).add(ball(.03, 6), '#0a0a0a', [.18, 1.22, 1.25]).add(ball(.03, 6), '#0a0a0a', [-.18, 1.22, 1.25]);
  for (const s of [-1, 1]) { b.add(ring(.34, .05, PI * .62, 14), '#cfc6b4', [s * .2, 1.42, .98], [-.9, s > 0 ? 0 : PI, .1], [1, 1, 1]).add(ball(.1, 8), c, [s * .33, 1.22, 1.0], [0, 0, s * .4], [1.5, .5, .6]); for (const z of [.55, -.55]) b.add(rod(.12, .09, .72, 8), c, [s * .24, .36, z]); }
  b.add(rod(.02, .03, .7, 5), c, [0, .85, -.98], [.25, 0, 0]); return b.geo();
}
export function medalGeo() { return new Bag().add(rod(.3, .3, .055, 26), '#f0b429', [0, 0, 0], [PI / 2, 0, 0]).add(ring(.28, .03, PI * 2, 26), '#ffd86b', [0, 0, 0]).add(ball(.13, 5), '#ffe08a', [0, 0, .02], [0, 0, 0], [1, 1, .3]).add(box(.1, .34, .02), '#d2142c', [-.09, .42, 0], [0, 0, .3]).add(box(.1, .34, .02), '#1249c6', [.09, .42, 0], [0, 0, -.3]).geo(); }

// ---------------------------------------------------------------- the stage: renderer, light, camera
export function stage(canvas) {
  const R = new WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); R.outputColorSpace = SRGBColorSpace; R.toneMapping = ACESFilmicToneMapping; R.shadowMap.enabled = true; R.shadowMap.type = PCFShadowMap;
  const G = { R, scene: new Scene(), cam: new PerspectiveCamera(42, 1, .1, 400), t: 0, focus: new Vector3(), lift: 0, shake: 0, ratio: min(2, window.devicePixelRatio || 1) };
  G.scene.fog = new Fog('#ffffff', 10, 100); G.sky = makeSky(); G.scene.add(G.sky);
  const sun = new DirectionalLight('#fff', 3), hemi = new HemisphereLight('#fff', '#888', 1); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; const sc = sun.shadow.camera; sc.left = sc.bottom = -11; sc.right = sc.top = 11; sc.near = 1; sc.far = 60;
  G.scene.add(sun, sun.target, hemi); G.sun = sun;
  const read = s => ({ ...s, top: new Color(s.top), low: new Color(s.low), sunC: new Color(s.sunC), hs: new Color(s.hs), hg: new Color(s.hg), sun: new Vector3(...s.sun).normalize() });
  let now = read(SKIES.farm), from = now, to = now, mix = 1;
  G.air = (name, k = 1) => { const n = read(SKIES[name]); if (k >= 1) { now = from = to = n; mix = 1; } else { from = { ...now, top: now.top.clone(), low: now.low.clone(), sunC: now.sunC.clone(), hs: now.hs.clone(), hg: now.hg.clone(), sun: now.sun.clone() }; to = n; mix = 0; } };
  G.airMix = k => { mix = clamp(k); now = { sunI: 0 }; for (const q in to) now[q] = to[q].isColor ? from[q].clone().lerp(to[q], mix) : to[q].isVector3 ? from[q].clone().lerp(to[q], mix).normalize() : lerp(from[q], to[q], mix); };
  // The camera is on a soft spring, so it can change its mind without a jolt.
  const p = new Vector3(0, 2, 6), pv = new Vector3(), l = new Vector3(0, 1, 0), lv = new Vector3(), a = new Vector3(); const o = new Vector3(), ov = new Vector3(), o2 = new Vector3(); let along = null, fresh = false, shot = () => [0, 2, 6, 0, 1, 0], stiff = 2.6, yawOff = 0, yaw = 0, pitch = 0;
  G.shot = (f, k = 2.6, who = null) => { shot = f; stiff = k; if (who !== along) { along = who; const n = who ? who() : [0, 0, 0]; o2.set(n[0], n[1], n[2]); p.add(o).sub(o2); l.add(o).sub(o2); pv.add(ov); lv.add(ov); o.copy(o2); ov.set(0, 0, 0); fresh = true; } }; G.view = { p, l };
  G.cut = keep => { const s = shot(), y0 = yaw; if (along) o.set(...along()); else o.set(0, 0, 0); ov.set(0, 0, 0); fresh = false; p.set(s[0], s[1], s[2]).sub(o); l.set(s[3], s[4], s[5]).sub(o); pv.set(0, 0, 0); lv.set(0, 0, 0); if (keep) { const y1 = Math.atan2(-(l.x - p.x), -(l.z - p.z)); yawOff = Math.atan2(sin(y0 - y1), cos(y0 - y1)); G.yaw0 = yawOff; } };
  const spring = (x, v, w, dt) => { a.copy(w).sub(x).multiplyScalar(stiff * stiff).addScaledVector(v, -2 * stiff); v.addScaledVector(a, dt); x.addScaledVector(v, dt); }, want = new Vector3();
  G.look = dt => {
    const s = shot(); if (along) { o2.set(...along()); if (dt > 0) { ov.copy(o2).sub(o).divideScalar(dt); if (fresh) { pv.sub(ov); lv.sub(ov); fresh = false; } } o.copy(o2); } for (let left = dt; left > 1e-5; left -= 1 / 90) { const h = min(left, 1 / 90); spring(p, pv, want.set(s[0], s[1], s[2]).sub(o), h); spring(l, lv, want.set(s[3], s[4], s[5]).sub(o), h); }
    const L = ease(G.lift); if (G.yaw0) yawOff = G.yaw0 * L; if (!G.lift) G.yaw0 = yawOff = 0;
    const dx = l.x - p.x, dy = l.y - p.y, dz = l.z - p.z; yaw = Math.atan2(-dx, -dz) + yawOff; pitch = lerp(Math.atan2(dy, Math.hypot(dx, dz)), 1.42, L);
    G.cam.position.copy(p).add(o); G.cam.position.y += L * 7; if (G.shake > 0) { G.shake = max(0, G.shake - dt * 1.6); const q = G.shake * G.shake * .12; G.cam.position.x += sin(G.t * 61) * q; G.cam.position.y += sin(G.t * 47) * q; }
    G.cam.rotation.set(pitch, yaw, 0, 'YXZ'); G.yaw = yaw; G.pitch = pitch;
  };
  G.paint = () => {
    const n = now, L = ease(G.lift), u = G.sky.material.uniforms, f = G.scene.fog; u.top.value.copy(n.top); u.low.value.copy(n.low); u.sun.value.copy(n.sun); u.sunC.value.copy(n.sunC); u.cloud.value = n.cloud; u.star.value = n.star; u.t.value = G.t;
    f.color.copy(n.low).lerp(n.top, L * .85); f.near = lerp(n.near, 1, L); f.far = lerp(n.far, 9, L); sun.color.copy(n.sunC); sun.intensity = n.sunI; hemi.color.copy(n.hs); hemi.groundColor.copy(n.hg); hemi.intensity = n.hi; R.toneMappingExposure = n.ex;
    sun.target.position.copy(G.focus); sun.position.copy(G.focus).addScaledVector(n.sun.y < .3 ? want.copy(n.sun).setY(.38).normalize() : n.sun, 28); R.render(G.scene, G.cam);
  };
  G.size = () => { const w = canvas.clientWidth || 1, h = canvas.clientHeight || 1, A = w / h; R.setPixelRatio(G.ratio); R.setSize(w, h, false); G.cam.aspect = A; G.cam.fov = A >= 1.25 ? 40 : clamp(MathUtils.radToDeg(2 * Math.atan(Math.tan(MathUtils.degToRad(A > .8 ? 25 : 17.5)) / A)), 40, 68); G.tall = A < 1; G.cam.updateProjectionMatrix(); };
  G.wipe = o => { G.scene.remove(o); o.traverse(m => { if (m.geometry) m.geometry.dispose(); if (m.material && ![PAINT, FLAT, LEAF, GLOW, GOLD].includes(m.material)) m.material.dispose(); if (m.isInstancedMesh) m.dispose(); }); };
  return G;
}
