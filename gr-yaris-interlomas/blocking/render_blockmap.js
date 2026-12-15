// Block map geométrico del garaje de pits (GR Yaris en Interlomas).
// Se corre en un navegador (consola o javascript_tool del navegador integrado).
// Devuelve { cv: <canvas 2720x1530>, tip: [x,y] de la cola derecha en píxeles, C: cámara }.
// Fondo blanco con grilla gris muy suave; garaje en gris; auto en azul grisáceo (solo contornos).
// Medidas reales del auto: 3,99 x 1,81 x 1,46 m, entre ejes 2,56 m (ejes en l = 0,65 y 3,21), ruedas r = 0,32 m, trocha ±0,765 m.
// Ejes del mundo: x = ancho del garaje, y = fondo (hacia la puerta, y = 11), z = alto.
// Opciones: rx, ry = centro del parachoques trasero; th = giro del auto en grados (0 = recto a la puerta);
//   cx, cy, cz = posición de la cámara; target = {x,y,z} o (tl, ts, tz) en coordenadas del auto; fov = grados horizontales.
window.__render5 = (o) => {
  const W = 2720, H = 1530; const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d'); g.lineCap = 'round'; g.lineJoin = 'round';
  g.fillStyle = '#fff'; g.fillRect(0, 0, W, H); g.strokeStyle = '#eceff2'; g.lineWidth = 1;
  for (let x = 0; x <= W; x += 60) { g.beginPath(); g.moveTo(x + 0.5, 0); g.lineTo(x + 0.5, H); g.stroke(); }
  for (let y = 0; y <= H; y += 60) { g.beginPath(); g.moveTo(0, y + 0.5); g.lineTo(W, y + 0.5); g.stroke(); }
  const V = (x, y, z) => ({ x, y, z }); const add = (a, b) => V(a.x + b.x, a.y + b.y, a.z + b.z); const sub = (a, b) => V(a.x - b.x, a.y - b.y, a.z - b.z); const mul = (a, s) => V(a.x * s, a.y * s, a.z * s);
  const dot = (a, b) => a.x * b.x + a.y * b.y + a.z * b.z; const cross = (a, b) => V(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x); const nrm = a => mul(a, 1 / Math.hypot(a.x, a.y, a.z));
  const th = (o.th || 0) * Math.PI / 180; const f = V(Math.sin(th), Math.cos(th), 0), r = V(Math.cos(th), -Math.sin(th), 0), up = V(0, 0, 1);
  const rear = V(o.rx, o.ry, 0); const CP = (l, s, z) => add(add(add(rear, mul(f, l)), mul(r, s)), V(0, 0, z));
  const C = V(o.cx, o.cy, o.cz); const T = o.target || CP(o.tl, o.ts, o.tz); const cd = nrm(sub(T, C)); const R = nrm(cross(cd, up)), U = cross(R, cd);
  const fov = o.fov * Math.PI / 180; const F = (W / 2) / Math.tan(fov / 2);
  const toCam = P => { const v = sub(P, C); return V(dot(v, R), dot(v, U), dot(v, cd)); }; const proj = q => [W / 2 + q.x / q.z * F, H / 2 - q.y / q.z * F];
  const line = (A, B) => { let a = toCam(A), b = toCam(B); const n = 0.05; if (a.z < n && b.z < n) return; if (a.z < n) { const t = (n - a.z) / (b.z - a.z); a = add(a, mul(sub(b, a), t)); } if (b.z < n) { const t = (n - b.z) / (a.z - b.z); b = add(b, mul(sub(a, b), t)); } const p = proj(a), q = proj(b); g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); };
  const poly = (pts, close) => { for (let i = 0; i < pts.length - 1; i++) line(pts[i], pts[i + 1]); if (close) line(pts[pts.length - 1], pts[0]); };
  const GW = 7, GD = 11, GH = 4.2, DX0 = 2.6, DX1 = 6.4, DH = 3.3;
  // garaje
  g.strokeStyle = '#8f989f'; g.lineWidth = 4;
  line(V(0, 0, 0), V(0, GD, 0)); line(V(GW, 0, 0), V(GW, GD, 0)); line(V(0, GD, 0), V(DX0, GD, 0)); line(V(DX1, GD, 0), V(GW, GD, 0)); line(V(0, 0, 0), V(GW, 0, 0));
  line(V(0, GD, 0), V(0, GD, GH)); line(V(GW, GD, 0), V(GW, GD, GH)); line(V(0, GD, GH), V(GW, GD, GH)); line(V(0, 0, GH), V(0, GD, GH)); line(V(GW, 0, GH), V(GW, GD, GH));
  poly([V(DX0, GD, 0), V(DX0, GD, DH), V(DX1, GD, DH), V(DX1, GD, 0)], false);
  for (let y = 1; y < GD; y += 2) { line(V(0, y, GH), V(GW, y, GH)); }
  g.strokeStyle = '#d5dade'; g.lineWidth = 2; for (let y = 1; y < GD; y += 1) { line(V(0, y, 0), V(GW, y, 0)); } for (let x = 1; x < GW; x += 1) { line(V(x, 0, 0), V(x, GD, 0)); }
  // costado derecho del auto
  g.strokeStyle = '#4f6d8a'; g.lineWidth = 5; const s = 0.905;
  const fa = [], ra = []; for (let a = 0; a <= 180; a += 10) { const t = a * Math.PI / 180; fa.push(CP(3.21 + 0.39 * Math.cos(t), s, 0.32 + 0.39 * Math.sin(t))); ra.push(CP(0.65 + 0.39 * Math.cos(t), s, 0.32 + 0.39 * Math.sin(t))); }
  poly([CP(3.6, s, 0.18), CP(3.96, s, 0.18), CP(3.99, s, 0.5), CP(3.82, s, 0.74), CP(3.0, s, 0.92), CP(1.0, s, 0.95), CP(0.05, s, 0.85), CP(0, s, 0.45), CP(0.05, s, 0.18), CP(0.26, s, 0.18)], false);
  poly(fa, false); poly(ra, false); line(fa[0], CP(3.6, s, 0.18)); line(fa[fa.length - 1], ra[0]); line(ra[ra.length - 1], CP(0.26, s, 0.18));
  line(CP(1.75, s, 0.26), CP(1.75, s, 0.93)); line(CP(3.0, s, 0.36), CP(3.0, s, 0.92));
  poly([CP(0.25, s * 0.83, 0.95), CP(0.45, s * 0.73, 1.42), CP(2.15, s * 0.73, 1.455), CP(3.0, s * 0.82, 0.93)], false);
  line(CP(0.45, s * 0.73, 1.42), CP(0.45, -s * 0.73, 1.42));
  // aletas del parachoques delantero (SOLO delante de la rueda delantera)
  for (const z of [0.30, 0.40, 0.50]) { line(CP(3.66, s, z), CP(3.86, s, z + 0.03)); }
  // cara trasera
  const rf = (l, z, w) => line(CP(l, w, z), CP(l, -w, z));
  poly([CP(0.05, -s, 0.18), CP(0, -s, 0.45), CP(0.05, -s, 0.85), CP(0.25, -s * 0.83, 0.95), CP(0.45, -s * 0.73, 1.42)], false);
  rf(0.05, 0.18, 0.80); rf(0.02, 0.30, 0.84); rf(0.0, 0.47, 0.90); rf(0.05, 0.80, 0.88); rf(0.06, 0.90, 0.86); rf(0.25, 0.97, 0.75);
  poly([CP(0.02, 0.26, 0.56), CP(0.02, 0.26, 0.70), CP(0.02, -0.26, 0.70), CP(0.02, -0.26, 0.56)], true); // placa GR
  // colas de escape (Ø 11 cm, a 27 cm del suelo, ±62 cm del centro)
  for (const sx of [0.62, -0.62]) {
    const c0 = [], c1 = []; for (let a = 0; a <= 360; a += 12) { const t = a * Math.PI / 180; c0.push(CP(-0.04, sx + 0.055 * Math.cos(t), 0.27 + 0.055 * Math.sin(t))); c1.push(CP(0.06, sx + 0.055 * Math.cos(t), 0.27 + 0.055 * Math.sin(t))); }
    g.lineWidth = 6; poly(c0, false); g.lineWidth = 3; poly(c1, false);
    for (const a of [0, 90, 180, 270]) { const t = a * Math.PI / 180; line(CP(-0.04, sx + 0.055 * Math.cos(t), 0.27 + 0.055 * Math.sin(t)), CP(0.06, sx + 0.055 * Math.cos(t), 0.27 + 0.055 * Math.sin(t))); }
    g.lineWidth = 5;
  }
  // ruedas derechas (10 rayos)
  const wheel = (l) => { const so = 0.765 + 0.11; const rim = [], tyre = []; for (let a = 0; a <= 360; a += 8) { const t = a * Math.PI / 180; tyre.push(CP(l + 0.32 * Math.cos(t), so, 0.32 + 0.32 * Math.sin(t))); rim.push(CP(l + 0.235 * Math.cos(t), so, 0.32 + 0.235 * Math.sin(t))); } poly(tyre, false); poly(rim, false); for (let k = 0; k < 10; k++) { const t = (k * 36 + 18) * Math.PI / 180; line(CP(l + 0.045 * Math.cos(t), so, 0.32 + 0.045 * Math.sin(t)), CP(l + 0.225 * Math.cos(t), so, 0.32 + 0.225 * Math.sin(t))); } };
  wheel(3.21); wheel(0.65);
  const tip = proj(toCam(CP(-0.04, 0.62, 0.27))); return { cv, tip, C };
};

