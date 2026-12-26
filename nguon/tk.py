"""Các khối lời giải thống kê dùng chung cho kho bài và đề thi."""
from lib import *

def bm4(d, a, b, c, e):
    """bốn bước mỗi bước 1/4 số điểm; ý 0,5 điểm thì gộp đôi"""
    if d == 1: return [(.25, a), (.25, b), (.25, c), (.25, e)]
    if d == .5: return [(.25, a + '; ' + b[0].lower() + b[1:]), (.25, c + '; ' + e[0].lower() + e[1:])]
    raise ValueError(d)
def _bm_ktc(d, dt, tl=False):
    return bm4(d, 'Tỷ lệ mẫu đúng, có kiểm tra điều kiện xấp xỉ chuẩn' if tl else ('Tính đúng trung bình mẫu và độ lệch chuẩn mẫu' if dt else 'Gọi tham số, tóm tắt đúng số liệu mẫu'),
               'Chọn đúng phân phối (nêu lý do) và giá trị tới hạn', 'Viết đúng công thức, tính đúng sai số', 'Khoảng tin cậy đúng, kết luận bằng lời có đơn vị' if not tl else 'Khoảng tin cậy đúng, kết luận bằng lời')
def _bm_n(d, them):
    return bm4(d, 'Giá trị tới hạn đúng', 'Lập đúng bất phương trình cho sai số', 'Thay số, tính đúng vế phải', 'Làm tròn lên' + (', trừ đi số đã khảo sát' if them else ', kết luận cỡ mẫu'))
def _bm_kd(d):
    return bm4(d, 'Gọi tham số, nêu đúng cặp giả thuyết $H_0,H_1$', 'Nêu tiêu chuẩn kiểm định, điều kiện dùng và tính đúng giá trị quan sát', 'Giá trị tới hạn và miền bác bỏ đúng', 'So sánh, kết luận về $H_0$ và trả lời câu hỏi bằng lời')

class Mau:
    """Mẫu số liệu. x: giá trị hoặc (a,b) khoảng; n: tần số."""
    def __init__(s, x, n, dv, ten='giá trị trung bình', lk=None):
        s.khoang = isinstance(x[0], tuple)
        s.x0, s.x = x, [(a+b)/2 for a, b in x] if s.khoang else x
        s.f, s.dv, s.ten = n, dv, ten
        s.n = sum(n)
        s.S1 = sum(a*b for a, b in zip(s.x, n)); s.S2 = sum(a*a*b for a, b in zip(s.x, n))
        s.m = s.S1/s.n; s.s2 = (s.S2 - s.n*s.m**2)/(s.n-1); s.s = sqrt(s.s2)
        # đối chiếu với numpy
        import numpy as np
        arr = np.repeat(np.array(s.x, float), n)
        assert abs(arr.mean()-s.m) < 1e-9 and abs(arr.std(ddof=1)-s.s) < 1e-9
    def bang(s, a, b):
        L = len(s.x0)
        h = [f'[{v(p[0])}; {v(p[1])}{"]" if i==L-1 else ")"}'.replace('{,}', ',') for i, p in enumerate(s.x0)] if s.khoang else s.x0
        return tbl((a, h), (b, s.f))
    def dt(s):
        t = ''
        if s.khoang:
            t = 'Lấy giá trị giữa mỗi khoảng làm đại diện: $' + ';\\ '.join(v(a) for a in s.x) + '$.\n'
        return t + S(r'''<p>Các đặc trưng mẫu:</p>
$$n=[[s.n]],\qquad \bar x=\frac{1}{n}\sum n_ix_i=\frac{[[s.S1]]}{[[s.n]]}=[[s.m]],$$
$$s^2=\frac{1}{n-1}\Big(\sum n_ix_i^2-n\bar x^2\Big)=\frac{[[s.S2]]-[[s.n]]\cdot[[s.m]]^2}{[[s.n-1]]}\approx[[s.s2]],\qquad s\approx[[s.s]].$$''')

