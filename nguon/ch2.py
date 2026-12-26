from lib import *
from itertools import product, combinations
CO, KHONG = 'Có', 'Không'
D = []
def EV(xs, ps):
    m = sum(x*p for x,p in zip(xs,ps)); return m, sum(x*x*p for x,p in zip(xs,ps))-m*m

# ---------- 2.1
xs,ps=[0,1,2,3,4],[.1,.15,.3,.3,.15]; m,V=EV(xs,ps)
b1 = bai('Số khách đặt bàn trước tại một quán trong một buổi tối là biến ngẫu nhiên $X$ có bảng phân phối:'+tbl(('$X$',xs),('$P$',['$0,1$','$a$','$0,3$','$2a$','$0,15$'])),
 pt('Tìm $a$.', S(r'<p>Tổng xác suất bằng 1: $0.1+a+0.3+2a+0.15=1\Rightarrow3a=0.45\Rightarrow a=0.15$.</p>'), N(.15,'$a$')),
 pt('Tính $E(X)$ và $V(X)$.', S(r'$$E(X)=0\cdot0.1+1\cdot0.15+2\cdot0.3+3\cdot0.3+4\cdot0.15=[[m]].$$$$E(X^2)=0.15+4\cdot0.3+9\cdot0.3+16\cdot0.15=[[V+m*m]],\quad V(X)=[[V+m*m]]-[[m]]^2=[[V]].$$'), N(m,'$E(X)$'), N(V,'$V(X)$', chk=stats.rv_discrete(values=(xs,ps)).var())),
 pt('Biết có ít nhất 1 bàn được đặt, tính xác suất có không quá 2 bàn được đặt.', S(r'$$P(X\le2|X\ge1)=\frac{P(X=1)+P(X=2)}{P(X\ge1)}=\frac{0.45}{0.9}=0.5.$$'), N(.5)))
p=[F(84,220),F(108,220),F(27,220),F(1,220)]
b2 = bai('Một hộp có 12 phiếu, trong đó 3 phiếu trúng thưởng, mỗi phiếu trúng được 50 nghìn đồng. Một người bốc ngẫu nhiên cùng lúc 3 phiếu. Gọi $X$ là số phiếu trúng, $T$ là số tiền thưởng (nghìn đồng).',
 pt('Lập bảng phân phối của $X$. Điền $P(X=1)$.', S(r'<p>$X$ nhận các giá trị 0, 1, 2, 3 với $P(X=k)=\dfrac{C_3^kC_9^{3-k}}{C_{12}^3}$, $C_{12}^3=220$.</p>')+tbl(('$X$',[0,1,2,3]),('$P$',[r'$\frac{84}{220}$',r'$\frac{108}{220}$',r'$\frac{27}{220}$',r'$\frac{1}{220}$'])), N(108/220,'$P(X=1)$',chk=stats.hypergeom.pmf(1,12,3,3))),
 pt('Tính số tiền thưởng trung bình và độ lệch chuẩn của số tiền thưởng.', S(r'$$E(X)=\frac{108+2\cdot27+3}{220}=0.75,\quad E(X^2)=\frac{108+4\cdot27+9}{220}=\frac{225}{220},\quad V(X)=\frac{225}{220}-0.75^2\approx[[225/220-.5625]].$$<p>$T=50X$ nên $E(T)=50\cdot0.75=37.5$ (nghìn đồng), $\sigma(T)=50\sqrt{V(X)}\approx[[50*sqrt(225/220-.5625)]]$ (nghìn đồng).</p><p>Cách khác: $E(X)=n\cdot\frac MN=3\cdot\frac3{12}=0.75$.</p>'), N(37.5,'$E(T)$',chk=50*stats.hypergeom.mean(12,3,3)), N(50*sqrt(225/220-.5625),r'$\sigma(T)$',chk=50*stats.hypergeom.std(12,3,3))), lv=2)
q={}
for a in range(3):
    for b in range(2): q[a+b]=q.get(a+b,0)+F(C_(6,a)*C_(2,2-a),28)*F([2,3][b],5)
qv=[q[k] for k in range(4)]; m3,V3=EV(range(4),qv)
b3 = bai('Lô I có 6 sản phẩm tốt và 2 phế phẩm, lô II có 3 sản phẩm tốt và 2 phế phẩm. Lấy ngẫu nhiên 2 sản phẩm từ lô I và 1 sản phẩm từ lô II. Gọi $X$ là số sản phẩm tốt trong 3 sản phẩm lấy ra.',
 pt('Lập bảng phân phối của $X$. Điền $P(X=2)$.', S(r'<p>Gọi $X_1,X_2$ là số sản phẩm tốt lấy từ lô I, lô II; $X_1,X_2$ độc lập.</p>$$P(X_1=0)=\tfrac1{28},\ P(X_1=1)=\tfrac{12}{28},\ P(X_1=2)=\tfrac{15}{28};\quad P(X_2=0)=\tfrac25,\ P(X_2=1)=\tfrac35.$$<ul><li>$P(X=0)=\frac1{28}\cdot\frac25=\frac{2}{140}$</li><li>$P(X=1)=\frac1{28}\cdot\frac35+\frac{12}{28}\cdot\frac25=\frac{27}{140}$</li><li>$P(X=2)=\frac{12}{28}\cdot\frac35+\frac{15}{28}\cdot\frac25=\frac{66}{140}$</li><li>$P(X=3)=\frac{15}{28}\cdot\frac35=\frac{45}{140}$</li></ul><p>Tổng bằng 1, bảng đúng.</p>'), N(66/140,'$P(X=2)$',chk=qv[2])),
 pt('Tính kỳ vọng và phương sai của $Y=3X-2$.', S(r'$$E(X)=\frac{27+2\cdot66+3\cdot45}{140}=\frac{294}{140}=2.1,\quad E(X^2)=\frac{27+4\cdot66+9\cdot45}{140}=\frac{696}{140},\quad V(X)\approx[[V3]].$$$$E(Y)=3\cdot2.1-2=4.3,\qquad V(Y)=3^2V(X)\approx[[9*V3]].$$'), N(4.3,'$E(Y)$',chk=3*m3-2), N(9*V3,'$V(Y)$')), lv=2)
