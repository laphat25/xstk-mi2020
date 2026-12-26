"""Sinh data/dang.js và data/de.js từ các file soạn bài. Chạy: python3 nguon/build.py"""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib, ch1, ch2, ch3, ch4, ch5, dethi
goc = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def mt(m): return re.sub(r'(?<![\d,{])(\d+),(\d+)(?![\d,}])', r'\1{,}\2', m.group(0))
def chuan(o):
    if isinstance(o, str):
        assert '[[' not in o, o[:200]
        return re.sub(r'\$\$.+?\$\$|\$.+?\$', mt, o, flags=re.S)
    if isinstance(o, list): return [chuan(x) for x in o]
    if isinstance(o, tuple): return [chuan(x) for x in o]
    if isinstance(o, dict): return {k: chuan(x) for k, x in o.items()}
    return o
assert not lib.LOI, lib.LOI
for m in (ch1, ch2, ch3, ch4, ch5):
    for d in m.D:
        for x in d['b']:
            for p in x['p']: p.pop('bm', None)
D = chuan([d for m in (ch1, ch2, ch3, ch4, ch5) for d in m.D]); E = chuan(dethi.DE)
def ghi(ten, bien, ds):
    with open(f'{goc}/data/{ten}', 'w') as f:
        f.write(f'window.{bien}=[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in ds) + '\n];\n')
ghi('dang.js', 'DANG', D); ghi('de.js', 'DE', E)
sb = sum(len(d['b']) for d in D); sy = sum(len(b['p']) for d in D for b in d['b']); se = sum(len(c['p']) for d in E for c in d['c'])
print(f'{len(D)} dạng, {sb} bài, {sy} ý; {len(E)} đề, {sum(len(d["c"]) for d in E)} câu, {se} ý; {lib.SO_CHK[0]} lần đối chiếu độc lập, 0 lệch')