def _cv(n, a, chuan):
    """giá trị tới hạn phía phải mức a; trả (giá trị, ký hiệu, giải thích)"""
    if n >= 30:
        return z(a), S(r'z_{[[a]]}'), S(r'Vì $n=[[n]]\ge 30$ và chưa biết $\sigma$, ta dùng phân phối chuẩn tắc.')
    return t_(a, n-1), S(r't_{[[a]]}^{([[n-1]])}'), S(r'Vì $n=[[n]]<30$, tổng thể có phân phối chuẩn và chưa biết $\sigma$, ta dùng phân phối Student với $n-1=[[n-1]]$ bậc tự do.')

def ktc_mean(n, m, s, g, dv, doi_tuong, d=1.0, q=None, dau='', sigma=None, dang2='hai'):
    """khoảng tin cậy kỳ vọng. dang2: hai | tren (tối đa) | duoi (tối thiểu)"""
    a = round(1-g, 4); G = v(g*100)
    aa = a/2 if dang2 == 'hai' else a
    if sigma: c, kh, gt, ss, sk = z(aa), S(r'z_{[[aa]]}'), S(r'Vì tổng thể có phân phối chuẩn và đã biết $\sigma=[[sigma]]$, ta dùng phân phối chuẩn tắc.'), sigma, r'\sigma'
    else: (c, kh, gt), ss, sk = _cv(n, aa, True), s, 's'
    ep = c*ss/sqrt(n)
    T = dau + S(r'<p>Gọi $\mu$ là [[doi_tuong]]. [[gt]] Độ tin cậy $[[G]]\%$ nên $\alpha=[[a]]$, ')
    if dang2 == 'hai':
        T += S(r'giá trị tới hạn $[[kh]]=[[c]]$.</p>$$\varepsilon=[[kh]]\cdot\frac{[[sk]]}{\sqrt n}=[[c]]\cdot\frac{[[ss]]}{\sqrt{[[n]]}}\approx[[ep]].$$<p>Khoảng tin cậy đối xứng:</p>$$(\bar x-\varepsilon;\ \bar x+\varepsilon)=([[m-ep]];\ [[m+ep]])\ \text{([[dv]])}.$$')
        A = [N(m-ep, 'Cận dưới', tol=max(.003*ep, .0015)+abs(ep)*.01), N(m+ep, 'Cận trên', tol=max(.003*ep, .0015)+abs(ep)*.01)]
        Q = q or S(r'Tìm khoảng tin cậy đối xứng $[[G]]\%$ cho [[doi_tuong]].')
    elif dang2 == 'tren':
        T += S(r'khoảng tin cậy một phía nên dùng $[[kh]]=[[c]]$ (không chia đôi $\alpha$).</p>$$\mu\le\bar x+[[kh]]\cdot\frac{[[sk]]}{\sqrt n}=[[m]]+[[c]]\cdot\frac{[[ss]]}{\sqrt{[[n]]}}\approx[[m+ep]]\ \text{([[dv]])}.$$')
        A = [N(m+ep, 'Giá trị tối đa', tol=abs(ep)*.01+.0015)]
        Q = q or S(r'Với độ tin cậy $[[G]]\%$, [[doi_tuong]] tối đa là bao nhiêu?')
    else:
        T += S(r'khoảng tin cậy một phía nên dùng $[[kh]]=[[c]]$ (không chia đôi $\alpha$).</p>$$\mu\ge\bar x-[[kh]]\cdot\frac{[[sk]]}{\sqrt n}=[[m]]-[[c]]\cdot\frac{[[ss]]}{\sqrt{[[n]]}}\approx[[m-ep]]\ \text{([[dv]])}.$$')
        A = [N(m-ep, 'Giá trị tối thiểu', tol=abs(ep)*.01+.0015)]
        Q = q or S(r'Với độ tin cậy $[[G]]\%$, [[doi_tuong]] tối thiểu là bao nhiêu?')
    return pt(Q, T, *A, d=d, bm=_bm_ktc(d, bool(dau)) if d in (1,.5) else None)