b4 = bai('Một kỹ thuật viên thử lần lượt các mối hàn cho đến khi gặp mối hàn không đạt hoặc đã thử đủ 4 mối thì dừng. Mỗi mối hàn không đạt với xác suất 0,2, độc lập với nhau. Gọi $X$ là số mối hàn đã thử.',
 pt('Lập bảng phân phối của $X$. Điền $P(X=4)$.', S(r'<p>$X=k$ ($k=1,2,3$) khi $k-1$ mối đầu đạt và mối thứ $k$ không đạt. $X=4$ khi 3 mối đầu đều đạt (mối thứ tư thế nào cũng dừng).</p>')+tbl(('$X$',[1,2,3,4]),('$P$',[.2,.16,.128,.512])), N(.512,'$P(X=4)$')),
 pt('Tính số mối hàn trung bình phải thử.', S(r'$$E(X)=0.2+2\cdot0.16+3\cdot0.128+4\cdot0.512=[[.2+.32+.384+2.048]].$$'), N(2.952, chk=1+.8+.64+.512)), lv=2)
b5 = bai(r'Biến ngẫu nhiên rời rạc $X$ có hàm phân phối $F(x)=P(X<x)$: $$F(x)=\begin{cases}0,&x\le1\\0{,}2,&1<x\le2\\0{,}55,&2<x\le4\\0{,}85,&4<x\le5\\1,&x>5\end{cases}$$',
 pt(r'Lập bảng phân phối của $X$. Điền $P(X=4)$.', S(r'<p>$F$ nhảy tại đúng các giá trị của $X$, bước nhảy là xác suất tại đó:</p>')+tbl(('$X$',[1,2,4,5]),('$P$',[.2,.35,.3,.15])), N(.3,'$P(X=4)$')),
 pt(r'Tính $E(X)$, $\mathrm{Mod}(X)$ và $P(2\le X\le4)$.', S(r'$$E(X)=0.2+2\cdot0.35+4\cdot0.3+5\cdot0.15=2.85.$$<p>$\mathrm{Mod}(X)=2$ vì $P(X=2)=0.35$ lớn nhất. $P(2\le X\le4)=0.35+0.3=0.65$.</p>'), N(2.85,'$E(X)$'), Z(2,r'$\mathrm{Mod}(X)$'), N(.65,r'$P(2\le X\le4)$')))
D.append(dang('d21','Biến ngẫu nhiên rời rạc và các số đặc trưng',2,
 'Đại lượng nhận hữu hạn hoặc đếm được giá trị: số phế phẩm, số tiền thưởng, số lần thử.',
 r'''<ol><li>Liệt kê mọi giá trị của $X$ rồi tính từng xác suất. Kiểm tra <b>tổng bằng 1</b>.</li><li>$E(X)=\sum x_ip_i$; $\ E(X^2)=\sum x_i^2p_i$; $\ V(X)=E(X^2)-[E(X)]^2$.</li><li>$E(aX+b)=aE(X)+b$; $\ V(aX+b)=a^2V(X)$.</li><li>Tổng quát $E(X+Y)=E(X)+E(Y)$; chỉ khi độc lập mới có $V(X+Y)=V(X)+V(Y)$.</li></ol><p>Tiền thưởng, tiền phạt là hàm của số lượng: tính $E$ của số lượng trước rồi suy ra tiền.</p>''',
 ['$V(aX+b)=aV(X)$: thiếu bình phương.','Quên trường hợp dừng vì hết số lần thử cho phép.','Hàm phân phối của tài liệu HUST là $F(x)=P(X<x)$, dấu “<” nghiêm ngặt.'],
 [b1,b2,b3,b4,b5], de='Câu 2 MI2020 kỳ 2024.2: tính tiền phạt trung bình.'))

# ---------- 2.2
f1=lambda x:2/9*x*(3-x); p1=7/27
b1 = bai(r'Thời gian xử lý một đơn hàng (giờ) tại một kho là biến ngẫu nhiên $X$ có hàm mật độ $f(x)=kx(3-x)$ với $0<x<3$ và $f(x)=0$ với $x$ khác.',
 pt('Tìm $k$ và thời gian xử lý trung bình.', S(r'$$\int_0^3kx(3-x)\,dx=k\Big[\frac{3x^2}2-\frac{x^3}3\Big]_0^3=\frac{9k}2=1\Rightarrow k=\frac29.$$$$E(X)=\frac29\int_0^3x^2(3-x)\,dx=\frac29\Big[x^3-\frac{x^4}4\Big]_0^3=\frac29\cdot\frac{27}4=1.5\text{ (giờ)}.$$'), N(2/9,'$k$'), N(1.5,'$E(X)$',chk=quad(lambda x:x*f1(x),0,3))),
 pt('Trong 800 đơn hàng, số đơn được xử lý dưới 1 giờ có khả năng xảy ra nhất là bao nhiêu?', S(r'$$p=P(X<1)=\frac29\int_0^1(3x-x^2)\,dx=\frac29\Big(\frac32-\frac13\Big)=\frac7{27}\approx[[p1]].$$<p>Số đơn xử lý dưới 1 giờ $Y\sim B(800;p)$. Số có khả năng nhất là mốt của $Y$:</p>$$(n+1)p-1\le\mathrm{Mod}(Y)\le(n+1)p,\qquad(n+1)p=801\cdot\tfrac7{27}\approx[[801*p1;2]].$$<p>Vậy $\mathrm{Mod}(Y)=207$.</p>'), Z(207,chk=max(range(801),key=lambda k:stats.binom.pmf(k,800,p1)))), lv=2)
