// Hàm phân phối dùng cho công cụ tra bảng (tính trực tiếp, không cần mạng).
const TK = (() => {
  // log Gamma (Lanczos)
  const lg = x => { const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, .001208650973866179, -.000005395239384953]; let y = x, t = x + 5.5; t -= (x + .5) * Math.log(t); let s = 1.000000000190015; for (const a of c) s += a / ++y; return -t + Math.log(2.5066282746310005 * s / x); };
  // hàm Gamma không đầy đủ (chuỗi và liên phân số), dùng để tính Φ chính xác
  const gp = (a, x) => {
    if (x <= 0) return 0;
    if (x < a + 1) { let s = 1 / a, d = s; for (let n = 1; n < 500; n++) { d *= x / (a + n); s += d; if (Math.abs(d) < Math.abs(s) * 1e-15) break; } return s * Math.exp(-x + a * Math.log(x) - lg(a)); }
    let b = x + 1 - a, c = 1e300, d = 1 / b, h = d;
    for (let i = 1; i < 500; i++) { const an = -i * (i - a); b += 2; d = 1 / (an * d + b || 1e-300); c = b + an / c || 1e-300; const e = d * c; h *= e; if (Math.abs(e - 1) < 1e-15) break; }
    return 1 - Math.exp(-x + a * Math.log(x) - lg(a)) * h;
  };
  const Phi = z => z >= 0 ? .5 + .5 * gp(.5, z * z / 2) : .5 - .5 * gp(.5, z * z / 2);
  // hàm Beta không đầy đủ, dùng cho phân phối Student
  const bcf = (a, b, x) => { let m, c = 1, d = 1 / (1 - (a + b) * x / (a + 1)), h = d; for (m = 1; m < 300; m++) { const m2 = 2 * m; let q = m * (b - m) * x / ((a + m2 - 1) * (a + m2)); d = 1 / (1 + q * d); c = 1 + q / c; h *= d * c; q = -(a + m) * (a + b + m) * x / ((a + m2) * (a + m2 + 1)); d = 1 / (1 + q * d); c = 1 + q / c; const e = d * c; h *= e; if (Math.abs(e - 1) < 1e-14) break; } return h; };
  const ib = (a, b, x) => { if (x <= 0) return 0; if (x >= 1) return 1; const f = Math.exp(lg(a + b) - lg(a) - lg(b) + a * Math.log(x) + b * Math.log(1 - x)); return x < (a + 1) / (a + b + 2) ? f * bcf(a, b, x) / a : 1 - f * bcf(b, a, 1 - x) / b; };
  const T = (t, k) => { const p = .5 * ib(k / 2, .5, k / (k + t * t)); return t > 0 ? 1 - p : p; };
  const nguoc = (F, p) => { let a = -400, b = 400; for (let i = 0; i < 200; i++) { const m = (a + b) / 2; F(m) < p ? a = m : b = m; } return (a + b) / 2; };
  const lC = (n, k) => lg(n + 1) - lg(k + 1) - lg(n - k + 1);
  const binom = (k, n, p) => k < 0 || k > n ? 0 : p === 0 ? +(k === 0) : p === 1 ? +(k === n) : Math.exp(lC(n, k) + k * Math.log(p) + (n - k) * Math.log(1 - p));
  const pois = (k, l) => k < 0 ? 0 : Math.exp(-l + k * Math.log(l) - lg(k + 1));
  const mau = (x, f) => { const n = f.reduce((a, b) => a + b, 0), m = x.reduce((s, a, i) => s + a * f[i], 0) / n, s2 = x.reduce((s, a, i) => s + f[i] * (a - m) * (a - m), 0) / (n - 1); return { n, m, s2, s: Math.sqrt(s2) }; };
  return { Phi, z: p => nguoc(Phi, p), T, t: (p, k) => nguoc(t => T(t, k), p), binom, pois, mau };
})();
if (typeof module !== 'undefined') module.exports = TK;