def ktc_prop(n, k, g, doi_tuong, d=1.0, q=None, dang2='hai', dau=''):
    f = k/n; a = round(1-g, 4); G = v(g*100); aa = a/2 if dang2 == 'hai' else a
    c = z(aa); se = sqrt(f*(1-f)/n); ep = c*se
    assert n*f >= 5 and n*(1-f) >= 5
    T = dau + S(r'<p>Gọi $p$ là [[doi_tuong]]. Tỷ lệ mẫu $f=\dfrac{[[k]]}{[[n]]}=[[f]]$. Điều kiện $nf=[[k]]\ge5$, $n(1-f)=[[n-k]]\ge5$ thoả mãn nên dùng xấp xỉ chuẩn. ')
    ct = r'\sqrt{\frac{f(1-f)}{n}}'; so = S(r'\sqrt{\frac{[[f]]\cdot[[1-f]]}{[[n]]}}')
    if dang2 == 'hai':
        T += S(r'Độ tin cậy $[[G]]\%$ nên $z_{[[aa]]}=[[c]]$.</p>$$\varepsilon=z_{\alpha/2}[[ct]]=[[c]]\cdot[[so]]\approx[[ep]].$$$$(f-\varepsilon;\ f+\varepsilon)=([[f-ep]];\ [[f+ep]]).$$')
        A = [N(f-ep, 'Cận dưới', tol=.0012), N(f+ep, 'Cận trên', tol=.0012)]
        Q = q or S(r'Tìm khoảng tin cậy đối xứng $[[G]]\%$ cho [[doi_tuong]].')
    elif dang2 == 'tren':
        T += S(r'Cần giá trị tối đa nên dùng khoảng một phía, $z_{[[aa]]}=[[c]]$.</p>$$p\le f+z_{\alpha}[[ct]]=[[f]]+[[c]]\cdot[[so]]\approx[[f+ep]].$$')
        A = [N(f+ep, 'Tỷ lệ tối đa', tol=.0012)]
        Q = q or S(r'Với độ tin cậy $[[G]]\%$, [[doi_tuong]] tối đa là bao nhiêu?')
    else:
        T += S(r'Cần giá trị tối thiểu nên dùng khoảng một phía, $z_{[[aa]]}=[[c]]$.</p>$$p\ge f-z_{\alpha}[[ct]]=[[f]]-[[c]]\cdot[[so]]\approx[[f-ep]].$$')
        A = [N(f-ep, 'Tỷ lệ tối thiểu', tol=.0012)]
        Q = q or S(r'Với độ tin cậy $[[G]]\%$, [[doi_tuong]] tối thiểu là bao nhiêu?')
    return pt(Q, T, *A, d=d, bm=_bm_ktc(d, False, True) if d in (1,.5) else None)

def co_mau_mean(s, e0, g, dv, viec, d=1.0, q=None, sigma=False, them=0, dau='', e0txt=None):
    a = round(1-g, 4); c = z(a/2); G = v(g*100); r = (c*s/e0)**2; n = math.ceil(r)
    sk = r'\sigma' if sigma else 's'
    T = dau + S(r'<p>Độ tin cậy $[[G]]\%$ nên $z_{[[a/2]]}=[[c]]$. Yêu cầu sai số $\varepsilon=z_{\alpha/2}\dfrac{[[sk]]}{\sqrt n}\le[[e0]]$, suy ra</p>$$n\ge\Big(\frac{z_{\alpha/2}\,[[sk]]}{\varepsilon_0}\Big)^2=\Big(\frac{[[c]]\cdot[[s]]}{[[e0]]}\Big)^2\approx[[r;2]].$$<p>Làm tròn <b>lên</b>: $n_{\min}=[[n]]$.')
    A = [Z(n, 'Cỡ mẫu tối thiểu', tol=1 if not sigma else 0)]
    if them:
        T += S(r' Đã có $[[them]]$ quan sát nên cần thêm ít nhất $[[n]]-[[them]]=[[n-them]]$.')
        A = [Z(n-them, 'Số quan sát cần thêm', tol=1)]
    T += '</p>'
    return pt(q or S(r'Muốn sai số khi ước lượng [[viec]] không vượt quá $[[e0]]$ [[dv]] với độ tin cậy $[[G]]\%$ thì cần khảo sát tối thiểu bao nhiêu?'), T, *A, d=d, bm=_bm_n(d, them) if d in (1,.5) else None)