b2 = bai(r'Biến ngẫu nhiên $X$ có hàm mật độ $f(x)=cx^2$ với $x\in[0;2]$ và bằng 0 ở ngoài đoạn đó.',
 pt('Tìm $c$ và viết hàm phân phối $F(x)$.', S(r'$$\int_0^2cx^2dx=\frac{8c}3=1\Rightarrow c=\frac38.$$<p>Với $0<x\le2$: $F(x)=\int_0^x\frac38t^2dt=\frac{x^3}8$. Vậy $F(x)=0$ khi $x\le0$; $F(x)=\frac{x^3}8$ khi $0<x\le2$; $F(x)=1$ khi $x>2$.</p>'), N(3/8,'$c$')),
 pt('Tính $E(X)$, $V(X)$ và trung vị của $X$.', S(r'$$E(X)=\frac38\int_0^2x^3dx=1.5,\quad E(X^2)=\frac38\int_0^2x^4dx=2.4,\quad V(X)=2.4-2.25=0.15.$$<p>Trung vị $m$ thoả mãn $F(m)=0.5\iff m^3=4\iff m=\sqrt[3]4\approx[[4**(1/3)]]$.</p>'), N(1.5,'$E(X)$'), N(.15,'$V(X)$',chk=quad(lambda x:x**4*3/8,0,2)-2.25), N(4**(1/3),'Trung vị')))
b3 = bai(r'Biến ngẫu nhiên $X$ có hàm phân phối $F(x)=a+b\arctan x$ với mọi $x\in\mathbb R$.',
 pt('Tìm $a$ và $b$.', S(r'<p>Dùng hai giới hạn của hàm phân phối:</p>$$F(-\infty)=a-\frac{\pi b}2=0,\qquad F(+\infty)=a+\frac{\pi b}2=1\ \Rightarrow\ a=\frac12,\ b=\frac1\pi.$$'), N(.5,'$a$'), N(1/math.pi,'$b$')),
 pt(r'Tính $P(0<X<1)$ và hàm mật độ của $X$.', S(r'$$P(0<X<1)=F(1)-F(0)=\frac1\pi\cdot\frac\pi4=0.25.$$$$f(x)=F^\prime(x)=\frac{1}{\pi(1+x^2)},\quad x\in\mathbb R.$$'), N(.25,r'$P(0<X<1)$',chk=stats.cauchy.cdf(1)-.5)))
b4 = bai(r'Biến ngẫu nhiên $X$ có hàm mật độ $f(x)=\dfrac{x}{12}$ với $x\in[1;5]$, bằng 0 ở ngoài. Đặt $Y=[X]$ (số nguyên lớn nhất không vượt quá $X$) và $Z=4Y-1$.',
 pt('Lập bảng phân phối của $Z$. Điền $P(Z=11)$.', S(r'<p>Khi $k\le X<k+1$ thì $Y=k$, $k=1,2,3,4$ (riêng $P(X=5)=0$ nên bỏ qua $Y=5$):</p>$$P(Y=k)=\int_k^{k+1}\frac x{12}dx=\frac{(k+1)^2-k^2}{24}=\frac{2k+1}{24}.$$')+tbl(('$Z$',[3,7,11,15]),('$P$',[r'$\frac3{24}$',r'$\frac5{24}$',r'$\frac7{24}$',r'$\frac9{24}$'])), N(7/24,'$P(Z=11)$',chk=quad(lambda x:x/12,3,4))),
 pt('Tính $E(Z)$.', S(r'$$E(Y)=\frac{1\cdot3+2\cdot5+3\cdot7+4\cdot9}{24}=\frac{70}{24}=\frac{35}{12},\qquad E(Z)=4\cdot\frac{35}{12}-1=\frac{32}3\approx[[32/3]].$$'), N(32/3,chk=(3*3+7*5+11*7+15*9)/24)), lv=2)
b5 = bai(r'Tuổi thọ (nghìn giờ) của một loại bóng bán dẫn là biến ngẫu nhiên $X$ có hàm mật độ $f(x)=\dfrac{3}{x^4}$ với $x\ge1$, bằng 0 khi $x<1$.',
 pt('Tính tuổi thọ trung bình.', S(r'$$E(X)=\int_1^{+\infty}x\cdot\frac3{x^4}dx=\Big[-\frac{3}{2x^2}\Big]_1^{+\infty}=1.5\text{ (nghìn giờ)}.$$'), N(1.5,chk=quad(lambda x:3/x**3,1,math.inf))),
 pt('Tính xác suất một bóng hỏng trước 1,2 nghìn giờ.', S(r'<p>Với $x\ge1$: $F(x)=1-\dfrac1{x^3}$.</p>$$P(X<1.2)=1-\frac1{1.2^3}\approx[[1-1/1.728]].$$'), N(1-1/1.728,chk=quad(lambda x:3/x**4,1,1.2))),
 pt('Phải đặt thời gian bảo hành bao nhiêu để tỷ lệ bóng phải bảo hành không quá 10%?', S(r'$$F(t)\le0.1\iff\frac1{t^3}\ge0.9\iff t\le0.9^{-1/3}\approx[[.9**(-1/3)]]\text{ (nghìn giờ)},$$<p>tức là khoảng 1035 giờ.</p>'), N(.9**(-1/3),'Nghìn giờ')), lv=2)
D.append(dang('d22','Biến ngẫu nhiên liên tục và các số đặc trưng',2,
 'Đề cho hàm mật độ $f(x)$ có hằng số chưa biết, hoặc hàm phân phối $F(x)$ có tham số.',
 r'''<ol><li>Tìm hằng số từ $\displaystyle\int_{-\infty}^{+\infty}f(x)dx=1$ (nhớ kiểm tra $f\ge0$).</li><li>$P(a<X<b)=\displaystyle\int_a^bf(x)dx=F(b)-F(a)$; $\ P(X=a)=0$.</li><li>$E(X)=\displaystyle\int xf(x)dx$; $\ V(X)=\int x^2f(x)dx-[E(X)]^2$.</li><li>Trung vị $m$: $F(m)=\frac12$. Mốt: điểm $f$ lớn nhất.</li></ol><p><b>“Trong $n$ sản phẩm, khả năng cao nhất có bao nhiêu…”</b>: tính $p=P(\cdot)$ rồi tìm mốt của $B(n;p)$, là số nguyên trong $[(n+1)p-1;(n+1)p]$.</p>''',
 ['Trả lời $np$ thay vì mốt khi đề hỏi “khả năng cao nhất”.','Quên cận tích phân: chỉ tích phân trên miền $f\\ne0$.','Viết $F(x)$ thiếu các nhánh bằng 0 và bằng 1.'],
 [b1,b2,b3,b4,b5], de='Câu 2 MI2020 kỳ 2024.1 (phần nguyên của $X$) và 2025.1 (mật độ kết hợp mốt nhị thức).'))

