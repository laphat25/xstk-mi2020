"""Khung soạn bài. Trong chuỗi S(r'...'), [[bieu_thuc]] được tính rồi in kiểu Việt (dấu phẩy, tối đa 4 số lẻ);
[[bieu_thuc;2]] để chọn số chữ số lẻ. Mọi đáp số có thể kèm chk = giá trị tính bằng cách khác để đối chiếu."""
import re, sys, math
from fractions import Fraction as F
from scipy import stats, integrate

LOI = []      # các đáp số lệch với cách tính độc lập
SO_CHK = [0]  # số đáp số đã đối chiếu

def v(x, d=4):
    if isinstance(x, str): return x
    if isinstance(x, bool): return str(x)
    if isinstance(x, int): return str(x)
    if isinstance(x, F) and x.denominator == 1: return str(x.numerator)
    x = float(x)
    s = f"{x:.{d}f}"
    if '.' in s: s = s.rstrip('0').rstrip('.')
    if s in ('-0', ''): s = '0'
    return s.replace('.', '{,}')

def fr(x):
    x = F(x)
    if x.denominator == 1: return str(x.numerator)
    sg = '-' if x < 0 else ''
    return rf"{sg}\dfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"

def S(t, **kw):
    fm = sys._getframe(1)
    env = {**fm.f_globals, **fm.f_locals, **kw}
    def rep(m):
        e, d = m.group(1), 4
        k = re.match(r'^(.*);(\d)$', e, re.S)
        if k: e, d = k.group(1), int(k.group(2))
        return v(eval(e, env), d)
    t = re.sub(r'\[\[(.+?)\]\]', rep, t, flags=re.S)
    # dấu phẩy thập phân cho số viết tay: 0.95 -> 0{,}95 (chỉ trong $...$)
    def mt(m): return re.sub(r'(?<=\d)\.(?=\d)', '{,}', m.group(0))
    t = re.sub(r'\$\$.+?\$\$|\$.+?\$', mt, t, flags=re.S)
    return t.strip('\n')

def N(val, label='', tol=None, chk=None, unit=''):
    val = float(val)
    if chk is not None:
        SO_CHK[0] += 1
        c = float(chk)
        if abs(c - val) > max(1e-6, 2e-4 * abs(val)):
            LOI.append((label, val, c))
    if tol is None:
        tol = max(0.0011, 0.004 * abs(val))
        if abs(val) < 0.05: tol = 0.0006
    return {'k': 'n', 'v': round(val, 6), 'l': label, 't': round(tol, 6), 'u': unit}

def Z(val, label='', chk=None, tol=0, unit=''):
    """đáp số nguyên"""
    return N(int(val), label, tol=tol + 1e-9, chk=chk, unit=unit)

def C(opts, i, label='Kết luận'):
    return {'k': 'c', 'o': opts, 'v': i, 'l': label}

def pt(q, sol, *ans, d=1.0, bm=None):
    """bm: thang điểm [(điểm, việc)], chỉ dùng cho đề thi"""
    return {'q': q, 's': sol, 'a': list(ans), 'd': d, 'bm': bm}

def bai(q, *parts, lv=1, t=''):
    """lv: 1 cơ bản, 2 sát đề thi, 3 khó"""
    return {'q': q, 'p': list(parts), 'lv': lv, 't': t}

def dang(id, ten, chuong, dau, pp, sai, bais, de=''):
    for i, b in enumerate(bais, 1): b['id'] = f'{id}-{i}'
    return {'id': id, 'ten': ten, 'ch': chuong, 'dau': dau, 'pp': pp, 'sai': sai, 'b': bais, 'de': de}

def tbl(h, r):
    """bảng số liệu hai dòng"""
    a, b = h; c, d = r
    f = lambda x: x if isinstance(x, str) else '$' + v(x) + '$'
    return ('<div class="scroll"><table class="data"><tr><th>' + a + '</th>' + ''.join(f'<td>{f(x)}</td>' for x in b) +
            '</tr><tr><th>' + c + '</th>' + ''.join(f'<td>{f(x)}</td>' for x in d) + '</tr></table></div>')

def grid(cor, cols, rows):
    """bảng hai chiều: rows = [(nhãn, [ô...])]"""
    f = lambda x: x if isinstance(x, str) else '$' + v(x) + '$'
    return ('<div class="scroll"><table class="data"><tr><th>' + cor + '</th>' + ''.join(f'<th>{f(c)}</th>' for c in cols) + '</tr>' +
            ''.join(f'<tr><th>{f(l)}</th>' + ''.join(f'<td>{f(x)}</td>' for x in r) + '</tr>' for l, r in rows) + '</table></div>')

C_ = math.comb
e = math.e
exp = math.exp
sqrt = math.sqrt
Phi = stats.norm.cdf

ZT = {0.10: 1.282, 0.05: 1.645, 0.025: 1.96, 0.02: 2.054, 0.01: 2.326, 0.005: 2.576}
def z(a): return ZT[round(a, 4)]
def t_(a, k): return round(float(stats.t.ppf(1 - a, k)), 3)
def quad(f, a, b): return integrate.quad(f, a, b)[0]
def dq(f, xa, xb, ya, yb):
    """tích phân kép f(x,y): x từ xa..xb, y từ ya(x)..yb(x)"""
    return integrate.dblquad(lambda y, x: f(x, y), xa, xb, ya, yb)[0]
