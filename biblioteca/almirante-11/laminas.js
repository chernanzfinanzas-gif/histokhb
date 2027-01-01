(() => {
  // _b/base.js
  var H = 1080;
  var cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  var lerp = (a, b, k) => a + (b - a) * k;
  var ss = (a, b, x) => {
    x = cl((x - a) / (b - a));
    return x * x * (3 - 2 * x);
  };
  var hash = (n) => {
    let x = Math.sin(n * 127.1 + 311.7) * 43758.5453;
    return x - Math.floor(x);
  };
  var HT = [[500, [38, 18, 16]], [700, [96, 18, 8]], [900, [176, 38, 10]], [1100, [232, 84, 18]], [1350, [255, 150, 44]], [1700, [255, 214, 138]], [2e3, [255, 240, 214]]];
  function heat(c, a = 1) {
    let i = 0;
    if (c <= 500) return `rgba(38,18,16,${a})`;
    while (i < HT.length - 2 && c > HT[i + 1][0]) i++;
    const k = cl((c - HT[i][0]) / (HT[i + 1][0] - HT[i][0])), q = HT[i][1].map((v, j) => Math.round(lerp(v, HT[i + 1][1][j], k)));
    return `rgba(${q},${a})`;
  }
  function text(g2, s, x, y, size, o = {}) {
    if (globalThis.MUDO) return;
    g2.save();
    g2.globalAlpha = o.a ?? 1;
    g2.font = `${o.w || 700} ${size}px ${o.f || "Shoulders"}`;
    g2.textAlign = o.al || "left";
    g2.textBaseline = "alphabetic";
    g2.fillStyle = o.c || "#f3efe6";
    if (o.ls) g2.letterSpacing = o.ls + "px";
    if (!o.ns) {
      g2.shadowColor = "rgba(0,0,0,.65)";
      g2.shadowBlur = size * 0.35;
    }
    s.split("\n").forEach((l, i) => g2.fillText(l, x, y + i * size * 1.08));
    g2.restore();
  }

  // _b/flow.js
  var cx = -0.115;
  var cy = 0.3;
  var Rr = Math.hypot(1 - cx, cy);
  var al = 0.1;
  var Ga = 4 * Math.PI * Rr * Math.sin(al + Math.asin(cy / Rr));
  var J = (x, y) => {
    const d = x * x + y * y;
    return [x + x / d, y - y / d];
  };
  var perfil = (k = 1, n = 220) => {
    const p = [];
    for (let i = 0; i < n; i++) {
      const a = -Math.asin(cy / Rr) + i / n * 2 * Math.PI;
      p.push(J(cx + Rr * k * Math.cos(a), cy + Rr * k * Math.sin(a)));
    }
    return p;
  };
  function vel(x, y) {
    const X = x - cx, Y = y - cy, d = X * X + Y * Y, c = Math.cos(al), s = Math.sin(al), R2 = Rr * Rr;
    const zr = (X * X - Y * Y) / (d * d), zi = -2 * X * Y / (d * d);
    let u = c - R2 * (c * zr - s * zi), v = -s - R2 * (c * zi + s * zr);
    u += Ga / (2 * Math.PI) * Y / d;
    v += Ga / (2 * Math.PI) * X / d;
    const q = x * x - y * y, r = 2 * x * y, m = q * q + r * r, Dr = 1 - q / m, Di = r / m, D = Math.max(Dr * Dr + Di * Di, 0.02);
    return [u / D, -v / D];
  }
  var lineas = [];
  for (let k = 0; k < 54; k++) {
    let x = -5.2, y = -3.4 + k * 0.135, p = [], t = 0;
    for (let i = 0; i < 2600 && x < 5.4; i++) {
      const dt = 6e-3;
      let [a, b] = vel(x, y), [c, d] = vel(x + a * dt / 2, y + b * dt / 2);
      const sp = Math.hypot(c, d), l = Math.min(1, 0.05 / (sp * dt + 1e-6));
      x += c * dt * l;
      y += d * dt * l;
      t += dt * l;
      const X = x - cx, Y = y - cy, m = Math.hypot(X, Y);
      if (m < Rr * 1.004) {
        x = cx + X / m * Rr * 1.004;
        y = cy + Y / m * Rr * 1.004;
      }
      if (i % 4 == 0) {
        const q = J(x, y);
        p.push([q[0], q[1], t]);
      }
    }
    lineas.push(p);
  }
  var at = (p, t) => {
    let a = 0, b = p.length - 1;
    if (t >= p[b][2]) return null;
    while (b - a > 1) {
      const m = a + b >> 1;
      p[m][2] <= t ? a = m : b = m;
    }
    return a;
  };
  var M = (S, ox, oy, rot) => {
    const c = Math.cos(rot), s = Math.sin(rot);
    return (q) => [ox + S * (q[0] * c - q[1] * s), oy - S * (q[0] * s + q[1] * c)];
  };
  var path = (g2, pts, m) => {
    g2.beginPath();
    pts.forEach((q, i) => {
      const [a, b] = m(q);
      i ? g2.lineTo(a, b) : g2.moveTo(a, b);
    });
    g2.closePath();
  };
  var PERF = perfil(1);
  var canal = (a, b, f) => {
    const up = [], lo = [], xs = PERF.map((p) => p[0]), n = PERF.length;
    const Y = (x, top) => {
      let best = null;
      for (let i = 0; i < n; i++) {
        const p = PERF[i], q = PERF[(i + 1) % n];
        if ((p[0] - x) * (q[0] - x) <= 0 && p[0] !== q[0]) {
          const y = lerp(p[1], q[1], (x - p[0]) / (q[0] - p[0]));
          if (best === null || (top ? y > best : y < best)) best = y;
        }
      }
      return best;
    };
    for (let i = 0; i <= 48; i++) {
      const x = lerp(a, b, i / 48), u = Y(x, 1), l = Y(x, 0), c = (u + l) / 2, h = (u - l) / 2, r = Math.pow(Math.sin(Math.PI * i / 48), 0.42);
      up.push([x, c + h * f * r]);
      lo.push([x, c - h * f * r]);
    }
    return up.concat(lo.reverse());
  };
  var CAN = [canal(-1.93, -1.42, 0.6), canal(-1.28, -0.62, 0.64), canal(-0.48, 0.22, 0.62), canal(0.36, 1, 0.55)];
  var N = PERF.length;
  var HOLES = [0.36, 0.43, 0.5, 0.545, 0.6, 0.68, 0.8, 0.2, 0.28].map((k) => Math.floor(k * N));
  function perfilEscena(g2, o) {
    const m = M(o.S, o.x, o.y, o.rot || 0), u = o.S;
    g2.save();
    g2.globalCompositeOperation = "lighter";
    g2.lineCap = "round";
    lineas.forEach((p, k) => {
      const T = p[p.length - 1][2];
      for (let j = 0; j < 14; j++) {
        const h = hash(k * 17 + j), tt = (o.t * 1.15 + h * T + j * T / 14) % T, i = at(p, tt);
        if (i === null || i < 6) continue;
        const n = Math.min(i, 10 + Math.floor(10 * h));
        g2.beginPath();
        for (let q = i - n; q <= i; q++) {
          const [a, b] = m(p[q]);
          q == i - n ? g2.moveTo(a, b) : g2.lineTo(a, b);
        }
        const x = p[i][0];
        g2.strokeStyle = heat(1750 - ss(-1, 4, x) * 420, (0.16 + 0.5 * h) * o.gas);
        g2.lineWidth = u * (8e-3 + 0.014 * h);
        g2.stroke();
      }
    });
    g2.restore();
    if (o.film > 0) {
      g2.save();
      g2.globalCompositeOperation = "lighter";
      g2.lineCap = "round";
      for (const [side, dir] of [[0, 1], [1, -1]]) HOLES.forEach((h0, hi) => {
        const lead = Math.floor(0.5 * N);
        const s = h0 < lead ? -1 : 1;
        if (s > 0 != dir > 0) return;
        for (let j = 0; j < 16; j++) {
          const ph = (o.t * 0.5 + hash(hi * 31 + j)) % 1, L = Math.floor(N * 0.26 * ph), i = h0 + s * L;
          if (i < 2 || i > N - 3) continue;
          const off = 0.028 + 0.05 * Math.sqrt(ph) * (0.5 + hash(j * 7 + hi));
          const pt = (q, f) => {
            const a = PERF[(q - 1 + N) % N], b = PERF[(q + 1) % N];
            let nx = b[1] - a[1], ny = -(b[0] - a[0]), l = Math.hypot(nx, ny);
            return m([PERF[q][0] + nx / l * f, PERF[q][1] + ny / l * f]);
          };
          g2.beginPath();
          for (let q = 0; q <= 7; q++) {
            const id = cl(i - s * q, 1, N - 2), r = pt(id, off * (1 - q * 0.03));
            q ? g2.lineTo(...r) : g2.moveTo(...r);
          }
          g2.strokeStyle = `rgba(70,170,255,${0.55 * o.film * (1 - ph)})`;
          g2.lineWidth = u * 0.022;
          g2.stroke();
        }
      });
      g2.restore();
    }
    if (o.cer > 0) {
      g2.save();
      path(g2, PERF, m);
      g2.lineJoin = "round";
      g2.lineWidth = u * 0.075 * o.cer;
      g2.strokeStyle = "#efe6d2";
      g2.globalAlpha = o.cer;
      g2.stroke();
      g2.restore();
    }
    const [ax, ay] = m([-2, 0]), [bx, by] = m([2, 0]);
    path(g2, PERF, m);
    let gr = g2.createLinearGradient(ax, ay, bx, by);
    const mix = (c) => c;
    const hot = ss(850, 1350, o.metal);
    g2.fillStyle = "#565d66";
    g2.fill();
    gr.addColorStop(0, heat(o.metal + 130, 0.25 + 0.75 * hot));
    gr.addColorStop(0.45, heat(o.metal, 0.2 + 0.75 * hot));
    gr.addColorStop(1, heat(o.metal + 70, 0.25 + 0.7 * hot));
    g2.fillStyle = gr;
    g2.fill();
    g2.save();
    g2.clip();
    g2.lineWidth = u * 0.05;
    g2.strokeStyle = "rgba(255,255,255,.14)";
    g2.stroke();
    g2.restore();
    CAN.forEach((c, i) => {
      path(g2, c, m);
      g2.fillStyle = "#0b0f14";
      g2.fill();
      if (o.aire > 0) {
        g2.save();
        path(g2, c, m);
        g2.clip();
        const xs = c.map((p) => p[0]), x0 = Math.min(...xs), x1 = Math.max(...xs), ys = c.map((p) => p[1]), y0 = Math.min(...ys), y1 = Math.max(...ys);
        g2.fillStyle = `rgba(24,104,176,${0.75 * o.aire})`;
        g2.fillRect(0, 0, 9999, 9999);
        for (let j = 0; j < 26; j++) {
          const h = hash(i * 50 + j), v = ((o.t * (0.7 + 0.5 * h) * (i % 2 ? 1 : -1) + h * 9) % 1 + 1) % 1, [px, py] = m([lerp(x0, x1, hash(j * 3 + i)), lerp(y0, y1, v)]);
          g2.fillStyle = `rgba(150,215,255,${o.aire * (0.3 + 0.6 * h) * Math.sin(Math.PI * v)})`;
          g2.beginPath();
          g2.arc(px, py, u * (0.012 + 0.02 * h), 0, 7);
          g2.fill();
        }
        g2.restore();
      }
    });
    if (o.aire > 0) HOLES.forEach((i) => {
      const p = PERF[i], q = m([p[0] * 0.985 + -0, p[1] * 0.985 + 4e-3]);
      g2.beginPath();
      g2.arc(q[0], q[1], u * 0.018, 0, 7);
      g2.fillStyle = `rgba(150,215,255,${o.aire * Math.max(o.film, 0.4)})`;
      g2.fill();
    });
  }

  // _b/film.js
  var g;
  var foto;
  var sil;
  var bg;
  var mk = (w, h) => {
    const c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    return [c, c.getContext("2d")];
  };
  var FW = 984;
  var FH = 1730;
  var [tmp, tg] = mk(FW, FH);
  function alabe(x, y, h, o = {}) {
    const w = h * FW / FH;
    tg.globalCompositeOperation = "copy";
    tg.filter = `brightness(${o.luz ?? 1}) contrast(1.08)`;
    tg.drawImage(foto, 0, 0);
    tg.filter = "none";
    if (o.sweep != null) {
      tg.globalCompositeOperation = "source-atop";
      const s = o.sweep, q = tg.createLinearGradient(FW * (s - 0.55), 0, FW * (s + 0.55), FH * 0.22);
      q.addColorStop(0, "rgba(0,0,0,.94)");
      q.addColorStop(0.42, "rgba(0,0,0,0)");
      q.addColorStop(0.58, "rgba(0,0,0,0)");
      q.addColorStop(1, "rgba(0,0,0,.94)");
      tg.fillStyle = q;
      tg.fillRect(0, 0, FW, FH);
    }
    if (o.heat > 0) {
      tg.globalCompositeOperation = "source-atop";
      const q = tg.createLinearGradient(0, 0, 0, FH * 0.66);
      q.addColorStop(0, heat(1250, 0.85 * o.heat));
      q.addColorStop(0.6, heat(1050, 0.72 * o.heat));
      q.addColorStop(1, heat(700, 0));
      tg.fillStyle = q;
      tg.fillRect(0, 0, FW, FH);
      tg.globalCompositeOperation = "overlay";
      tg.globalAlpha = 0.8 * o.heat;
      tg.drawImage(foto, 0, 0);
      tg.globalAlpha = 1;
      tg.globalCompositeOperation = "destination-in";
      tg.drawImage(foto, 0, 0);
    }
    g.save();
    g.translate(x, y);
    if (o.rot) g.rotate(o.rot);
    g.globalAlpha *= o.a ?? 1;
    g.drawImage(tmp, -w / 2, -h / 2, w, h);
    g.restore();
  }
  var VC = [];
  function voronoi() {
    const pts = [];
    const cw = 66;
    for (let j = -1; j < 14; j++) for (let i = -1; i < 8; i++) pts.push([i * cw + cw * (0.5 + 0.8 * (hash(i * 13 + j * 7) - 0.5)) + j % 2 * cw / 2, j * cw + cw * (0.5 + 0.8 * (hash(i * 5 + j * 19 + 3) - 0.5))]);
    VC = pts.map((p, k) => {
      let poly = [[0, 0], [440, 0], [440, 800], [0, 800]];
      pts.forEach((q, m) => {
        if (m == k || Math.hypot(q[0] - p[0], q[1] - p[1]) > 230) return;
        const nx = q[0] - p[0], ny = q[1] - p[1], d = (q[0] ** 2 + q[1] ** 2 - p[0] ** 2 - p[1] ** 2) / 2, o = [];
        for (let i = 0; i < poly.length; i++) {
          const a = poly[i], b = poly[(i + 1) % poly.length], fa = a[0] * nx + a[1] * ny - d, fb = b[0] * nx + b[1] * ny - d;
          if (fa <= 0) o.push(a);
          if (fa * fb < 0) {
            const s = fa / (fa - fb);
            o.push([lerp(a[0], b[0], s), lerp(a[1], b[1], s)]);
          }
        }
        poly = o;
      });
      return { p, poly, a: hash(k * 3) * Math.PI, l: hash(k * 11) };
    }).filter((c) => c.poly.length > 2);
  }
  function fluencia(t, X, Y, o = {}) {
    const s = o.s || 1, st = 0.1 * ss(0, 0.12, t) + 0.12 * t + 0.34 * Math.pow(ss(0.68, 1, t), 2.2), roto = ss(0.965, 1, t), T = lerp(700, 1080, ss(0, 0.1, t));
    const cuello = (y) => 1 - (0.06 * st + 0.3 * Math.pow(ss(0.6, 1, t), 2) * Math.exp(-(((y - 430) / 120) ** 2)));
    const map = (q, c) => {
      const cr = 1 - 0.1 * Math.pow(ss(0.55, 0.98, t), 1.5) - 0.012;
      const x = c.p[0] + (q[0] - c.p[0]) * cr, y = c.p[1] + (q[1] - c.p[1]) * cr;
      const yy = y * (1 + st * 0.45) + (c.p[1] > 430 ? 70 * roto : 0);
      return [X + (x - 220) * cuello(y) * s, Y + yy * s];
    };
    g.save();
    g.shadowColor = heat(1200, 0.7);
    g.shadowBlur = 40;
    g.fillStyle = "#120806";
    g.beginPath();
    g.rect(X - 222 * s * cuello(0), Y, 444 * s * cuello(0), 4);
    g.fill();
    g.shadowBlur = 0;
    VC.forEach((c) => {
      const P = c.poly.map((q) => map(q, c));
      const cu = () => {
        g.beginPath();
        P.forEach((q, i) => i ? g.lineTo(...q) : g.moveTo(...q));
        g.closePath();
      };
      cu();
      g.fillStyle = heat(T - 90 + 200 * c.l);
      g.fill();
      g.save();
      g.clip();
      g.strokeStyle = `rgba(255,225,180,${0.1 + 0.16 * c.l})`;
      g.lineWidth = 1.6;
      const m = map(c.p, c), dx = Math.cos(c.a), dy = Math.sin(c.a);
      for (let i = -9; i <= 9; i++) {
        const ox = m[0] - dy * i * 9 * s, oy = m[1] + dx * i * 9 * s;
        g.beginPath();
        g.moveTo(ox - dx * 90 * s, oy - dy * 90 * s);
        g.lineTo(ox + dx * 90 * s, oy + dy * 90 * s);
        g.stroke();
      }
      g.restore();
    });
    const by = Y + (800 * (1 + st * 0.45) + 70 * roto) * s;
    g.fillStyle = "#59626d";
    g.fillRect(X - 250 * s, Y - 34 * s, 500 * s, 36 * s);
    g.fillRect(X - 250 * s, by - 2, 500 * s, 34 * s);
    g.fillStyle = "#ffb25a";
    const ay = by + 44 * s;
    g.fillRect(X - 9 * s, ay, 18 * s, 52 * s);
    g.beginPath();
    g.moveTo(X - 34 * s, ay + 48 * s);
    g.lineTo(X + 34 * s, ay + 48 * s);
    g.lineTo(X, ay + 92 * s);
    g.fill();
    g.restore();
    return { st, by };
  }
  function curva(x, y, w, h, k, a) {
    if (a <= 0) return;
    const Y = (u) => y + h - h * 0.92 * (0.26 * ss(-0.12, 0.12, u) * 1 - 0.13 + 0.17 * u + 0.7 * Math.pow(ss(0.66, 1, u), 2.2));
    g.save();
    g.globalAlpha = a;
    g.strokeStyle = "rgba(255,255,255,.4)";
    g.lineWidth = 2;
    g.beginPath();
    g.moveTo(x, y);
    g.lineTo(x, y + h);
    g.lineTo(x + w, y + h);
    g.stroke();
    g.strokeStyle = "#ffb25a";
    g.lineWidth = 7;
    g.lineJoin = "round";
    g.lineCap = "round";
    g.beginPath();
    for (let i = 0; i <= 80; i++) {
      const u = k * i / 80;
      i ? g.lineTo(x + u * w, Y(u)) : g.moveTo(x + u * w, Y(u));
    }
    g.stroke();
    g.fillStyle = "#fff";
    g.beginPath();
    g.arc(x + k * w, Y(k), 11, 0, 7);
    g.fill();
    g.restore();
    text(g, "cu\xE1nto se estira", x + 16, y + 30, 36, { a: a * 0.85, w: 500, c: "#d9d6cf" });
    text(g, "horas de vuelo", x + w, y + h + 44, 36, { a: a * 0.85, w: 500, c: "#d9d6cf", al: "right" });
  }
  var PAL = ["#2f6db5", "#c8432b", "#3d9a68", "#8a4fb0", "#c25a1c", "#2aa5a8", "#b83a78", "#7b9a2b", "#4b57c4", "#a33d52"];
  var ORO = [232, 190, 96];
  var GR;
  var GH = 200;
  var GW = 330;
  function granos() {
    let n = 60, b = [], q;
    for (let i = 0; i < n; i++) b.push({ x0: i * GW / n, x1: (i + 1) * GW / n, c: i == 33 ? -1 : i % 10, v: i == 33 ? 0 : (hash(i * 9) - 0.5) * 0.9 });
    const [c, cg] = mk(GW, GH);
    GR = c;
    for (let y = 0; y < GH; y++) {
      for (let i = 0; i < b.length - 1; i++) {
        const a = b[i], d = b[i + 1], w = Math.abs(a.v) < Math.abs(d.v) ? a.v + 0.32 : d.v - 0.32;
        const m = cl(a.x1 + w * 0.55 + (hash(y * 31 + i) - 0.5) * 0.6, a.x0, d.x1);
        a.x1 = d.x0 = m;
      }
      b = b.filter((a) => a.x1 - a.x0 > 0.6);
      for (let i = 0; i < b.length - 1; i++) b[i + 1].x0 = b[i].x1;
      b[0].x0 = 0;
      b[b.length - 1].x1 = GW;
      b.forEach((a) => {
        cg.fillStyle = a.c < 0 ? `rgb(${ORO})` : PAL[a.c];
        cg.fillRect(a.x0, GH - 1 - y, a.x1 - a.x0 + 0.5, 1);
      });
    }
  }
  function cristal(p, X, o = {}) {
    const s = o.s || 1, yB = o.y || H - 70, h1 = 170 * s, h2 = 210 * s, hA = 640 * s, wS = 280 * s;
    g.save();
    const q = g.createLinearGradient(X - 190 * s, 0, X + 190 * s, 0);
    q.addColorStop(0, "#7a3d1c");
    q.addColorStop(0.4, "#e09a5e");
    q.addColorStop(1, "#7a3d1c");
    g.fillStyle = q;
    g.fillRect(X - 190 * s, yB, 380 * s, 30 * s);
    const a = cl(p / 0.22), b = cl((p - 0.22) / 0.26), c = cl((p - 0.48) / 0.42);
    const yT = yB - h1, yS = yT - h2;
    g.strokeStyle = "rgba(239,230,210,.35)";
    g.lineWidth = 3 * s;
    g.strokeRect(X - wS / 2, yT, wS, h1);
    g.save();
    g.beginPath();
    g.rect(X - wS / 2, yB - h1 * a, wS, h1 * a);
    g.clip();
    g.imageSmoothingEnabled = true;
    g.drawImage(GR, X - wS / 2, yT, wS, h1);
    g.restore();
    if (a > 0 && a < 1) {
      g.fillStyle = "rgba(255,236,190,.95)";
      g.fillRect(X - wS / 2, yB - h1 * a - 3, wS, 5);
    }
    const turns = 2.25, A = 62 * s, pt = (u) => [X + A * Math.sin(u * turns * 2 * Math.PI) * Math.min(1, Math.sin(Math.PI * cl(u, 0, 1)) * 3), yT - u * h2, Math.cos(u * turns * 2 * Math.PI)];
    const tube = (u0, u1, w, col, off, z, seg) => {
      g.lineWidth = w;
      g.lineCap = "butt";
      g.lineJoin = "round";
      const n = Math.max(4, Math.ceil((u1 - u0) * 160));
      let on = false;
      g.strokeStyle = col;
      g.beginPath();
      for (let i = 0; i <= n; i++) {
        const P = pt(lerp(u0, u1, i / n));
        const v = P[2] >= -0.02 === z || Math.abs(P[2]) < 0.03;
        if (!v) {
          on = false;
          continue;
        }
        on ? g.lineTo(P[0], P[1] + off) : g.moveTo(P[0], P[1] + off);
        on = true;
      }
      g.stroke();
    };
    for (const z of [false, true]) {
      tube(0, 1, 44 * s, z ? "#39414b" : "#1e242b", 0, z);
      if (b > 0) {
        const L = [2, 5, -1, 1, 3];
        L.forEach((ci, i) => {
          const wmax = 32 * s, fin = [0.16, 0.34, 9, 0.24, 0.08][i], col = ci < 0 ? `rgb(${ORO})` : PAL[ci];
          if (ci < 0) return;
          const u1 = Math.min(b, fin);
          tube(0, u1, wmax / 5 + 1, col, (i - 2) * wmax / 5, z);
        });
        const cg = z ? `rgb(${ORO})` : "rgb(150,120,58)";
        tube(0, Math.min(b, 0.16), 32 * s / 5 + 1, cg, 0, z);
        if (b > 0.16) tube(0.16, Math.min(b, 0.34), 32 * s * 0.6, cg, -3 * s, z);
        if (b > 0.34) tube(0.34, b, 32 * s, cg, 0, z);
      }
    }
    const wA = hA * FW / FH, x0 = X - wA * 0.455, y0 = yS - hA;
    tg.globalCompositeOperation = "copy";
    tg.drawImage(sil, 0, 0);
    tg.globalCompositeOperation = "source-in";
    tg.fillStyle = "#232a32";
    tg.fillRect(0, 0, FW, FH);
    g.drawImage(tmp, x0, y0, wA, hA);
    if (c > 0) {
      tg.globalCompositeOperation = "copy";
      tg.drawImage(sil, 0, 0);
      tg.globalCompositeOperation = "source-in";
      const yy = FH * (1 - c), gr = tg.createLinearGradient(0, 0, FW, FH);
      gr.addColorStop(0, "#f3d58e");
      gr.addColorStop(0.5, `rgb(${ORO})`);
      gr.addColorStop(1, "#a9802f");
      tg.fillStyle = gr;
      tg.fillRect(0, yy, FW, FH);
      tg.globalCompositeOperation = "source-atop";
      tg.strokeStyle = "rgba(255,250,230,.30)";
      tg.lineWidth = 2.5;
      for (let i = 0; i < 30; i++) {
        tg.beginPath();
        tg.moveTo(i * 36 - 20, yy);
        tg.lineTo(i * 36 - 20, FH);
        tg.stroke();
      }
      for (let j = 0; j < 52; j++) {
        const y = FH - j * 36;
        if (y > yy) {
          tg.beginPath();
          tg.moveTo(0, y);
          tg.lineTo(FW, y);
          tg.stroke();
        }
      }
      if (c < 1) {
        tg.fillStyle = "rgba(255,246,220,.95)";
        tg.fillRect(0, yy, FW, 9);
      }
      g.drawImage(tmp, x0, y0, wA, hA);
    }
    if (o.foto > 0) alabe(x0 + wA / 2, y0 + hA / 2, hA, { a: o.foto, luz: 1.08 });
    g.restore();
  }
  var TM = (a, f, c) => 1600 - 300 * a - 160 * f - 90 * c;
  var usa = (c) => {
    g = c;
  };
  async function initLam(u) {
    foto = new Image();
    foto.src = u;
    await foto.decode();
    [sil, bg] = mk(FW, FH);
    bg.drawImage(foto, 0, 0);
    bg.globalCompositeOperation = "source-in";
    bg.fillStyle = "#fff";
    bg.fillRect(0, 0, FW, FH);
    voronoi();
    granos();
  }

  // laminas.js
  var quieto = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var prep = (c, w, h) => {
    const k = Math.min(2, Math.max(1, c.clientWidth * Math.min(devicePixelRatio || 1, 2) / w));
    c.width = w * k;
    c.height = h * k;
    const g2 = c.getContext("2d");
    g2.setTransform(k, 0, 0, k, 0, 0);
    return g2;
  };
  var fondo = (g2, w, h, a, b) => {
    const q = g2.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w * 0.75);
    q.addColorStop(0, a);
    q.addColorStop(1, b);
    g2.fillStyle = q;
    g2.fillRect(0, 0, w, h);
  };
  var visto = (el, f) => new IntersectionObserver((e) => f(e[e.length - 1].isIntersecting), { threshold: 0.15 }).observe(el);
  (async () => {
    await Promise.all([initLam("img/alabe.webp"), document.fonts.load("700 40px Shoulders"), document.fonts.load("500 40px Shoulders")]);
    const vivo = (id, w, h, draw, seg) => {
      const b = document.getElementById(id);
      if (!b) return;
      const c = b.querySelector("canvas"), r = b.querySelector("input"), bt = b.querySelector("button");
      const pinta = () => {
        const g2 = prep(c, w, h);
        g2.save();
        usa(g2);
        draw(g2, r.value / 1e3);
        g2.restore();
      };
      let on = false, ant = 0, raf = 0;
      const paso = (t) => {
        if (!on) return;
        const d2 = Math.min(0.05, (t - ant) / 1e3);
        ant = t;
        r.value = Math.min(1e3, +r.value + d2 * 1e3 / seg);
        pinta();
        if (+r.value >= 1e3) {
          para();
          return;
        }
        raf = requestAnimationFrame(paso);
      };
      const para = () => {
        on = false;
        cancelAnimationFrame(raf);
        bt.textContent = +r.value >= 1e3 ? "Otra vez" : "Seguir";
      }, va = () => {
        if (+r.value >= 1e3) r.value = 0;
        on = true;
        ant = performance.now();
        bt.textContent = "Parar";
        raf = requestAnimationFrame(paso);
      };
      bt.onclick = () => on ? para() : va();
      r.oninput = () => {
        if (on) para();
        pinta();
      };
      pinta();
      let ya = false;
      visto(c, (v) => {
        if (v && !ya && !quieto) {
          ya = true;
          r.value = 0;
          va();
        } else if (!v && on) para();
      });
      addEventListener("resize", () => on || pinta());
    };
    vivo("v-fluencia", 1e3, 860, (g2, k) => {
      fondo(g2, 1e3, 860, "#2a120a", "#070505");
      fluencia(k, 730, 70, { s: 0.78 });
      curva(70, 250, 420, 330, k, 1);
    }, 11);
    vivo("v-cristal", 760, 1100, (g2, k) => {
      fondo(g2, 760, 1100, "#16202c", "#06080b");
      cristal(k, 380, { s: 1, y: 1040, foto: Math.max(0, (k - 0.93) / 0.07) });
    }, 13);
    const d = document.getElementById("v-defensas");
    if (d) {
      const c = d.querySelector("canvas"), b = [...d.querySelectorAll("[role=switch]")], T = d.querySelector(".grados"), es = d.querySelector(".estado"), mar = d.querySelector(".marca");
      const o = [1, 1, 1], q = [1, 1, 1];
      let m = 1050, on = false, t = 4, ant = 0;
      const pon = () => {
        b.forEach((x, i) => {
          x.setAttribute("aria-checked", !!o[i]);
          if (i == 1) x.disabled = !o[0];
        });
      };
      b.forEach((x, i) => x.onclick = () => {
        o[i] = o[i] ? 0 : 1;
        if (i == 0 && !o[0]) o[1] = 0;
        pon();
        if (!on || quieto) {
          m = TM(...o);
          q[0] = o[0];
          q[1] = o[1];
          q[2] = o[2];
          uno();
        }
      });
      const uno = () => {
        const g2 = prep(c, 1400, 760);
        fondo(g2, 1400, 760, "#3a1206", "#0a0403");
        usa(g2);
        perfilEscena(g2, { S: 300, x: 700, y: 370, rot: -0.12, t, aire: q[0], film: q[1], cer: q[2], metal: m, gas: 0.9 });
        const M2 = Math.round(m / 10) * 10;
        T.textContent = M2.toLocaleString("de-DE", { useGrouping: true }) + " \xB0C";
        const mal = M2 >= 1350;
        d.classList.toggle("mal", mal);
        es.textContent = mal ? "Se funde" : M2 > 1120 ? "Aguanta, pero poco tiempo" : "Aguanta miles de horas";
        mar.style.left = (m - 900) / 800 * 100 + "%";
      };
      const bucle = (n) => {
        if (!on) return;
        const dt = Math.min(0.05, (n - ant) / 1e3);
        ant = n;
        t += dt;
        const k = 1 - Math.exp(-dt * 3);
        m += (TM(...o) - m) * k * 0.8;
        for (let i = 0; i < 3; i++) q[i] += (o[i] - q[i]) * k;
        uno();
        requestAnimationFrame(bucle);
      };
      pon();
      uno();
      visto(c, (v) => {
        if (v && !on && !quieto) {
          on = true;
          ant = performance.now();
          requestAnimationFrame(bucle);
        } else if (!v) on = false;
      });
    }
  })();
})();