# ---------- 2.3
b1 = bai('Xác suất một khách ghé gian hàng và mua hàng là 0,2. Trong một giờ có 15 khách ghé, quyết định độc lập. Gọi $X$ là số khách mua hàng.',
 pt('Tính $E(X)$, $V(X)$ và $\\mathrm{Mod}(X)$.', S(r'<p>$X\sim B(15;0.2)$ nên $E(X)=np=3$, $V(X)=np(1-p)=2.4$.</p><p>$(n+1)p=3.2$, suy ra $2.2\le\mathrm{Mod}(X)\le3.2$, vậy $\mathrm{Mod}(X)=3$.</p>'), N(3,'$E(X)$'), N(2.4,'$V(X)$'), Z(3,r'$\mathrm{Mod}(X)$',chk=max(range(16),key=lambda k:stats.binom.pmf(k,15,.2)))),
 pt('Tính xác suất có từ 2 đến 4 khách mua hàng.', S(r'$$P(2\le X\le4)=C_{15}^20.2^20.8^{13}+C_{15}^30.2^30.8^{12}+C_{15}^40.2^40.8^{11}\approx[[stats.binom.pmf(2,15,.2)]]+[[stats.binom.pmf(3,15,.2)]]+[[stats.binom.pmf(4,15,.2)]]=[[stats.binom.cdf(4,15,.2)-stats.binom.cdf(1,15,.2)]].$$'), N(stats.binom.cdf(4,15,.2)-stats.binom.cdf(1,15,.2),chk=sum(C_(15,k)*.2**k*.8**(15-k) for k in (2,3,4)))))
b2 = bai('Tỷ lệ vi mạch lỗi của một nhà máy là 3,5%. Kiểm tra ngẫu nhiên 2000 vi mạch.',
 pt('Tính số vi mạch lỗi trung bình và độ lệch chuẩn của số vi mạch lỗi.', S(r'<p>$X\sim B(2000;0.035)$:</p>$$E(X)=70,\qquad\sigma(X)=\sqrt{2000\cdot0.035\cdot0.965}=\sqrt{67.55}\approx[[sqrt(67.55)]].$$'), N(70,'$E(X)$'), N(sqrt(67.55),r'$\sigma(X)$')),
 pt('Số vi mạch lỗi có khả năng xảy ra nhất là bao nhiêu?', S(r'$$(n+1)p=2001\cdot0.035=70.035\Rightarrow69.035\le\mathrm{Mod}(X)\le70.035\Rightarrow\mathrm{Mod}(X)=70.$$'), Z(70,chk=max(range(2001),key=lambda k:stats.binom.pmf(k,2000,.035)))))
b3 = bai('Biến ngẫu nhiên $X$ có phân phối nhị thức với $E(X)=12$ và $V(X)=4{,}8$.',
 pt('Tìm $n$ và $p$.', S(r'$$np=12,\quad np(1-p)=4.8\ \Rightarrow\ 1-p=0.4\ \Rightarrow\ p=0.6,\ n=20.$$'), Z(20,'$n$'), N(.6,'$p$')),
 pt(r'Tính $P(X\ge18)$.', S(r'$$P(X\ge18)=C_{20}^{18}0.6^{18}0.4^2+C_{20}^{19}0.6^{19}0.4+0.6^{20}\approx[[stats.binom.sf(17,20,.6)]].$$'), N(stats.binom.sf(17,20,.6),chk=190*.6**18*.16+20*.6**19*.4+.6**20,tol=.0002)))
ex=stats.binom.cdf(400,420,.94); sg=sqrt(420*.94*.06); ap=Phi((400.5-394.8)/sg)
b4 = bai('Một chuyến bay có 400 ghế. Hãng bán 420 vé, mỗi khách có vé đến sân bay với xác suất 0,94, độc lập với nhau.',
 pt('Dùng xấp xỉ chuẩn (có hiệu chỉnh 0,5), tính xác suất mọi khách đến đều có ghế.', S(r'<p>Số khách đến $X\sim B(420;0.94)$, $\mu=np=394.8$, $\sigma=\sqrt{420\cdot0.94\cdot0.06}\approx[[sg]]$. Vì $np$ và $n(1-p)=25.2$ đều lớn nên $X$ xấp xỉ $N(\mu;\sigma^2)$:</p>$$P(X\le400)\approx\Phi\Big(\frac{400.5-394.8}{[[sg]]}\Big)=\Phi([[(400.5-394.8)/sg;2]])\approx[[ap]].$$<p>Giá trị đúng tính trực tiếp từ nhị thức là $[[ex]]$.</p>'), N(ap,tol=.012)), lv=3)
r0,r1=.95**10,10*.05*.95**9; Et=200*r0+120*r1-50*(1-r0-r1)
b5 = bai('Mỗi sản phẩm lỗi với xác suất 5%, độc lập. Sản phẩm đóng thành kiện 10 chiếc. Một kiện không có lỗi lãi 200 nghìn đồng, có đúng 1 lỗi lãi 120 nghìn đồng, có từ 2 lỗi trở lên thì lỗ 50 nghìn đồng.',
 pt('Tính tiền lãi trung bình của một kiện.', S(r'<p>Số lỗi trong kiện $X\sim B(10;0.05)$:</p>$$P(X=0)=0.95^{10}\approx[[r0]],\quad P(X=1)=10\cdot0.05\cdot0.95^9\approx[[r1]],\quad P(X\ge2)\approx[[1-r0-r1]].$$$$E(L)=200\cdot[[r0]]+120\cdot[[r1]]-50\cdot[[1-r0-r1]]\approx[[Et;2]]\text{ (nghìn đồng)}.$$'), N(Et,'Nghìn đồng',chk=sum((200 if k==0 else 120 if k==1 else -50)*stats.binom.pmf(k,10,.05) for k in range(11)))),
 pt('Bán 50 kiện, tính tổng tiền lãi trung bình.', S(r'<p>Kỳ vọng của tổng bằng tổng kỳ vọng: $50\cdot[[Et;2]]\approx[[50*Et;1]]$ (nghìn đồng).</p>'), N(50*Et,'Nghìn đồng')), lv=2)