def co_mau_prop(n0, k, e0, g, viec, d=1.0, q=None, them=False, dau='', f=None):
    """f=None và n0=None: dùng f(1-f)<=1/4"""
    a = round(1-g, 4); c = z(a/2); G = v(g*100)
    if n0:
        f = k/n0; r = c*c*f*(1-f)/e0**2
        T = dau + S(r'<p>Dùng tỷ lệ mẫu đã có $f=\dfrac{[[k]]}{[[n0]]}=[[f]]$ và $z_{[[a/2]]}=[[c]]$. Từ $\varepsilon=z_{\alpha/2}\sqrt{\dfrac{f(1-f)}{n}}\le[[e0]]$ suy ra</p>$$n\ge\frac{z_{\alpha/2}^2\,f(1-f)}{\varepsilon_0^2}=\frac{[[c]]^2\cdot[[f]]\cdot[[1-f]]}{[[e0]]^2}\approx[[r;2]].$$')
    else:
        r = c*c/4/e0**2
        T = dau + S(r'<p>Chưa có thông tin về $p$ nên dùng đánh giá $f(1-f)\le\dfrac14$ (xấu nhất khi $f=0.5$), $z_{[[a/2]]}=[[c]]$:</p>$$n\ge\frac{z_{\alpha/2}^2}{4\varepsilon_0^2}=\frac{[[c]]^2}{4\cdot[[e0]]^2}\approx[[r;2]].$$')
    n = math.ceil(r - 1e-9)
    T += S(r'<p>Làm tròn lên: $n_{\min}=[[n]]$.')
    if them:
        T += S(r' Đã khảo sát $[[n0]]$ nên cần thêm $[[n]]-[[n0]]=[[n-n0]]$.')
        A = [Z(n-n0, 'Số cần khảo sát thêm', tol=1)]
    else: A = [Z(n, 'Cỡ mẫu tối thiểu', tol=1)]
    return pt(q or S(r'Muốn sai số khi ước lượng [[viec]] không quá $[[e0]]$ với độ tin cậy $[[G]]\%$ thì cần mẫu tối thiểu bao nhiêu?'), T+'</p>', *A, d=d, bm=_bm_n(d, them) if d in (1,.5) else None)

BB, KBB = 'Bác bỏ H₀', 'Chưa đủ cơ sở bác bỏ H₀'
def _mien(ph, c, kh):
    if ph == '>': return S(r'W_\alpha=([[c]];+\infty)')
    if ph == '<': return S(r'W_\alpha=(-\infty;-[[c]])')
    return S(r'W_\alpha=(-\infty;-[[c]])\cup([[c]];+\infty)')
SG = {'>': '>', '<': '<', '!=': r'\neq '}
PH = {'>': 'một phía (phải)', '<': 'một phía (trái)', '!=': 'hai phía'}
def ten_ph(ph): return PH[ph]
def _kl(q, ph, c): return q > c if ph == '>' else q < -c if ph == '<' else abs(q) > c

def _ket(qs, ph, c, khq, al, co, khong):
    bb = _kl(qs, ph, c); A = v(al*100)
    r = r'\in' if bb else r'\notin'
    t = S(r'<p>Vì $[[khq]]\approx[[qs]][[r]]\,W_\alpha$ nên ') + ('<b>bác bỏ $H_0$</b>, chấp nhận $H_1$. ' if bb else '<b>chưa đủ cơ sở bác bỏ $H_0$</b>. ')
    return t + S(r'Với mức ý nghĩa $[[A]]\%$, ') + (co if bb else khong) + '.</p>', C([BB, KBB], 0 if bb else 1)