// ===== Cámaras aprobadas =====
// Toma 2 escape (aprobada por Gabo, media 1a6b3141): 0,9 m de la cola derecha, 45° atrás-afuera, 40 cm de alto, fov 60.
window.camEscape90 = (() => {
  const rx = 3.2, ry = 6.9; const tip = { x: rx + 0.62, y: ry - 0.04 }; const a = Math.PI / 4, d = 0.9;
  const cx = tip.x + d * Math.sin(a), cy = tip.y - d * Math.cos(a), cz = 0.40; const ang = 118 * Math.PI / 180;
  return { rx, ry, th: 0, cx, cy, cz, target: { x: cx + Math.cos(ang), y: cy + Math.sin(ang), z: 0.27 }, fov: 60 };
})();
// Vista amplia desde atrás-derecha (contexto): cámara 1,9 m fuera del costado, 3,2 m detrás, 1,2 m de alto.
window.camEscapeAncho = { rx: 3.2, ry: 6.9, th: 0, cx: 3.2 + 0.905 + 1.9, cy: 6.9 - 3.2, cz: 1.2, tl: 0.25, ts: 0.70, tz: 0.30, fov: 60 };
// Toma 1B (aprobada, media 63aeebd8) se hizo con otro render (render4) con cámara sin inclinación vertical:
// 0,9 m de la rueda delantera derecha (CP(3.21, 0.765, 0.32)), 45° atrás-afuera, h = 0,38 m, yaw 17°, fov 80°, horizonte a 0,47·H.
// Uso: const r = __render5(camEscape90); document.body.appendChild(r.cv);