D.append(dang('d23','Phân phối nhị thức',2,
 'Đếm số lần thành công trong $n$ phép thử độc lập cùng xác suất $p$.',
 r'''<p>$X\sim B(n;p)$: $P(X=k)=C_n^kp^k(1-p)^{n-k}$.</p><ul><li>$E(X)=np$, $\ V(X)=np(1-p)$.</li><li>Mốt: số nguyên $k_0$ thoả mãn $(n+1)p-1\le k_0\le(n+1)p$. Nếu $(n+1)p$ nguyên thì có hai mốt.</li><li>$n$ lớn, $np\ge5$ và $n(1-p)\ge5$: xấp xỉ $N(np;np(1-p))$, có hiệu chỉnh: $P(a\le X\le b)\approx\Phi\Big(\dfrac{b+0{,}5-np}{\sigma}\Big)-\Phi\Big(\dfrac{a-0{,}5-np}{\sigma}\Big)$.</li><li>$n\ge50$, $p\le0{,}1$ và $np$ nhỏ: xấp xỉ Poisson với $\lambda=np$.</li></ul>''',
 ['Dùng nhị thức cho phép lấy không hoàn lại từ lô nhỏ.','Mốt không phải là $np$ làm tròn. Luôn dùng $(n+1)p$.','Bỏ quên hiệu chỉnh 0,5 khi xấp xỉ chuẩn.'],
 [b1,b2,b3,b4,b5], de='Hay nằm trong ý (b) câu 2.'))

# ---------- 2.4
P=stats.poisson.pmf
b1 = bai('Trung bình mỗi phút một tổng đài nhận 4 cuộc gọi, số cuộc gọi tuân theo phân phối Poisson.',
 pt('Tính xác suất trong 1 phút có đúng 6 cuộc gọi.', S(r'$$X\sim P(4):\quad P(X=6)=e^{-4}\frac{4^6}{6!}\approx[[P(6,4)]].$$'), N(exp(-4)*4**6/720,chk=P(6,4))),
 pt('Tính xác suất trong 30 giây có ít nhất 2 cuộc gọi.', S(r'<p>Trong 30 giây trung bình có $\lambda=2$ cuộc gọi:</p>$$P(Y\ge2)=1-e^{-2}(1+2)=1-3e^{-2}\approx[[1-3*exp(-2)]].$$'), N(1-3*exp(-2),chk=stats.poisson.sf(1,2))))
b2 = bai('Một bản thảo có trung bình 3 lỗi chính tả trên 10 trang, số lỗi tuân theo phân phối Poisson.',
 pt('Gọi $Y$ là số lỗi trong 45 trang. Tìm $V(Y)$ và $\\mathrm{Mod}(Y)$.', S(r'<p>$\lambda=3\cdot4.5=13.5$ nên $V(Y)=\lambda=13.5$.</p><p>Mốt thoả mãn $\lambda-1\le\mathrm{Mod}(Y)\le\lambda$, tức $12.5\le\mathrm{Mod}(Y)\le13.5$. Vậy $\mathrm{Mod}(Y)=13$.</p>'), N(13.5,'$V(Y)$'), Z(13,r'$\mathrm{Mod}(Y)$',chk=max(range(60),key=lambda k:P(k,13.5)))),
 pt('Trong 40 trang, số lỗi có khả năng nhất là bao nhiêu? (Điền giá trị nhỏ hơn nếu có hai giá trị.)', S(r'<p>$\lambda=12$ là số nguyên nên có <b>hai</b> mốt: 11 và 12, vì $P(X=11)=e^{-12}\frac{12^{11}}{11!}=e^{-12}\frac{12^{12}}{12!}=P(X=12)$.</p>'), Z(11)), lv=2)
la=math.log(10)
b3 = bai(r'Số vết xước trên một tấm kính có phân phối Poisson với tham số $\lambda$. Biết xác suất một tấm kính có vết xước là 0,9.',
 pt(r'Tìm $\lambda$.', S(r'$$P(X\ge1)=1-e^{-\lambda}=0.9\iff e^{-\lambda}=0.1\iff\lambda=\ln10\approx[[la]].$$'), N(la,r'$\lambda$')),
 pt('Biết tấm kính có vết xước, tính xác suất nó có đúng 2 vết.', S(r'$$P(X=2|X\ge1)=\frac{P(X=2)}{P(X\ge1)}=\frac{e^{-\lambda}\lambda^2/2}{0.9}=\frac{0.1\cdot[[la]]^2/2}{0.9}\approx[[.05*la**2/.9]].$$'), N(.05*la**2/.9,chk=P(2,la)/stats.poisson.sf(0,la))), lv=2)
b4 = bai('Một công ty bảo hiểm có 2000 khách hàng, mỗi khách gặp sự cố trong năm với xác suất 0,0015, độc lập với nhau.',
 pt('Tính gần đúng xác suất có không quá 2 khách gặp sự cố trong năm.', S(r'<p>$X\sim B(2000;0.0015)$, $n$ rất lớn và $p$ rất nhỏ nên $X$ xấp xỉ $P(\lambda)$ với $\lambda=np=3$:</p>$$P(X\le2)\approx e^{-3}\Big(1+3+\frac{3^2}2\Big)=8.5e^{-3}\approx[[8.5*exp(-3)]].$$<p>Giá trị đúng theo nhị thức: $[[stats.binom.cdf(2,2000,.0015)]]$.</p>'), N(8.5*exp(-3),chk=stats.poisson.cdf(2,3))),
 pt('Mỗi sự cố công ty chi 40 triệu đồng, mỗi khách đóng phí 100 nghìn đồng một năm. Tính lãi trung bình trong năm.', S(r'<p>Thu $2000\cdot0.1=200$ triệu, chi trung bình $40E(X)=40\cdot3=120$ triệu. Lãi trung bình $80$ triệu đồng.</p>'), N(80,'Triệu đồng')), lv=2)