def kd_mean(n, m, s, mu0, ph, al, mu, co, khong, d=1.0, q='', dau='', sigma=None):
    aa = al/2 if ph == '!=' else al
    if sigma: c, kh, gt, ss, sk = z(aa), S(r'z_{[[aa]]}'), S(r'Vì tổng thể có phân phối chuẩn và đã biết $\sigma=[[sigma]]$, ta dùng thống kê $Z$.'), sigma, r'\sigma'
    else: (c, kh, gt), ss, sk = _cv(n, aa, True), s, 's'
    K = 'Z' if (n >= 30 or sigma) else 'T'
    qs = (m-mu0)/ss*sqrt(n); sg = SG[ph]
    kl, a = _ket(qs, ph, c, K+r'_{qs}', al, co, khong)
    T = dau + S(r'<p>Gọi $\mu$ là [[mu]]. Kiểm định cặp giả thuyết $H_0:\mu=[[mu0]]$, $H_1:\mu[[sg]][[mu0]]$, [[ten_ph(ph)]]. [[gt]]</p>$$[[K]]_{qs}=\frac{\bar x-\mu_0}{[[sk]]}\sqrt n=\frac{[[m]]-[[mu0]]}{[[ss]]}\cdot\sqrt{[[n]]}\approx[[qs]].$$<p>Mức ý nghĩa $\alpha=[[al]]$, $[[kh]]=[[c]]$, miền bác bỏ $[[_mien(ph,c,kh)]]$.</p>') + kl
    return pt(q, T, N(qs, 'Giá trị quan sát', tol=max(.012, .01*abs(qs))), a, d=d, bm=_bm_kd(d))

def kd_prop(n, k, p0, ph, al, mu, co, khong, d=1.0, q='', dau=''):
    f = k/n; aa = al/2 if ph == '!=' else al; c = z(aa); sg = SG[ph]
    assert n*p0 >= 5 and n*(1-p0) >= 5
    qs = (f-p0)/sqrt(p0*(1-p0)/n)
    kl, a = _ket(qs, ph, c, 'Z_{qs}', al, co, khong)
    T = dau + S(r'<p>Gọi $p$ là [[mu]]; tỷ lệ mẫu $f=\dfrac{[[k]]}{[[n]]}=[[f]]$. Kiểm định $H_0:p=[[p0]]$, $H_1:p[[sg]][[p0]]$, [[ten_ph(ph)]]. Điều kiện $np_0=[[n*p0]]\ge5$, $n(1-p_0)=[[n*(1-p0)]]\ge5$ thoả mãn.</p>$$Z_{qs}=\frac{f-p_0}{\sqrt{p_0(1-p_0)}}\sqrt n=\frac{[[f]]-[[p0]]}{\sqrt{[[p0]]\cdot[[1-p0]]}}\cdot\sqrt{[[n]]}\approx[[qs]].$$<p>Mức ý nghĩa $\alpha=[[al]]$, $z_{[[aa]]}=[[c]]$, miền bác bỏ $[[_mien(ph,c,"")]]$.</p>') + kl
    return pt(q, T, N(qs, 'Giá trị quan sát', tol=max(.012, .01*abs(qs))), a, d=d, bm=_bm_kd(d))

