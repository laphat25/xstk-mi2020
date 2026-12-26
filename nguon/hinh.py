def mach(nhanh, dau=(), l='M', r='N'):
    """Sơ đồ mạch: dau = các khối nối tiếp đứng trước, nhanh = các nhánh song song (mỗi nhánh là các khối nối tiếp)."""
    bw, bh, gx, gy = 46, 30, 26, 50
    mx = max(len(b) for b in nhanh) if nhanh else 0
    H = max(1, len(nhanh))*gy + 16; cy = H/2
    x = 30; o = [f'<text x="10" y="{cy+5}" text-anchor="middle">{l}</text>']
    ln = lambda *p: o.append('<polyline points="' + ' '.join(f'{a:g},{b:g}' for a, b in p) + '"/>')
    def box(x, y, t): o.append(f'<rect x="{x:g}" y="{y-bh/2:g}" width="{bw}" height="{bh}" rx="2"/><text x="{x+bw/2:g}" y="{y+5:g}" text-anchor="middle">{t}</text>')
    ln((20, cy), (x+10, cy)); x += 10
    for t in dau:
        box(x, cy, t); ln((x+bw, cy), (x+bw+gx, cy)); x += bw+gx
    if nhanh:
        W = mx*bw+(mx+1)*gx; x2 = x+W
        for i, b in enumerate(nhanh):
            y = cy+(i-(len(nhanh)-1)/2)*gy; w = len(b)*bw+(len(b)-1)*gx; s = x+(W-w)/2
            ln((x, cy), (x, y), (s, y))
            for j, t in enumerate(b):
                box(s, y, t)
                if j < len(b)-1: ln((s+bw, y), (s+bw+gx, y))
                s += bw+gx
            ln((s-gx, y), (x2, y), (x2, cy))
        x = x2
    ln((x, cy), (x+20, cy)); o.append(f'<text x="{x+30:g}" y="{cy+5}" text-anchor="middle">{r}</text>')
    return f'<svg class="mach" viewBox="0 0 {x+42:g} {H:g}" style="max-width:{x+42:g}px" role="img" aria-label="Sơ đồ hệ thống">{"".join(o)}</svg>'