b5 = bai('Khách vào một cửa hàng theo hai cửa độc lập. Số khách mỗi giờ qua cửa A và cửa B có phân phối Poisson với trung bình lần lượt 3 và 5.',
 pt('Tính xác suất trong một giờ có tổng cộng đúng 6 khách.', S(r'<p>Tổng hai biến Poisson độc lập có phân phối Poisson với tham số $3+5=8$:</p>$$P(X+Y=6)=e^{-8}\frac{8^6}{6!}\approx[[P(6,8)]].$$'), N(P(6,8),chk=sum(P(k,3)*P(6-k,5) for k in range(7)))),
 pt('Biết trong giờ đó có đúng 6 khách, tính xác suất có đúng 2 khách vào qua cửa A.', S(r'$$P(X=2|X+Y=6)=\frac{P(X=2)P(Y=4)}{P(X+Y=6)}=C_6^2\Big(\frac38\Big)^2\Big(\frac58\Big)^4\approx[[15*(3/8)**2*(5/8)**4]].$$<p>Các thừa số $e^{-8}$ triệt tiêu, còn lại đúng công thức nhị thức với $p=\frac3{3+5}$.</p>'), N(15*(3/8)**2*(5/8)**4,chk=P(2,3)*P(4,5)/P(6,8))), lv=3)
D.append(dang('d24','Phân phối Poisson',2,
 'Đếm số lần một sự kiện hiếm xảy ra trong một khoảng thời gian, độ dài, diện tích; đề cho số lần <b>trung bình</b>.',
 r'''<p>$X\sim P(\lambda)$: $P(X=k)=e^{-\lambda}\dfrac{\lambda^k}{k!}$, $k=0,1,2,\dots$</p><ul><li>$E(X)=V(X)=\lambda$.</li><li>Mốt: $\lambda-1\le\mathrm{Mod}(X)\le\lambda$. Nếu $\lambda$ nguyên thì có hai mốt $\lambda-1$ và $\lambda$.</li><li><b>Đổi $\lambda$ theo đơn vị:</b> khoảng dài gấp $c$ lần thì tham số là $c\lambda$.</li><li>Tổng hai biến Poisson độc lập là Poisson với $\lambda_1+\lambda_2$.</li></ul>''',
 ['Quên quy đổi $\\lambda$ khi đề đổi khoảng thời gian.','$P(X\\ge2)=1-P(X=0)-P(X=1)$, đừng trừ thêm $P(X=2)$.','Bỏ sót mốt thứ hai khi $\\lambda$ nguyên.'],
 [b1,b2,b3,b4,b5]))

# ---------- 2.5
b1 = bai('Khối lượng một gói cà phê (gam) có phân phối chuẩn $N(250;\\,4^2)$.',
 pt('Tính xác suất một gói nặng từ 245 đến 258 gam.', S(r'<p>Chuẩn hoá $Z=\frac{X-250}4$:</p>$$P(245<X<258)=\Phi(2)-\Phi(-1.25)=[[Phi(2)]]-[[Phi(-1.25)]]=[[Phi(2)-Phi(-1.25)]].$$'), N(Phi(2)-Phi(-1.25),chk=quad(stats.norm(250,4).pdf,245,258))),
 pt('Tìm $c$ để chỉ có 5% số gói nặng hơn $c$ gam.', S(r'$$P(X>c)=0.05\iff\Phi\Big(\frac{c-250}4\Big)=0.95\iff\frac{c-250}4=1.645\iff c=256.58.$$'), N(256.58,'$c$',tol=.02,chk=stats.norm(250,4).ppf(.95))))
b2 = bai('Điểm một kỳ thi có phân phối chuẩn. Có 15,87% thí sinh dưới 40 điểm và 2,28% thí sinh trên 70 điểm.',
 pt(r'Tìm $\mu$ và $\sigma$.', S(r'<p>$\Phi(1)=0.8413$ nên $\Phi(-1)=0.1587$; $\Phi(2)=0.9772$.</p>$$\frac{40-\mu}\sigma=-1,\quad\frac{70-\mu}\sigma=2\ \Rightarrow\ 3\sigma=30\ \Rightarrow\ \sigma=10,\ \mu=50.$$'), N(50,r'$\mu$'), N(10,r'$\sigma$')),
 pt('Tính tỷ lệ thí sinh đạt từ 45 đến 60 điểm.', S(r'$$\Phi(1)-\Phi(-0.5)=[[Phi(1)]]-[[Phi(-.5)]]=[[Phi(1)-Phi(-.5)]].$$'), N(Phi(1)-Phi(-.5),chk=quad(stats.norm(50,10).pdf,45,60))), lv=2)
b3 = bai('Tuổi thọ (năm) của một thiết bị có phân phối mũ với trung bình 5 năm.',
 pt('Tính xác suất thiết bị hỏng trong 2 năm đầu.', S(r'<p>$E(X)=\frac1\lambda=5$ nên $\lambda=0.2$ và $F(x)=1-e^{-0.2x}$ ($x>0$).</p>$$P(X<2)=1-e^{-0.4}\approx[[1-exp(-.4)]].$$'), N(1-exp(-.4),chk=stats.expon(scale=5).cdf(2))),
 pt('Thiết bị đã dùng được 3 năm, tính xác suất nó dùng được thêm ít nhất 4 năm nữa.', S(r'<p>Phân phối mũ “không nhớ”:</p>$$P(X>7|X>3)=\frac{e^{-1.4}}{e^{-0.6}}=e^{-0.8}\approx[[exp(-.8)]].$$'), N(exp(-.8),chk=stats.expon(scale=5).sf(7)/stats.expon(scale=5).sf(3))),
 pt('Nên bảo hành bao lâu để tỷ lệ thiết bị phải bảo hành là 10%?', S(r'$$1-e^{-0.2t}=0.1\iff t=-5\ln0.9\approx[[-5*math.log(.9)]]\text{ (năm)}.$$'), N(-5*math.log(.9),'Năm')), lv=2)