def kd_2mean(n1, m1, s1, n2, m2, s2, ph, al, a1, a2, co, khong, d=1.0, q='', dau='', ps=False, sigma=False):
    """s1,s2 là độ lệch chuẩn; ps=True: đề cho phương sai (in s^2)"""
    aa = al/2 if ph == '!=' else al; sg = SG[ph]
    T = dau + S(r'<p>Gọi $\mu_1,\mu_2$ lần lượt là [[a1]] và [[a2]]. Kiểm định $H_0:\mu_1=\mu_2$, $H_1:\mu_1[[sg]]\mu_2$, [[ten_ph(ph)]].</p>')
    if sigma or (n1 >= 30 and n2 >= 30):
        c = z(aa); qs = (m1-m2)/sqrt(s1**2/n1+s2**2/n2); K = 'Z'
        kn = r'\sigma' if sigma else 's'
        T += ('<p>Hai tổng thể chuẩn, đã biết phương sai nên dùng thống kê $Z$.</p>' if sigma else S(r'<p>Hai mẫu độc lập, $n_1=[[n1]]\ge30$, $n_2=[[n2]]\ge30$ nên dùng xấp xỉ chuẩn.</p>'))
        T += S(r'$$Z_{qs}=\frac{\bar x_1-\bar x_2}{\sqrt{\dfrac{[[kn]]_1^2}{n_1}+\dfrac{[[kn]]_2^2}{n_2}}}=\frac{[[m1]]-[[m2]]}{\sqrt{\dfrac{[[s1**2]]}{[[n1]]}+\dfrac{[[s2**2]]}{[[n2]]}}}\approx[[qs]].$$<p>$\alpha=[[al]]$, $z_{[[aa]]}=[[c]]$, miền bác bỏ $[[_mien(ph,c,"")]]$.</p>')
    else:
        k = n1+n2-2; c = t_(aa, k); K = 'T'
        sp2 = ((n1-1)*s1**2+(n2-1)*s2**2)/k; sp = sqrt(sp2)
        qs = (m1-m2)/(sp*sqrt(1/n1+1/n2))
        r = stats.ttest_ind_from_stats(m1, s1, n1, m2, s2, n2, equal_var=True)
        SO_CHK[0] += 1; assert abs(r.statistic-qs) < 1e-9
        T += S(r'<p>Mẫu nhỏ, hai tổng thể chuẩn có phương sai bằng nhau nhưng chưa biết, nên ước lượng phương sai chung:</p>$$s_p^2=\frac{(n_1-1)s_1^2+(n_2-1)s_2^2}{n_1+n_2-2}=\frac{[[n1-1]]\cdot[[s1**2]]+[[n2-1]]\cdot[[s2**2]]}{[[k]]}\approx[[sp2]],\quad s_p\approx[[sp]].$$$$T_{qs}=\frac{\bar x_1-\bar x_2}{s_p\sqrt{\frac1{n_1}+\frac1{n_2}}}=\frac{[[m1]]-[[m2]]}{[[sp]]\sqrt{\frac1{[[n1]]}+\frac1{[[n2]]}}}\approx[[qs]].$$<p>$\alpha=[[al]]$, $t_{[[aa]]}^{([[k]])}=[[c]]$, miền bác bỏ $[[_mien(ph,c,"")]]$.</p>')
    kl, a = _ket(qs, ph, c, K+'_{qs}', al, co, khong)
    return pt(q, T+kl, N(qs, 'Giá trị quan sát', tol=max(.015, .01*abs(qs))), a, d=d, bm=_bm_kd(d))

def kd_2prop(n1, k1, n2, k2, ph, al, a1, a2, co, khong, d=1.0, q='', dau=''):
    f1, f2, f = k1/n1, k2/n2, (k1+k2)/(n1+n2); aa = al/2 if ph == '!=' else al; c = z(aa); sg = SG[ph]
    qs = (f1-f2)/sqrt(f*(1-f)*(1/n1+1/n2))
    kl, a = _ket(qs, ph, c, 'Z_{qs}', al, co, khong)
    # đối chiếu: z^2 = khi bình phương bảng 2x2
    chi = stats.chi2_contingency([[k1, n1-k1], [k2, n2-k2]], correction=False)[0]
    SO_CHK[0] += 1; assert abs(chi-qs**2) < 1e-8
    T = dau + S(r'<p>Gọi $p_1,p_2$ lần lượt là [[a1]] và [[a2]]. Kiểm định $H_0:p_1=p_2$, $H_1:p_1[[sg]]p_2$, [[ten_ph(ph)]].</p>$$f_1=\frac{[[k1]]}{[[n1]]}=[[f1]],\quad f_2=\frac{[[k2]]}{[[n2]]}=[[f2]],\quad \bar f=\frac{[[k1]]+[[k2]]}{[[n1]]+[[n2]]}=[[f]].$$$$Z_{qs}=\frac{f_1-f_2}{\sqrt{\bar f(1-\bar f)\big(\frac1{n_1}+\frac1{n_2}\big)}}=\frac{[[f1]]-[[f2]]}{\sqrt{[[f]]\cdot[[1-f]]\big(\frac1{[[n1]]}+\frac1{[[n2]]}\big)}}\approx[[qs]].$$<p>$\alpha=[[al]]$, $z_{[[aa]]}=[[c]]$, miền bác bỏ $[[_mien(ph,c,"")]]$.</p>') + kl
    return pt(q, T, N(qs, 'Giá trị quan sát', tol=max(.015, .01*abs(qs))), a, d=d, bm=_bm_kd(d))
