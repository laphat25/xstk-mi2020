{
const $ = (s, g = document) => g.querySelector(s), $$ = (s, g = document) => [...g.querySelectorAll(s)];
const app = $('#app'), top_ = $('#top'), KEY = 'xstk.v1', PHUT = 90;
const CH = ['', 'Sự kiện ngẫu nhiên và phép tính xác suất', 'Biến ngẫu nhiên và phân phối xác suất', 'Biến ngẫu nhiên hai chiều', 'Ước lượng tham số', 'Kiểm định giả thuyết'];
const MUC = ['', 'Cơ bản', 'Sát đề thi', 'Khó'];

// ---------- trạng thái: tt = đánh dấu bài, nh = đáp án đã gõ, de = bài thi
let S = { tt: {}, nh: {}, de: {} };
try { S = Object.assign(S, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch {}
const luu = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch {} };

// ---------- công cụ hiển thị
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const tex = s => String(s).replace(/\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g, (m, a, b) => katex.renderToString(a || b, { displayMode: !!a, throwOnError: false, strict: 'ignore' }));
const so = (x, d = 4) => (Math.abs(x) < 5 * 10 ** (-d - 1) ? 0 : x).toLocaleString('vi-VN', { maximumFractionDigits: d, useGrouping: false });
const chu = i => 'abcdefgh'[i];

function doc(s, a) { // đọc số người dùng gõ: 0,95  0.95  3/10  95%
  s = s.trim().replace(/\s/g, '').replace('−', '-'); if (!s) return NaN;
  if (a && Number.isInteger(a.v) && Math.abs(a.v) >= 1000 && /^-?\d{1,3}([.,]\d{3})+$/.test(s)) s = s.replace(/[.,]/g, '');
  let k = 1; if (s.endsWith('%')) { s = s.slice(0, -1); if (!/phần trăm/i.test(a?.l || '')) k = .01; }
  const p = s.replace(/,/g, '.').split('/').map(x => x === '' ? NaN : Number(x));
  return (p.length === 2 ? p[0] / p[1] : p.length === 1 ? p[0] : NaN) * k;
}
const dung = (a, x) => a.k === 'c' ? x !== '' && x != null && +x === a.v : Math.abs(doc(x || '', a) - a.v) <= a.t + 1e-9;
const dapso = a => a.k === 'c' ? a.o[a.v] : '$' + so(a.v).replace(',', '{,}') + '$';

const oNhap = (a, id, val) => {
  const l = tex(a.l || 'Đáp số');
  return a.k === 'c'
    ? `<label for="${id}"><span>${l}</span><select id="${id}"><option value="">Chọn…</option>${a.o.map((o, i) => `<option value="${i}" ${val === String(i) ? 'selected' : ''}>${esc(o.replace(/\$|\\/g, '').replace(/theta_(\d)/g, (m, d) => 'θ' + '₀₁₂₃'[d]))}</option>`).join('')}</select></label>`
    : `<label for="${id}"><span>${l}</span><input id="${id}" autocomplete="off" inputmode="text" value="${esc(val || '')}"></label>`;
};

// ---------- trang chủ
const CAUTRUC = [
  ['Câu 1', ['Phép toán sự kiện', 'd15'], ['Sự kiện, xác suất có điều kiện', 'd13'], ['Sơ đồ hệ thống', 'd15'], ['Bayes, kiểm tra hai lần', 'd16']],
  ['Câu 2', ['Hàm của biến liên tục', 'd22'], ['Kỳ vọng tiền phạt', 'd21'], ['Mật độ và mốt nhị thức', 'd22'], ['Phân phối đều, giới hạn trung tâm', 'd26']],
  ['Câu 3', ['Phân phối đều trên miền phẳng', 'd32'], ['Bảng hai chiều, tính độc lập', 'd31'], ['Hàm xác suất dạng cấp số nhân', 'd31'], ['Mật độ trên tam giác, kỳ vọng có điều kiện', 'd32']],
  ['Câu 4', ['Ước lượng không chệch, khoảng tin cậy, cỡ mẫu', 'd44'], ['Khoảng tin cậy cho trung bình', 'd41'], ['4 điểm: khoảng tin cậy, cỡ mẫu, kiểm định trung bình', 'd41'], ['4 điểm: khoảng một phía, cỡ mẫu tỷ lệ, hai kiểm định', 'd43']],
  ['Câu 5', ['Kiểm định tỷ lệ, so sánh hai kỳ vọng', 'd53'], ['Kiểm định trung bình', 'd51'], null, null]];
const xong = d => d.b.filter(b => S.tt[b.id] === 1).length;
const hangDang = d => `<li><a href="#${d.id}"><span>${d.ten}</span><span class="vach" aria-hidden="true"><i style="width:${100 * xong(d) / d.b.length}%"></i></span><span class="dem">${xong(d)}/${d.b.length}</span></a></li>`;
const dsChuong = (loc = () => true) => [1, 2, 3, 4, 5].map(c => { const ds = DANG.filter(d => d.ch === c && loc(d)); return ds.length ? `<section class="chuong"><h3>${CH[c]}</h3><ul class="dsdang">${ds.map(hangDang).join('')}</ul></section>` : ''; }).join('');
const dsDe = () => DE.map(d => { const s = S.de[d.id]; return `<a href="#${d.id}"><strong>${d.ten}</strong><span>${d.kieu}</span>${s?.nop ? daCham(d, s) ? `<b class="diem">${so(tong(d), 2)}</b>` : '<span>Đã nộp, chưa chấm</span>' : s?.bd ? '<span>Đang làm dở</span>' : ''}</a>`; }).join('');

function trangchu() {
  app.innerHTML = `<section class="band oly"><div class="mo"><div>
    <h1>Ôn thi cuối kỳ Xác&nbsp;suất thống&nbsp;kê MI2020</h1>
    <p style="margin-top:16px">Học theo ${DANG.length} dạng bài với ${DANG.reduce((s, d) => s + d.b.length, 0)} bài có lời giải từng bước, rồi làm ${DE.length} đề thi thử tự luận ${PHUT} phút.</p>
    <div class="hang"><a class="nut chinh" href="#dang-bai">Học theo dạng</a><a class="nut" href="#thi-thu" style="background:var(--giay)">Làm đề thi thử</a></div></div>
    <div class="cong"><svg id="hc" role="img" aria-label="Đường cong chuẩn tắc, phần tô đỏ là miền bác bỏ"></svg>
      <div class="docso"><div>Giá trị tới hạn<b id="o-z"></b></div><div>Miền bác bỏ (α)<b class="d" id="o-a"></b></div><div>Độ tin cậy<b id="o-g"></b></div></div>
      <label for="z-keo">Kéo để đổi giá trị tới hạn</label><input type="range" id="z-keo" min="0" max="3.5" step="0.001" value="1.96">
      <div class="hang"><button type="button" id="phia" aria-pressed="true">Hai phía</button>${[90, 95, 98, 99].map(g => `<button type="button" data-g="${g}">${g}%</button>`).join('')}</div></div></div></section>
  <section class="band xam"><div><h2>Đề MI2020 các kỳ gần đây hỏi gì</h2><p style="margin-top:8px">Tổng hợp từ bảy đề cuối kỳ 2024.1–2025.2. Đề tự luận, 90 phút, thang 10. Từ kỳ 2025.1 còn 4 câu, riêng câu thống kê chiếm 4 điểm.</p>
    <table class="bang stack"><thead><tr><th></th><th>Kỳ 2024.1</th><th>Kỳ 2024.2</th><th>Kỳ 2025.1</th><th>Kỳ 2025.2</th></tr></thead><tbody>${CAUTRUC.map(r => `<tr><th>${r[0]}</th>${r.slice(1).map((c, i) => `<td data-l="Kỳ ${['2024.1', '2024.2', '2025.1', '2025.2'][i]}">${c ? `<a href="#${c[1]}">${c[0]}</a>` : 'Không có'}</td>`).join('')}</tr>`).join('')}</tbody></table></div></section>
  <section class="band"><div><h2>Tiến độ theo dạng</h2><div style="margin-top:16px">${dsChuong()}</div></div></section>
  <section class="band muc"><div><h2>Đề thi thử</h2><div class="dsde">${dsDe()}</div></div></section>`;
  duongcong();
}
function duongcong() {
  const svg = $('#hc'), keo = $('#z-keo'); let hai = true;
  const ve = () => {
    const W = svg.clientWidth, H = svg.clientHeight; if (!W) return;
    const z = +keo.value, x = t => W / 2 + t * (W - 24) / 7.6, y = t => H - 30 - Math.exp(-(t ** 2) / 2) * (H - 56);
    const duong = (a, b) => { let d = ''; for (let i = 0; i <= 90; i++) { const t = a + (b - a) * i / 90; d += `${i ? 'L' : 'M'}${x(t).toFixed(1)} ${y(t).toFixed(1)}`; } return d; };
    const vung = (a, b) => `${duong(a, b)}L${x(b)} ${H - 30}L${x(a)} ${H - 30}Z`;
    const a = (hai ? 2 : 1) * (1 - TK.Phi(z));
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    svg.innerHTML = `<path d="${vung(-3.7, 3.7)}" fill="var(--nen)"/><path d="${vung(z, 3.7)}" fill="var(--do)"/>${hai ? `<path d="${vung(-3.7, -z)}" fill="var(--do)"/>` : ''}
      <path d="${duong(-3.7, 3.7)}" fill="none" stroke="var(--link)" stroke-width="3"/><path d="M8 ${H - 30}H${W - 8}" stroke="var(--muc)" stroke-width="1.5"/>
      ${(hai ? [-z, z] : [z]).map(t => `<path d="M${x(t)} ${y(t)}V${H - 24}" stroke="var(--do)" stroke-width="2"/><text class="d" x="${Math.min(W - 24, Math.max(24, x(t)))}" y="${H - 8}" text-anchor="middle">${so(t, 2)}</text>`).join('')}
      ${z > .45 || !hai ? `<text x="${x(hai ? 0 : Math.min(0, z - .9))}" y="${H - 8}" text-anchor="middle">${hai ? '0' : ''}</text>` : ''}
      <text x="${x(0)}" y="${H * .62}" text-anchor="middle">${z > .9 && W > 420 ? 'Chưa bác bỏ H₀' : ''}</text>`;
    $('#o-z').textContent = so(z, 3); $('#o-a').textContent = so(a, 3); $('#o-g').textContent = so(100 * (1 - a), 1) + '%';
  };
  keo.oninput = ve;
  $('#phia').onclick = e => { hai = !hai; e.target.textContent = hai ? 'Hai phía' : 'Một phía'; e.target.setAttribute('aria-pressed', hai); ve(); };
  $$('[data-g]').forEach(b => b.onclick = () => { const a = 1 - b.dataset.g / 100; keo.value = TK.z(1 - (hai ? a / 2 : a)); ve(); });
  const ro = new ResizeObserver(ve); ro.observe(svg);
}

// ---------- dạng bài
function trangdang() {
  app.innerHTML = `<section class="band"><div><h1>Dạng bài</h1><p style="margin-top:12px">Mỗi dạng gồm dấu hiệu nhận biết, cách giải, lỗi hay gặp và 5–6 bài từ dễ đến khó. Viết lời giải ra giấy như thi tự luận, nhập đáp số để kiểm tra, rồi mới mở lời giải để so cách trình bày.</p>
    <div class="loc"><input id="tim" type="search" placeholder="Tìm trong đề bài, ví dụ: Poisson, cỡ mẫu, xe buýt" aria-label="Tìm bài"><button type="button" id="canon" aria-pressed="false">Chỉ bài cần ôn lại</button></div>
    <div id="kqtim"></div></div></section>`;
  const bo = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd');
  const chay = () => {
    const q = bo($('#tim').value.trim()), on = $('#canon').getAttribute('aria-pressed') === 'true';
    if (!q && !on) return $('#kqtim').innerHTML = dsChuong();
    const r = []; for (const d of DANG) for (const b of d.b) if ((!on || S.tt[b.id] === 2) && (!q || bo(d.ten + ' ' + b.q + ' ' + b.p.map(p => p.q).join(' ')).includes(q))) r.push([d, b]);
    $('#kqtim').innerHTML = r.length ? `<ul class="dsdang">${r.map(([d, b]) => `<li><a href="#${b.id}"><span>${esc(b.q.replace(/<svg[\s\S]*<\/svg>|<div class="scroll">[\s\S]*?<\/div>|<[^>]+>/g, ' ').replace(/\$[^$]*\$/g, '…').trim().slice(0, 130))}…</span><span class="dem" style="grid-column:span 2">${b.id.replace('d', '').replace(/^(\d)(\d)/, '$1.$2')}</span></a></li>`).join('')}</ul>`
      : `<p>${on ? 'Chưa có bài nào được đánh dấu cần ôn lại. Bấm “Cần ôn lại” dưới một bài để đưa vào đây.' : 'Không tìm thấy bài nào. Thử từ khoá ngắn hơn.'}</p>`;
  };
  $('#tim').oninput = chay; $('#canon').onclick = e => { e.target.setAttribute('aria-pressed', e.target.getAttribute('aria-pressed') !== 'true'); chay(); }; chay();
}
function motdang(id) {
  const [d0, sb] = id.split('-'), i = DANG.findIndex(d => d.id === d0), d = DANG[i]; if (!d) return trangdang();
  const ben = [1, 2, 3, 4, 5].map(c => `<h3>${CH[c]}</h3>${DANG.filter(x => x.ch === c).map(x => `<a href="#${x.id}" ${x === d ? 'aria-current="page"' : ''}>${x.ten}</a>`).join('')}`).join('');
  app.innerHTML = `<div class="band"><div class="haicot"><aside class="ben" aria-label="Các dạng">${ben}</aside><article>
    <p class="ui" style="color:var(--nhat);font-size:14px">Chương ${d.ch}: ${CH[d.ch]}</p><h1>${d.ten}</h1>
    <p style="margin-top:14px;font-size:18px">${tex(d.dau)}</p>${d.de ? `<p><b>Trong đề thi:</b> ${tex(d.de)}</p>` : ''}
    <section class="pp"><h3 style="margin-bottom:10px">Cách giải</h3>${tex(d.pp)}</section>
    <h3>Lỗi hay gặp</h3><ul class="sai">${d.sai.map(s => `<li>${tex(s)}</li>`).join('')}</ul>
    <h2 style="margin:34px 0 16px">Bài tập</h2>${d.b.map((b, k) => baitap(b, k)).join('')}
    <div class="hang" style="justify-content:space-between;border-top:1.5px solid var(--ke);padding-top:20px">${i ? `<a class="nut" href="#${DANG[i - 1].id}">Dạng trước: ${DANG[i - 1].ten}</a>` : '<span></span>'}${DANG[i + 1] ? `<a class="nut chinh" href="#${DANG[i + 1].id}">Dạng tiếp: ${DANG[i + 1].ten}</a>` : '<a class="nut chinh" href="#thi-thu">Làm đề thi thử</a>'}</div>
  </article></div></div>`;
  $$('.bt').forEach(el => ganbai(el, d.b.find(b => b.id === el.id)));
  const cur = $('.ben [aria-current]'); if (cur) cur.parentElement.scrollTop = cur.offsetTop - 120;
  if (sb) $('#' + CSS.escape(id))?.scrollIntoView();
}
const baitap = (b, k) => `<section class="bt" id="${b.id}"><header><h3>Bài ${k + 1}</h3><span class="ui">${MUC[b.lv]}</span></header><div class="de">${tex(b.q)}</div>
  ${b.p.map((p, j) => `<div class="y" data-j="${j}"><div class="cauhoi">${b.p.length > 1 ? `<b>${chu(j)})</b> ` : ''}${tex(p.q)}</div>
    <form class="nhap">${p.a.map((a, m) => oNhap(a, `${b.id}-${j}-${m}`, S.nh[`${b.id}-${j}-${m}`])).join('')}<button>Kiểm tra</button></form><div class="kq" role="status"></div>
    <details><summary>Lời giải</summary><div class="giai"></div></details></div>`).join('')}
  <div class="hang"><button type="button" data-tt="1" aria-pressed="${S.tt[b.id] === 1}">Đã nắm</button><button type="button" data-tt="2" aria-pressed="${S.tt[b.id] === 2}">Cần ôn lại</button></div></section>`;
function ganbai(el, b) {
  $$('.y', el).forEach(y => {
    const j = +y.dataset.j, p = b.p[j], o = $$('input,select', y);
    o.forEach(x => x.oninput = () => { S.nh[x.id] = x.value; luu(); x.classList.remove('dung', 'saii'); });
    $('form', y).onsubmit = e => {
      e.preventDefault(); const kq = $('.kq', y);
      if (o.every(x => !x.value.trim())) { kq.className = 'kq'; kq.textContent = 'Nhập đáp số trước đã. Có thể gõ 0,95 hoặc 3/10 hoặc 95%.'; return; }
      const r = o.map((x, m) => { const ok = dung(p.a[m], x.value); x.classList.toggle('dung', ok); x.classList.toggle('saii', !ok); return ok; });
      const n = r.filter(Boolean).length; kq.className = 'kq ' + (n === r.length ? 'dung' : 'saii');
      kq.textContent = n === r.length ? 'Đúng.' : n ? `Đúng ${n} trong ${r.length} ô. Xem lại ô viền đỏ.` : 'Chưa đúng. Thử lại hoặc mở lời giải.';
    };
    $('details', y).ontoggle = e => { const g = $('.giai', y); if (e.target.open && !g.innerHTML) g.innerHTML = tex(p.s); };
  });
  $$('[data-tt]', el).forEach(n => n.onclick = () => { const v = +n.dataset.tt; if (S.tt[b.id] === v) delete S.tt[b.id]; else S.tt[b.id] = v; luu(); $$('[data-tt]', el).forEach(x => x.setAttribute('aria-pressed', S.tt[b.id] === +x.dataset.tt)); });
}

// ---------- thi thử
let hen = null;
const cacY = d => d.c.flatMap((c, i) => c.p.map((p, j) => ({ p, k: `${i}-${j}` })));
const diemY = (s, k, p) => s.b?.[k] ? s.b[k].reduce((t, x, m) => t + (x ? p.bm[m][0] : 0), 0) : s.ch?.[k] || 0;
const daCham = (d, s) => cacY(d).filter(({ k }) => s.b?.[k] || s.ch).length;
const tong = d => { const s = S.de[d.id]; return cacY(d).reduce((t, { p, k }) => t + diemY(s, k, p), 0); };
const tatdongho = () => { clearInterval(hen); hen = null; $('#dongho')?.remove(); top_.classList.remove('dangthi'); };
function trangde() {
  app.innerHTML = `<section class="band muc" style="min-height:70vh"><div><h1>Đề thi thử</h1><p style="margin-top:12px">Mỗi đề ${PHUT} phút, tự luận, thang 10, không dùng tài liệu, có bảng giá trị tới hạn kèm theo như đề thật. Bạn viết bài ra giấy như thi thật; nộp bài xong mới hiện lời giải và thang điểm từng bước để tự chấm.</p><div class="dsde">${dsDe()}</div></div></section>`;
}
const phuluc = d => { const o = r => r.map(x => `<td>${tex('$' + x + '$')}</td>`).join('');
  return `<section class="pp"><h3 style="margin-bottom:8px">Phụ lục: giá trị tới hạn</h3><p>${tex('$P(Z>z_\\alpha)=\\alpha$ với $Z\\sim N(0;1)$.')}</p>
  <div class="scroll"><table class="data"><tr><th>${tex('$\\alpha$')}</th>${o(['0{,}1', '0{,}05', '0{,}025', '0{,}02', '0{,}01', '0{,}005'])}</tr><tr><th>${tex('$z_\\alpha$')}</th>${o(['1{,}282', '1{,}645', '1{,}96', '2{,}054', '2{,}326', '2{,}576'])}</tr></table></div>
  ${d.phi.length ? `<p>${tex('Hàm phân phối chuẩn tắc $\\Phi(x)=P(Z<x)$.')}</p><div class="scroll"><table class="data"><tr><th>${tex('$x$')}</th>${o(d.phi.map(x => x[0]))}</tr><tr><th>${tex('$\\Phi(x)$')}</th>${o(d.phi.map(x => x[1]))}</tr></table></div>` : ''}
  ${d.t.length ? `<p>${tex('Phân phối Student, $k$ là số bậc tự do: $t_\\alpha^{(k)}$.')}</p><div class="scroll"><table class="data"><tr><th>${tex('$k\\backslash\\alpha$')}</th>${o(['0{,}05', '0{,}025', '0{,}01', '0{,}005'])}</tr>${d.t.map(r => `<tr><th>${r[0]}</th>${o(r.slice(1).map(x => x.toFixed(3).replace('.', '{,}')))}</tr>`).join('')}</table></div>` : ''}</section>`; };
function motde(id) {
  const d = DE.find(x => x.id === id); if (!d) return trangde();
  const s = S.de[id];
  if (!s) {
    app.innerHTML = `<section class="band oly" style="min-height:70vh"><div class="tothi cong" style="padding:clamp(20px,4vw,48px)"><h1>${d.ten}</h1><p style="margin-top:14px;font-size:18px">${d.kieu}. Thời gian ${PHUT} phút, thang điểm 10.</p>
      <ul><li>Chuẩn bị giấy nháp, bút và máy tính cầm tay.</li><li>Viết lời giải đầy đủ ra giấy: đặt tên biến cố hoặc gọi ẩn, viết công thức, thay số, kết luận bằng lời. Làm tròn đến 4 chữ số thập phân.</li><li>Trên màn hình chỉ có đề và bảng tra. Nộp bài xong mới có lời giải và thang điểm để tự chấm.</li><li>Đồng hồ vẫn chạy nếu bạn đóng trang. Hết giờ thì dừng bút, bài tự nộp.</li></ul>
      <div class="hang" style="margin-top:20px"><button class="chinh" id="batdau">Bắt đầu tính giờ</button><a class="nut" href="#thi-thu">Chọn đề khác</a></div></div></section>`;
    $('#batdau').onclick = () => { S.de[id] = { bd: Date.now() }; luu(); motde(id); scrollTo(0, 0); }; return;
  }
  const xg = !!s.nop, cu = p => p.a.map(a => `${a.l ? tex(a.l) + (/\?$/.test(a.l) ? ' ' : ': ') : ''}${tex(dapso(a))}`).join('; ');
  const dau = xg ? `<div class="ketqua"><div class="diem" id="diem"></div><div><h1>${d.ten}</h1><p style="margin-top:10px">Làm trong ${Math.max(1, Math.round((s.nop - s.bd) / 6e4))} phút. So bài trên giấy với lời giải, tích những bước bạn đã viết đúng. Sai số nhỏ do làm tròn vẫn tính là đúng.</p><p id="dacham" class="ui" role="status"></p><div class="hang"><button id="lamlai">Làm lại đề này</button><a class="nut" href="#thi-thu">Chọn đề khác</a></div><div id="hoi" role="status" style="margin-top:8px"></div></div></div>`
    : `<div class="dauthi"><h1>${d.ten}</h1><p style="margin-top:8px">Xác suất thống kê MI2020. Bài thi tự luận, thời gian ${PHUT} phút. Các kết quả gần đúng làm tròn đến 4 chữ số thập phân.</p></div>`;
  const cham = (p, k) => `<p class="dapso"><b>Đáp số.</b> ${cu(p)}</p><details open><summary>Lời giải</summary><div class="giai">${tex(p.s)}</div></details>
    <fieldset class="barem" data-k="${k}"><legend>Chấm ý này <b class="diem"></b></legend>${p.bm.map(([x, t], m) => `<label><input type="checkbox" data-m="${m}" ${s.b?.[k]?.[m] ? 'checked' : ''}><span>${tex(t)}</span><i>${so(x, 2)}</i></label>`).join('')}<div class="hang"><button type="button" data-ca="1">Đúng cả ý</button><button type="button" data-ca="0">Không có điểm</button></div></fieldset>`;
  app.innerHTML = `<div class="band"><div class="tothi">${dau}${d.c.map((c, i) => `<section class="bt" id="cau-${i + 1}"><header><h2>Câu ${i + 1}</h2><span class="ui">${so(c.p.reduce((t, p) => t + p.d, 0), 2)} điểm</span></header><div class="de">${tex(c.q)}</div>
    ${c.p.map((p, m) => `<div class="y"><div class="cauhoi"><b>${chu(m)})</b> ${tex(p.q)} <span class="ui" style="font-size:14px;color:var(--nhat)">(${so(p.d, 2)} điểm)</span></div>${xg ? cham(p, `${i}-${m}`) : ''}</div>`).join('')}</section>`).join('')}
    ${phuluc(d)}${xg ? '<p class="ui" style="font-size:14px;color:var(--nhat)">Thang điểm do trang này tự chia để bạn luyện trình bày, không phải đáp án chính thức của trường.</p>' : '<div class="hang"><button class="chinh" id="nop2">Nộp bài</button><span id="hoi2" class="ui" role="status"></span></div>'}</div></div>`;
  if (xg) {
    const ys = cacY(d), hien = () => {
      const n = daCham(d, s); $('#diem').textContent = n ? so(tong(d), 2) : '?';
      $('#dacham').textContent = n < ys.length ? `Đã chấm ${n}/${ys.length} ý.` : 'Đã chấm xong.';
      ys.forEach(({ p, k }) => { $(`.barem[data-k="${k}"] .diem`).textContent = s.b?.[k] || s.ch ? `${so(diemY(s, k, p), 2)}/${so(p.d, 2)}` : ''; });
    };
    $$('.barem').forEach(f => {
      const o = $$('input', f), ghi = () => { (s.b ||= {})[f.dataset.k] = o.map(x => x.checked); luu(); hien(); };
      o.forEach(x => x.onchange = ghi);
      $$('[data-ca]', f).forEach(b => b.onclick = () => { o.forEach(x => x.checked = b.dataset.ca === '1'); ghi(); });
    });
    hien();
    $('#lamlai').onclick = () => { $('#hoi').innerHTML = '<div class="hang"><span>Điểm đã chấm của đề này sẽ bị xoá.</span><button id="xoa">Xoá và làm lại</button></div>'; $('#xoa').onclick = () => { delete S.de[id]; luu(); motde(id); scrollTo(0, 0); }; };
    return;
  }
  const nop = () => { tatdongho(); s.nop = Math.min(Date.now(), s.bd + PHUT * 6e4); luu(); motde(id); scrollTo(0, 0); };
  tatdongho(); top_.classList.add('dangthi');
  top_.insertAdjacentHTML('beforeend', '<div id="dongho"><span role="timer" aria-label="Thời gian còn lại"></span><button type="button">Nộp bài</button></div>');
  const hoi = () => { const h = $('#hoi2'); h.innerHTML = 'Nộp bài là dừng tính giờ và mở lời giải. <button type="button" class="chinh" id="chac">Nộp luôn</button>'; $('#chac').onclick = nop; h.scrollIntoView({ block: 'center' }); $('#chac').focus(); };
  $('#dongho button').onclick = hoi; $('#nop2').onclick = hoi;
  const nhip = () => { const c = s.bd + PHUT * 6e4 - Date.now(); if (c <= 0) return nop(); const g = Math.ceil(c / 1000), h = $('#dongho'); $('span', h).textContent = `${String(g / 60 | 0).padStart(2, '0')}:${String(g % 60).padStart(2, '0')}`; h.classList.toggle('gap', c < 6e5); };
  nhip(); if (!s.nop) hen = setInterval(nhip, 500);
}

// ---------- công thức
const CT = [
  ['Xác suất', [['Cộng', '$P(A+B)=P(A)+P(B)-P(AB)$'], ['Có điều kiện', '$P(A|B)=\\dfrac{P(AB)}{P(B)}$'], ['Độc lập', '$P(AB)=P(A)P(B)$'], ['Bernoulli', '$P_n(k)=C_n^kp^k(1-p)^{n-k}$'], ['Đầy đủ', '$P(A)=\\sum P(H_i)P(A|H_i)$'], ['Bayes', '$P(H_k|A)=\\dfrac{P(H_k)P(A|H_k)}{P(A)}$']]],
  ['Biến ngẫu nhiên', [['Kỳ vọng', '$E(X)=\\sum x_ip_i$ hoặc $\\int xf(x)dx$'], ['Phương sai', '$V(X)=E(X^2)-[E(X)]^2$'], ['Tuyến tính', '$E(aX+b)=aE(X)+b,\\ V(aX+b)=a^2V(X)$'], ['Hiệp phương sai', '$\\mathrm{cov}(X,Y)=E(XY)-E(X)E(Y)$'], ['Tương quan', '$\\rho=\\dfrac{\\mathrm{cov}(X,Y)}{\\sigma_X\\sigma_Y}$'], ['Tổng', '$V(aX+bY)=a^2V(X)+b^2V(Y)+2ab\\,\\mathrm{cov}(X,Y)$'], ['Có điều kiện', '$f(y|x)=\\dfrac{f(x,y)}{f_X(x)}$'], ['Giới hạn trung tâm', '$\\bar X\\approx N\\big(\\mu;\\frac{\\sigma^2}n\\big)$ khi $n\\ge30$']]],
  ['Khoảng tin cậy', [['Kỳ vọng, đối xứng', '$\\bar x\\pm z_{\\alpha/2}\\dfrac s{\\sqrt n}$ ($n<30$: thay $z$ bằng $t^{(n-1)}$)'], ['Kỳ vọng, một phía', '$\\mu\\le\\bar x+z_\\alpha\\dfrac s{\\sqrt n}$; $\\ \\mu\\ge\\bar x-z_\\alpha\\dfrac s{\\sqrt n}$'], ['Tỷ lệ, đối xứng', '$f\\pm z_{\\alpha/2}\\sqrt{\\dfrac{f(1-f)}n}$'], ['Cỡ mẫu cho kỳ vọng', '$n\\ge\\Big(\\dfrac{z_{\\alpha/2}s}{\\varepsilon}\\Big)^2$'], ['Cỡ mẫu cho tỷ lệ', '$n\\ge\\dfrac{z_{\\alpha/2}^2f(1-f)}{\\varepsilon^2}$, chưa biết $f$: $\\dfrac{z_{\\alpha/2}^2}{4\\varepsilon^2}$']]],
  ['Kiểm định', [['Một kỳ vọng', '$Z=\\dfrac{\\bar x-\\mu_0}s\\sqrt n$ ($n<30$: $T$, $n-1$ bậc tự do)'], ['Một tỷ lệ', '$Z=\\dfrac{f-p_0}{\\sqrt{p_0(1-p_0)}}\\sqrt n$'], ['Hai kỳ vọng, mẫu lớn', '$Z=\\dfrac{\\bar x_1-\\bar x_2}{\\sqrt{s_1^2/n_1+s_2^2/n_2}}$'], ['Hai kỳ vọng, mẫu nhỏ', '$T=\\dfrac{\\bar x_1-\\bar x_2}{s_p\\sqrt{1/n_1+1/n_2}},\\ s_p^2=\\dfrac{(n_1-1)s_1^2+(n_2-1)s_2^2}{n_1+n_2-2}$'], ['Hai tỷ lệ', '$Z=\\dfrac{f_1-f_2}{\\sqrt{\\bar f(1-\\bar f)(1/n_1+1/n_2)}},\\ \\bar f=\\dfrac{m_1+m_2}{n_1+n_2}$'], ['Miền bác bỏ', '$H_1:>\\ $ thì $(z_\\alpha;+\\infty)$; $\\ H_1:<\\ $ thì $(-\\infty;-z_\\alpha)$; $\\ H_1:\\ne\\ $ thì $|Z|>z_{\\alpha/2}$']]]];
const PP = [['Nhị thức $B(n;p)$', '$C_n^kp^k(1-p)^{n-k}$', '$np$', '$np(1-p)$', '$(n+1)p-1\\le k_0\\le(n+1)p$'], ['Poisson $P(\\lambda)$', '$e^{-\\lambda}\\dfrac{\\lambda^k}{k!}$', '$\\lambda$', '$\\lambda$', '$\\lambda-1\\le k_0\\le\\lambda$'], ['Đều $U[a;b]$', '$\\dfrac1{b-a}$', '$\\dfrac{a+b}2$', '$\\dfrac{(b-a)^2}{12}$', 'Mọi điểm'], ['Mũ $E(\\lambda)$', '$\\lambda e^{-\\lambda x}$', '$\\dfrac1\\lambda$', '$\\dfrac1{\\lambda^2}$', '0'], ['Chuẩn $N(\\mu;\\sigma^2)$', '$\\dfrac1{\\sigma\\sqrt{2\\pi}}e^{-\\frac{(x-\\mu)^2}{2\\sigma^2}}$', '$\\mu$', '$\\sigma^2$', '$\\mu$']];
function congthuc() {
  app.innerHTML = `<div class="band"><div><h1>Công thức</h1><p style="margin-top:12px">${tex('Quy ước: $\\Phi(x)=P(Z<x)$ và $z_\\alpha$ thoả mãn $P(Z>z_\\alpha)=\\alpha$, nên $z_{0{,}025}=1{,}96$.')}</p>
  <h2 style="margin-top:28px">Các phân phối thường gặp</h2><table class="bang stack"><thead><tr><th>Phân phối</th><th>Xác suất hoặc mật độ</th><th>Kỳ vọng</th><th>Phương sai</th><th>Mốt</th></tr></thead><tbody>${PP.map(r => `<tr>${r.map((c, i) => i ? `<td data-l="${['', 'Xác suất hoặc mật độ', 'Kỳ vọng', 'Phương sai', 'Mốt'][i]}">${tex(c)}</td>` : `<th>${tex(c)}</th>`).join('')}</tr>`).join('')}</tbody></table>
  ${CT.map(([t, r]) => `<h2 style="margin-top:36px">${t}</h2><table class="bang stack"><tbody>${r.map(([a, b]) => `<tr><th style="width:230px">${a}</th><td class="scroll">${tex(b)}</td></tr>`).join('')}</tbody></table>`).join('')}</div></div>`;
}

// ---------- tra bảng
function trabang() {
  const o = (id, l, v) => `<label for="${id}"><span>${tex(l)}</span><input id="${id}" value="${v}" autocomplete="off"></label>`;
  app.innerHTML = `<div class="band"><div><h1>Tra bảng và tính nhanh</h1><p style="margin:12px 0 28px">Dùng để kiểm tra lại kết quả khi luyện tập. Phòng thi chỉ có bảng in kèm đề và máy tính cầm tay.</p><div class="luoi">
  <section><h2>Phân phối chuẩn</h2><div class="nhap" style="margin-top:12px">${o('b-x', '$x$', '1,96')}${o('b-al', '$\\alpha$', '0,05')}</div><div class="ra" id="r1"></div></section>
  <section><h2>Phân phối Student</h2><div class="nhap" style="margin-top:12px">${o('b-k', 'Bậc tự do', '15')}${o('b-ta', '$\\alpha$', '0,025')}</div><div class="ra" id="r2"></div></section>
  <section><h2>Nhị thức</h2><div class="nhap" style="margin-top:12px">${o('b-n', '$n$', '10')}${o('b-p', '$p$', '0,3')}${o('b-kk', '$k$', '4')}</div><div class="ra" id="r3"></div></section>
  <section><h2>Poisson</h2><div class="nhap" style="margin-top:12px">${o('b-l', '$\\lambda$', '3')}${o('b-pk', '$k$', '2')}</div><div class="ra" id="r4"></div></section>
  <section style="grid-column:1/-1"><h2>Đặc trưng mẫu, khoảng tin cậy, kiểm định</h2><p style="margin-top:8px">Mỗi số cách nhau bằng dấu chấm phẩy hoặc dấu cách. Bảng theo khoảng thì nhập giá trị giữa khoảng.</p>
    <div class="nhap"><label for="b-xs" style="flex:1 1 280px"><span>Giá trị</span><input id="b-xs" style="width:100%" value="41; 44; 47; 50; 53"></label><label for="b-ns" style="flex:1 1 280px"><span>Tần số</span><input id="b-ns" style="width:100%" value="6; 15; 24; 13; 5"></label></div>
    <div class="nhap">${o('b-g', 'Độ tin cậy (%)', '95')}${o('b-m', '$\\mu_0$', '46')}</div><div class="ra" id="r5"></div></section></div></div></div>`;
  const g = id => doc($('#' + id).value), v = (x, d) => so(x, d).replace(',', '{,}'), dat = (id, ok, s) => $('#' + id).innerHTML = ok ? tex(s) : 'Kiểm tra lại số đã nhập.';
  const tinh = () => {
    const x = g('b-x'), al = g('b-al'); dat('r1', isFinite(x) && al > 0 && al < 1, `$\\Phi(${v(x)})=${v(TK.Phi(x))}$<br>$z_{${v(al)}}=${v(TK.z(1 - al), 3)}$, $\\ z_{${v(al / 2)}}=${v(TK.z(1 - al / 2), 3)}$`);
    const k = g('b-k'), ta = g('b-ta'); dat('r2', Number.isInteger(k) && k > 0 && ta > 0 && ta < 1, `$t_{${v(ta)}}^{(${k})}=${v(TK.t(1 - ta, k), 3)}$`);
    const n = g('b-n'), p = g('b-p'), kk = g('b-kk'), ok = Number.isInteger(n) && n > 0 && n <= 5000 && p >= 0 && p <= 1 && Number.isInteger(kk) && kk >= 0 && kk <= n; let F = 0; if (ok) for (let i = 0; i <= kk; i++) F += TK.binom(i, n, p);
    dat('r3', ok, ok ? `$P(X=${kk})=${v(TK.binom(kk, n, p))}$<br>$P(X\\le${kk})=${v(F)}$` : '');
    const l = g('b-l'), pk = g('b-pk'), o4 = l > 0 && l <= 500 && Number.isInteger(pk) && pk >= 0 && pk < 2000; let G = 0; if (o4) for (let i = 0; i <= pk; i++) G += TK.pois(i, l);
    dat('r4', o4, o4 ? `$P(X=${pk})=${v(TK.pois(pk, l))}$<br>$P(X\\le${pk})=${v(G)}$` : '');
    const ds = id => $('#' + id).value.trim().split(/[;\s]+/).filter(Boolean).map(s => doc(s)), X = ds('b-xs'), N = ds('b-ns'), gt = g('b-g') / 100, m0 = g('b-m');
    const o5 = X.length > 1 && X.length === N.length && X.every(isFinite) && N.every(q => Number.isInteger(q) && q >= 0) && N.reduce((a, b) => a + b, 0) > 1 && gt > 0 && gt < 1;
    if (!o5) return dat('r5', false); const M = TK.mau(X, N), lon = M.n >= 30, c = lon ? TK.z(1 - (1 - gt) / 2) : TK.t(1 - (1 - gt) / 2, M.n - 1), ep = c * M.s / Math.sqrt(M.n);
    dat('r5', true, `$n=${M.n}$, $\\ \\bar x=${v(M.m)}$, $\\ s^2=${v(M.s2)}$, $\\ s=${v(M.s)}$<br>Khoảng tin cậy đối xứng $${v(gt * 100)}\\%$: $(${v(M.m - ep)};\\ ${v(M.m + ep)})$, dùng ${lon ? '$z$' : `$t$ với $${M.n - 1}$ bậc tự do`} $=${v(c, 3)}$${isFinite(m0) ? `<br>Giá trị quan sát khi kiểm định $\\mu_0=${v(m0)}$: $\\ ${v((M.m - m0) / M.s * Math.sqrt(M.n))}$` : ''}`);
  };
  $$('input', app).forEach(i => i.oninput = tinh); tinh();
}

// ---------- nền sáng, nền tối
const nutMau = $('#mau'), goc = document.documentElement;
const tenMau = () => { nutMau.textContent = goc.dataset.mau === 'sang' ? 'Nền tối' : 'Nền sáng'; };
nutMau.onclick = () => { goc.dataset.mau = goc.dataset.mau === 'sang' ? 'toi' : 'sang'; try { localStorage.setItem('xstk.mau', goc.dataset.mau); } catch {} tenMau(); };
tenMau();

// ---------- định tuyến
function di(dau) {
  tatdongho(); const h = location.hash.slice(1) || 'trang-chu';
  if (/^cau-/.test(h)) return;
  const muc = /^d\d/.test(h) || h === 'dang-bai' ? 'dang-bai' : /^de-|^thi-thu/.test(h) ? 'thi-thu' : h;
  $$('#top nav a').forEach(a => a.hash === '#' + muc ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  scrollTo(0, 0);
  if (/^d\d\d/.test(h)) motdang(h); else if (/^de-\d+$/.test(h)) motde(h); else ({ 'dang-bai': trangdang, 'thi-thu': trangde, 'cong-thuc': congthuc, 'tra-bang': trabang }[h] || trangchu)();
  if (dau !== true) app.focus({ preventScroll: true });
}
if (!window.katex || !window.DANG || !window.DE || typeof TK === 'undefined') {
  app.innerHTML = '<section class="band"><div><h1>Chưa tải được bài tập</h1><p style="margin:12px 0 18px">Một phần dữ liệu bị rớt khi tải, thường do mạng chập chờn. Tiến độ học của bạn vẫn còn nguyên.</p><button type="button" class="chinh" id="tailai">Tải lại trang</button></div></section>';
  $('#tailai').onclick = () => location.reload();
} else {
addEventListener('hashchange', di);
const hot = window.claude?.hot; hot?.snapshot?.(() => S);
const mo = d => { if (d?.tt) S = Object.assign(S, d); di(true); };
hot?.ready ? hot.ready(mo) : mo(hot?.data);
}
}