b4 = bai('Xe buýt đến bến đều đặn 15 phút một chuyến. Lan ra bến vào thời điểm ngẫu nhiên nên thời gian chờ $X$ (phút) có phân phối đều trên $[0;15]$.',
 pt('Tính $E(X)$, $V(X)$ và xác suất Lan phải chờ quá 10 phút.', S(r'$$E(X)=\frac{0+15}2=7.5,\quad V(X)=\frac{15^2}{12}=18.75,\quad P(X>10)=\frac{15-10}{15}=\frac13.$$'), N(7.5,'$E(X)$'), N(18.75,'$V(X)$'), N(1/3,'$P(X>10)$')),
 pt('Trong 5 ngày đi học, tính xác suất có đúng 2 ngày Lan phải chờ quá 10 phút.', S(r'$$C_5^2\Big(\frac13\Big)^2\Big(\frac23\Big)^3=\frac{80}{243}\approx[[80/243]].$$'), N(80/243,chk=stats.binom.pmf(2,5,1/3))))
pp=2*Phi(2)-1; k9=10*pp**9*(1-pp)+pp**10
b5 = bai('Đường kính trục (mm) có phân phối chuẩn $N(20;\\,0{,}05^2)$. Trục đạt chuẩn nếu đường kính sai lệch so với 20 mm không quá 0,1 mm.',
 pt('Tính tỷ lệ trục đạt chuẩn.', S(r'$$P(|X-20|<0.1)=2\Phi\Big(\frac{0.1}{0.05}\Big)-1=2\Phi(2)-1\approx[[pp]].$$'), N(pp,chk=quad(stats.norm.pdf,-2,2),tol=.0006)),
 pt('Lấy ngẫu nhiên 10 trục, tính xác suất có ít nhất 9 trục đạt chuẩn.', S(r'<p>Số trục đạt $Y\sim B(10;p)$ với $p\approx[[pp]]$:</p>$$P(Y\ge9)=10p^9(1-p)+p^{10}\approx[[10*pp**9*(1-pp)]]+[[pp**10]]=[[k9]].$$'), N(k9,chk=stats.binom.sf(8,10,pp))),
 pt('Muốn tỷ lệ trục đạt chuẩn là 99% thì độ lệch chuẩn phải giảm xuống bao nhiêu?', S(r'$$2\Phi\Big(\frac{0.1}\sigma\Big)-1=0.99\iff\Phi\Big(\frac{0.1}\sigma\Big)=0.995\iff\frac{0.1}\sigma=2.576\iff\sigma\approx[[.1/2.576]].$$'), N(.1/2.576,r'$\sigma$ (mm)')), lv=2)
D.append(dang('d25','Phân phối đều, mũ và chuẩn',2,
 '“Phân phối đều trên đoạn”, “tuổi thọ có phân phối mũ”, “tuân theo quy luật chuẩn”.',
 r'''<ul><li><b>Đều</b> $U[a;b]$: $f=\dfrac1{b-a}$; $E=\dfrac{a+b}2$; $V=\dfrac{(b-a)^2}{12}$.</li><li><b>Mũ</b> $E(\lambda)$: $F(x)=1-e^{-\lambda x}$; $E=\dfrac1\lambda$; $V=\dfrac1{\lambda^2}$; tính không nhớ $P(X>s+t|X>s)=P(X>t)$.</li><li><b>Chuẩn</b> $N(\mu;\sigma^2)$: chuẩn hoá $Z=\dfrac{X-\mu}\sigma$, $$P(a<X<b)=\Phi\Big(\frac{b-\mu}\sigma\Big)-\Phi\Big(\frac{a-\mu}\sigma\Big),\quad P(|X-\mu|<\varepsilon)=2\Phi\Big(\frac\varepsilon\sigma\Big)-1.$$</li></ul><p>Ở đây $\Phi(x)=P(Z<x)$, ví dụ $\Phi(1{,}96)=0{,}975$, đúng như bảng in kèm đề thi. $\Phi(-x)=1-\Phi(x)$.</p>''',
 ['Nhầm $N(250;16)$ có $\\sigma=16$. Tham số thứ hai là phương sai.','Với phân phối mũ, trung bình 5 năm nghĩa là $\\lambda=0{,}2$, không phải $5$.','Một số sách dùng hàm Laplace $\\varphi(x)=\\Phi(x)-0{,}5$. Hãy xem bảng đề cho là loại nào.'],
 [b1,b2,b3,b4,b5]))

# ---------- 2.6
b1 = bai('Thời gian phục vụ một khách (phút) tại quầy là biến ngẫu nhiên $X$ có phân phối đều trên đoạn $[4;16]$.',
 pt('Chi phí phục vụ là $Y=3X-5$ (nghìn đồng). Tính $E(Y)$ và $V(Y)$.', S(r'<p>$E(X)=\frac{4+16}2=10$, $V(X)=\frac{12^2}{12}=12$.</p>$$E(Y)=3\cdot10-5=25,\qquad V(Y)=3^2\cdot12=108.$$'), N(25,'$E(Y)$'), N(108,'$V(Y)$')),
 pt(r'Gọi $\bar X$ là thời gian phục vụ trung bình của 48 khách chọn ngẫu nhiên, độc lập. Dùng định lý giới hạn trung tâm, tính $P(9{,}2<\bar X<10{,}6)$.', S(r'<p>$n=48$ đủ lớn nên $\bar X$ xấp xỉ $N\big(10;\frac{12}{48}\big)=N(10;0.25)$, độ lệch chuẩn $0.5$:</p>$$P(9.2<\bar X<10.6)\approx\Phi(1.2)-\Phi(-1.6)=[[Phi(1.2)]]-[[Phi(-1.6)]]=[[Phi(1.2)-Phi(-1.6)]].$$'), N(Phi(1.2)-Phi(-1.6))), lv=2)
b2 = bai('Khối lượng mỗi kiện hàng là biến ngẫu nhiên có kỳ vọng 20 kg, độ lệch chuẩn 5 kg. Xe chở 100 kiện, khối lượng các kiện độc lập.',
 pt('Tính gần đúng xác suất tổng khối lượng vượt quá 2100 kg.', S(r'<p>Tổng $S$ có $E(S)=100\cdot20=2000$, $\sigma(S)=\sqrt{100}\cdot5=50$. Theo định lý giới hạn trung tâm:</p>$$P(S>2100)\approx1-\Phi\Big(\frac{2100-2000}{50}\Big)=1-\Phi(2)=[[1-Phi(2)]].$$'), N(1-Phi(2))),
 pt('Xe cần tải trọng tối thiểu bao nhiêu để xác suất quá tải không vượt quá 1%?', S(r'$$1-\Phi\Big(\frac{c-2000}{50}\Big)\le0.01\iff\frac{c-2000}{50}\ge2.326\iff c\ge2116.3\text{ (kg)}.$$'), N(2116.3,'kg',tol=1)), lv=2)
b3 = bai('Chiều cao (cm) của nam sinh một trường có phân phối chuẩn $N(170;\\,6^2)$. Chọn ngẫu nhiên 36 nam sinh.',
 pt('Tính xác suất chiều cao trung bình của mẫu lệch khỏi 170 cm không quá 1,5 cm.', S(r'<p>$\bar X\sim N\big(170;\frac{36}{36}\big)$, độ lệch chuẩn $\frac6{\sqrt{36}}=1$:</p>$$P(|\bar X-170|<1.5)=2\Phi(1.5)-1=[[2*Phi(1.5)-1]].$$'), N(2*Phi(1.5)-1)),
 pt('Cần chọn ít nhất bao nhiêu nam sinh để độ lệch đó không quá 1 cm với xác suất ít nhất 95%?', S(r'$$2\Phi\Big(\frac{1\cdot\sqrt n}6\Big)-1\ge0.95\iff\frac{\sqrt n}6\ge1.96\iff n\ge(1.96\cdot6)^2\approx[[(1.96*6)**2;2]].$$<p>Vậy $n_{\min}=139$.</p>'), Z(139,chk=next(n for n in range(1,999) if 2*Phi(sqrt(n)/6)-1>=.95))))
b4 = bai('Tỷ lệ hộ gia đình dùng điện mặt trời ở một địa phương là 20%. Khảo sát ngẫu nhiên 400 hộ, gọi $f$ là tỷ lệ mẫu.',
 pt('Tính gần đúng $P(0{,}17<f<0{,}22)$.', S(r'<p>$f$ xấp xỉ $N\Big(p;\frac{p(1-p)}n\Big)$, độ lệch chuẩn $\sqrt{\frac{0.2\cdot0.8}{400}}=0.02$:</p>$$P\approx\Phi\Big(\frac{0.02}{0.02}\Big)-\Phi\Big(\frac{-0.03}{0.02}\Big)=\Phi(1)-\Phi(-1.5)=[[Phi(1)-Phi(-1.5)]].$$'), N(Phi(1)-Phi(-1.5),tol=.02)))
b5 = bai('Hiệu suất của một tấm pin là biến ngẫu nhiên $X$ có hàm mật độ $f(x)=2x$ trên $(0;1)$, bằng 0 ở ngoài. Quan sát 72 tấm pin độc lập.',
 pt('Tính $E(X)$ và $V(X)$.', S(r'$$E(X)=\int_0^12x^2dx=\frac23,\quad E(X^2)=\int_0^12x^3dx=\frac12,\quad V(X)=\frac12-\frac49=\frac1{18}.$$'), N(2/3,'$E(X)$'), N(1/18,'$V(X)$',tol=.0005)),
 pt(r'Tính gần đúng xác suất hiệu suất trung bình của 72 tấm lớn hơn 0,7.', S(r'<p>$\sigma(\bar X)=\sqrt{\frac{1/18}{72}}=\frac1{36}$.</p>$$P(\bar X>0.7)\approx1-\Phi\Big(\frac{0.7-\frac23}{1/36}\Big)=1-\Phi(1.2)=[[1-Phi(1.2)]].$$'), N(1-Phi(1.2))), lv=2)
D.append(dang('d26','Trung bình mẫu và định lý giới hạn trung tâm',2,
 r'Đề nói đến <b>trung bình</b> $\bar X$ hoặc <b>tổng</b> của nhiều quan sát độc lập, cùng phân phối.',
 r'''<p>$X_1,\dots,X_n$ độc lập, cùng phân phối, $E(X_i)=\mu$, $V(X_i)=\sigma^2$. Khi $n$ lớn ($n\ge30$):</p>$$\bar X\approx N\Big(\mu;\frac{\sigma^2}n\Big),\qquad S=\sum X_i\approx N(n\mu;n\sigma^2).$$<ol><li>Tính $\mu,\sigma^2$ của <b>một</b> quan sát (từ phân phối gốc).</li><li>Suy ra độ lệch chuẩn của trung bình $\dfrac\sigma{\sqrt n}$, hoặc của tổng $\sigma\sqrt n$.</li><li>Chuẩn hoá và tra $\Phi$.</li></ol><p>Tỷ lệ mẫu là trường hợp riêng: $f\approx N\Big(p;\dfrac{p(1-p)}n\Big)$.</p>''',
 ['Dùng $\\sigma$ thay cho $\\sigma/\\sqrt n$ khi chuẩn hoá $\\bar X$.','Nhầm $V(3X-5)=3V(X)-5$.','Lẫn tổng với trung bình.'],
 [b1,b2,b3,b4,b5], de='Câu 2 MI2020 kỳ 2025.2: phân phối đều, biến đổi tuyến tính rồi áp dụng định lý giới hạn trung tâm.'))
