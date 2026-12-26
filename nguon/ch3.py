from lib import *
CO, KHONG = 'Có', 'Không'
D = []
class HC:
    """bảng phân phối đồng thời để đối chiếu"""
    def __init__(s, xs, ys, P):
        s.xs,s.ys,s.P=xs,ys,P; assert abs(sum(map(sum,P))-1)<1e-12
    def E(s,g): return sum(s.P[i][j]*g(x,y) for i,x in enumerate(s.xs) for j,y in enumerate(s.ys))
    def cov(s): return s.E(lambda x,y:x*y)-s.E(lambda x,y:x)*s.E(lambda x,y:y)
    def vx(s): return s.E(lambda x,y:x*x)-s.E(lambda x,y:x)**2
    def vy(s): return s.E(lambda x,y:y*y)-s.E(lambda x,y:y)**2
XY=r'$X\backslash Y$'
# ---------- 3.1
h=HC([0,1],[1,2,3],[[.1,.2,.1],[.15,.15,.3]]); rho=h.cov()/sqrt(h.vx()*h.vy())
b1 = bai('Cho $(X,Y)$ có bảng phân phối xác suất đồng thời:'+grid(XY,[1,2,3],[(0,[.1,.2,.1]),(1,[.15,.15,.3])]),
 pt('Lập bảng phân phối biên. $X$ và $Y$ có độc lập không?', S(r'<p>Cộng theo hàng: $P(X=0)=0.4$, $P(X=1)=0.6$. Cộng theo cột: $P(Y=1)=0.25$, $P(Y=2)=0.35$, $P(Y=3)=0.4$.</p><p>Chỉ cần một ô vi phạm: $P(X=0)P(Y=1)=0.4\cdot0.25=0.1$ khớp, nhưng $P(X=0)P(Y=2)=0.4\cdot0.35=0.14\ne0.2$. Vậy $X,Y$ <b>không độc lập</b>.</p>'), C([CO,KHONG],1,'Độc lập?')),
 pt(r'Tính $\mathrm{cov}(X,Y)$ và hệ số tương quan $\rho$.', S(r'$$E(X)=0.6,\quad E(Y)=0.25+0.7+1.2=2.15,\quad E(XY)=0.15+2\cdot0.15+3\cdot0.3=1.35.$$$$\mathrm{cov}(X,Y)=1.35-0.6\cdot2.15=0.06.$$$$V(X)=0.24,\quad V(Y)=0.25+4\cdot0.35+9\cdot0.4-2.15^2=[[h.vy()]],\quad\rho=\frac{0.06}{\sqrt{0.24\cdot[[h.vy()]]}}\approx[[rho]].$$'), N(.06,r'$\mathrm{cov}(X,Y)$',chk=h.cov()), N(rho,r'$\rho$')),
 pt(r'Tính $P(X=1\,|\,Y\ge2)$.', S(r'$$\frac{P(X=1,Y\ge2)}{P(Y\ge2)}=\frac{0.15+0.3}{0.75}=0.6.$$'), N(.6)))
G=lambda f:sum(f(x,y) for x in range(60) for y in range(60))
b2 = bai(r'Số yêu cầu bị từ chối trong một phút tại hai máy chủ là $X$ và $Y$, có hàm xác suất đồng thời $p(x,y)=c\Big(\dfrac13\Big)^{x+y}$ với $x,y\in\mathbb N$.',
 pt('Tìm $c$.', S(r'$$\sum_{x=0}^\infty\sum_{y=0}^\infty c\Big(\frac13\Big)^{x+y}=c\Big(\sum_{x=0}^\infty\frac1{3^x}\Big)^2=c\cdot\Big(\frac32\Big)^2=1\Rightarrow c=\frac49.$$'), N(4/9,'$c$',chk=1/G(lambda x,y:3.**-(x+y)))),
 pt('$X$ và $Y$ có độc lập không?', S(r'$$P(X=x)=\sum_{y=0}^\infty\frac49\cdot\frac1{3^{x+y}}=\frac49\cdot\frac32\cdot\frac1{3^x}=\frac23\Big(\frac13\Big)^x,$$<p>tương tự $P(Y=y)=\frac23(\frac13)^y$. Tích hai phân phối biên bằng $\frac49(\frac13)^{x+y}=p(x,y)$ với mọi $x,y$ nên $X,Y$ <b>độc lập</b>.</p>'), C([CO,KHONG],0,'Độc lập?')),
 pt('Tính xác suất có không quá 2 yêu cầu bị từ chối ở cả hai máy.', S(r'<p>Gom theo tổng $s=x+y$; mỗi $s$ có $s+1$ cặp $(x,y)$:</p>$$P(X+Y\le2)=\frac49\Big(1+\frac23+\frac39\Big)=\frac49\cdot2=\frac89\approx[[8/9]].$$'), N(8/9,chk=G(lambda x,y:4/9*3.**-(x+y) if x+y<=2 else 0))),
 pt('Tính $P(X=Y)$.', S(r'$$P(X=Y)=\sum_{k=0}^\infty\frac49\cdot\frac1{9^k}=\frac49\cdot\frac98=\frac12.$$'), N(.5,chk=G(lambda x,y:4/9*3.**-(x+y) if x==y else 0))), lv=2)
h=HC([1,2],[-1,0,1],[[.12,.1,.08],[.18,.3,.22]]); rho=h.cov()/sqrt(h.vx()*h.vy())
b3 = bai('Cho $(X,Y)$ có bảng phân phối đồng thời, trong đó $a,b$ là hằng số:'+grid(XY,[-1,0,1],[(1,['$0,12$','$a$','$0,08$']),(2,['$0,18$','$0,3$','$b$'])]),
 pt('Tìm $a$ và $b$ để $X,Y$ độc lập.', S(r'<p>Độc lập thì các hàng tỷ lệ với nhau: $\dfrac{0.12}{0.18}=\dfrac a{0.3}=\dfrac{0.08}b=\dfrac23$, suy ra $a=0.2$, $b=0.12$.</p><p>Thử lại tổng: $0.12+0.2+0.08+0.18+0.3+0.12=1$, thoả mãn.</p>'), N(.2,'$a$'), N(.12,'$b$')),
 pt(r'Với $a=0{,}1$, tính $\mathrm{cov}(X,Y)$ và $\rho$.', S(r'<p>Khi đó $b=1-0.78=0.22$. $P(X=1)=0.3$, $P(X=2)=0.7$; $P(Y=-1)=0.3$, $P(Y=0)=0.4$, $P(Y=1)=0.3$.</p>$$E(X)=1.7,\ E(Y)=0,\ E(XY)=-0.12+0.08-2\cdot0.18+2\cdot0.22=0.04\Rightarrow\mathrm{cov}(X,Y)=0.04.$$$$V(X)=0.21,\ V(Y)=0.6,\ \rho=\frac{0.04}{\sqrt{0.21\cdot0.6}}\approx[[rho]].$$'), N(.04,r'$\mathrm{cov}(X,Y)$',chk=h.cov()), N(rho,r'$\rho$')), lv=2)
h=HC([0,1,2],[0,1,2],[[0,2/15,1/15],[3/15,6/15,0],[3/15,0,0]])
b4 = bai('Hộp có 3 bi đỏ, 2 bi xanh, 1 bi vàng. Lấy ngẫu nhiên cùng lúc 2 bi. Gọi $X,Y$ là số bi đỏ và số bi xanh lấy được.',
 pt('Lập bảng phân phối đồng thời. Điền $P(X=1,Y=1)$.', S(r'<p>$P(X=x,Y=y)=\dfrac{C_3^xC_2^yC_1^{2-x-y}}{C_6^2}$ với $x+y\le2$ và $2-x-y\le1$:</p>')+grid(XY,[0,1,2],[(0,['$0$',r'$\frac2{15}$',r'$\frac1{15}$']),(1,[r'$\frac3{15}$',r'$\frac6{15}$','$0$']),(2,[r'$\frac3{15}$','$0$','$0$'])]), N(.4,'$P(X=1,Y=1)$')),
 pt(r'Tính $\mathrm{cov}(X,Y)$. Dấu của nó nói lên điều gì?', S(r'$$E(X)=2\cdot\frac36=1,\quad E(Y)=2\cdot\frac26=\frac23,\quad E(XY)=\frac6{15}=0.4.$$$$\mathrm{cov}(X,Y)=0.4-\frac23=-\frac4{15}\approx[[-4/15]].$$<p>Hiệp phương sai âm: lấy được nhiều bi đỏ thì số bi xanh có xu hướng ít đi.</p>'), N(-4/15,r'$\mathrm{cov}(X,Y)$',chk=h.cov())),
 pt('Biết không lấy được bi đỏ nào, tính số bi xanh trung bình.', S(r'<p>$P(X=0)=\frac3{15}$, nên $P(Y=1|X=0)=\frac23$, $P(Y=2|X=0)=\frac13$.</p>$$E(Y|X=0)=\frac23+2\cdot\frac13=\frac43\approx[[4/3]].$$'), N(4/3)), lv=2)
h=HC([10,20,30],[1,2,3],[[.15,.1,.05],[.1,.2,.1],[.05,.1,.15]])
b5 = bai('Gọi $X$ là số đơn bán được và $Y$ là chi phí quảng cáo (triệu đồng) trong một ngày của một cửa hàng, với bảng phân phối đồng thời:'+grid(XY,[1,2,3],[(10,[.15,.1,.05]),(20,[.1,.2,.1]),(30,[.05,.1,.15])]),
 pt('Tính số đơn bán trung bình trong những ngày chi 3 triệu đồng quảng cáo.', S(r'<p>$P(Y=3)=0.3$, phân phối có điều kiện của $X$: $\frac{0.05}{0.3},\frac{0.1}{0.3},\frac{0.15}{0.3}$.</p>$$E(X|Y=3)=\frac{10\cdot0.05+20\cdot0.1+30\cdot0.15}{0.3}=\frac7{0.3}\approx[[7/.3]].$$'), N(7/.3)),
 pt(r'Tính $\mathrm{cov}(X,Y)$.', S(r'$$E(X)=20,\ E(Y)=2,\ E(XY)=42\Rightarrow\mathrm{cov}(X,Y)=42-40=2.$$<p>Trong đó $E(XY)=1\cdot(1.5+2+1.5)+2\cdot(1+4+3)+3\cdot(0.5+2+4.5)=5+16+21=42$.</p>'), N(2,chk=h.cov())),
 pt('Lợi nhuận ngày là $Z=X-3Y$ (triệu đồng). Tính $E(Z)$ và $V(Z)$.', S(r'$$E(Z)=20-3\cdot2=14.$$<p>$X,Y$ không độc lập nên phải có thêm hiệp phương sai: $V(X)=60$, $V(Y)=0.6$,</p>$$V(Z)=V(X)+9V(Y)-2\cdot3\,\mathrm{cov}(X,Y)=60+5.4-12=53.4.$$'), N(14,'$E(Z)$'), N(53.4,'$V(Z)$',chk=h.E(lambda x,y:(x-3*y)**2)-14**2)), lv=3)
D.append(dang('d31','Biến ngẫu nhiên hai chiều rời rạc',3,
 'Đề cho bảng hai chiều, hoặc công thức $p(x,y)$ với $x,y$ nguyên.',
 r'''<ol><li><b>Phân phối biên:</b> cộng theo hàng để có $P(X=x)$, theo cột để có $P(Y=y)$.</li><li><b>Độc lập:</b> $p(x,y)=P(X=x)P(Y=y)$ với <i>mọi</i> ô. Muốn bác bỏ chỉ cần một ô sai.</li><li><b>Có điều kiện:</b> $P(X=x|Y=y)=\dfrac{p(x,y)}{P(Y=y)}$; $\ E(X|Y=y)=\sum_x xP(X=x|Y=y)$.</li><li>$\mathrm{cov}(X,Y)=E(XY)-E(X)E(Y)$; $\ \rho=\dfrac{\mathrm{cov}(X,Y)}{\sigma_X\sigma_Y}$.</li><li>$V(aX+bY)=a^2V(X)+b^2V(Y)+2ab\,\mathrm{cov}(X,Y)$.</li></ol><p>Dạng $p(x,y)=c\,q^{x+y}$: dùng tổng cấp số nhân $\sum_{k\ge0}q^k=\dfrac1{1-q}$ và gom theo tổng $s=x+y$ (có $s+1$ cặp).</p>''',
 ['Kết luận độc lập khi mới kiểm tra một ô.','Cho rằng $\\mathrm{cov}=0$ thì độc lập. Chỉ có chiều ngược lại đúng.','Quên số hạng hiệp phương sai trong $V(X-3Y)$.'],
 [b1,b2,b3,b4,b5], de='Câu 3 MI2020 kỳ 2025.1 (dạng $c\\,q^{x+y}$) và 2024.2 (tìm tham số để độc lập, không tương quan).'))
# ---------- 3.2
f=lambda x,y:2/3*(x+2*y)
b1 = bai(r'Cho $(X,Y)$ có hàm mật độ đồng thời $f(x,y)=k(x+2y)$ với $0<x<1$, $0<y<1$ và bằng 0 ở ngoài.',
 pt('Tìm $k$.', S(r'$$\int_0^1\!\!\int_0^1k(x+2y)\,dy\,dx=k\int_0^1(x+1)\,dx=\frac{3k}2=1\Rightarrow k=\frac23.$$'), N(2/3,'$k$',chk=1/dq(lambda x,y:x+2*y,0,1,lambda x:0,lambda x:1))),
 pt('Tìm các hàm mật độ biên. $X,Y$ có độc lập không?', S(r'$$f_X(x)=\int_0^1\frac23(x+2y)dy=\frac23(x+1),\ 0<x<1;\qquad f_Y(y)=\int_0^1\frac23(x+2y)dx=\frac{1+4y}3,\ 0<y<1.$$<p>$f_X(x)f_Y(y)=\frac29(x+1)(1+4y)\ne f(x,y)$ nên <b>không độc lập</b>.</p>'), C([CO,KHONG],1,'Độc lập?')),
 pt('Tính $P(X<Y)$.', S(r'<p>Miền $0<x<y<1$: lấy tích phân theo $x$ trước.</p>$$P=\frac23\int_0^1\!\!\int_0^y(x+2y)\,dx\,dy=\frac23\int_0^1\frac{5y^2}2dy=\frac59\approx[[5/9]].$$'), N(5/9,chk=dq(f,0,1,lambda x:x,lambda x:1))))
b2 = bai(r'Cho $(X,Y)$ có hàm mật độ đồng thời $f(x,y)=kxy$ khi $0<x<y<2$ và bằng 0 ở ngoài.',
 pt('Tìm $k$.', S(r'$$\int_0^2\!\!\int_0^ykxy\,dx\,dy=k\int_0^2\frac{y^3}2dy=2k=1\Rightarrow k=\frac12.$$'), N(.5,'$k$',chk=1/dq(lambda x,y:x*y,0,2,lambda x:x,lambda x:2))),
 pt(r'Tìm $E(X\,|\,Y=y)$ với $0<y<2$. Điền giá trị tại $y=1{,}5$.', S(r'<p>Mật độ biên: $f_Y(y)=\int_0^y\frac12xy\,dx=\frac{y^3}4$, $0<y<2$.</p>$$f(x|y)=\frac{f(x,y)}{f_Y(y)}=\frac{\frac12xy}{\frac14y^3}=\frac{2x}{y^2},\quad0<x<y.$$$$E(X|Y=y)=\int_0^yx\cdot\frac{2x}{y^2}dx=\frac{2y}3.$$<p>Tại $y=1.5$: $E(X|Y=1.5)=1$.</p>'), N(1,chk=quad(lambda x:x*x*1.5,0,1.5)/quad(lambda x:x*1.5,0,1.5))),
 pt(r'Tính $P(X<1\,|\,Y=1{,}5)$.', S(r'$$\int_0^1\frac{2x}{1.5^2}dx=\frac1{2.25}\approx[[1/2.25]].$$'), N(1/2.25)), lv=2)
b3 = bai(r'Điểm $(X,Y)$ phân phối đều trên miền tam giác $D=\{x>0,\ y>0,\ x+2y<4\}$.',
 pt('Viết hàm mật độ đồng thời. Điền giá trị của nó trên $D$.', S(r'<p>$D$ là tam giác vuông có hai cạnh góc vuông 4 và 2, diện tích $\frac12\cdot4\cdot2=4$. Vậy $f(x,y)=\frac14$ trên $D$, bằng 0 ở ngoài.</p>'), N(.25)),
 pt('Tính $P(X>Y)$.', S(r'<p>Phân phối đều nên xác suất bằng tỷ số diện tích. Miền $x>y$ trong $D$: $0<y<\frac43$, $y<x<4-2y$:</p>$$S=\int_0^{4/3}(4-3y)\,dy=\frac83,\qquad P=\frac{8/3}4=\frac23.$$'), N(2/3,chk=dq(lambda x,y:.25,0,4,lambda x:0,lambda x:min(x,(4-x)/2)))),
 pt('Tính $E(X)$.', S(r'$$f_X(x)=\int_0^{(4-x)/2}\frac14dy=\frac{4-x}8,\ 0<x<4;\qquad E(X)=\int_0^4x\cdot\frac{4-x}8dx=\frac43\approx[[4/3]].$$'), N(4/3,chk=dq(lambda x,y:x/4,0,4,lambda x:0,lambda x:(4-x)/2))), lv=2)
b4 = bai(r'Thời gian hoạt động $X,Y$ (năm) của hai linh kiện có hàm mật độ đồng thời $f(x,y)=6e^{-2x-3y}$ với $x>0,y>0$ và bằng 0 ở ngoài.',
 pt('$X,Y$ có độc lập không?', S(r'<p>$f_X(x)=\int_0^{\infty}6e^{-2x-3y}dy=2e^{-2x}$, $f_Y(y)=3e^{-3y}$. Tích bằng $f(x,y)$ nên $X,Y$ <b>độc lập</b>, có phân phối mũ với tham số 2 và 3.</p>'), C([CO,KHONG],0,'Độc lập?')),
 pt('Tính xác suất cả hai linh kiện đều hỏng trong năm đầu.', S(r'$$P(X<1,Y<1)=(1-e^{-2})(1-e^{-3})\approx[[1-exp(-2)]]\cdot[[1-exp(-3)]]\approx[[(1-exp(-2))*(1-exp(-3))]].$$'), N((1-exp(-2))*(1-exp(-3)))),
 pt('Tính xác suất linh kiện thứ nhất hỏng trước linh kiện thứ hai.', S(r'$$P(X<Y)=\int_0^\infty2e^{-2x}\Big(\int_x^\infty3e^{-3y}dy\Big)dx=\int_0^\infty2e^{-5x}dx=\frac25.$$'), N(.4,chk=quad(lambda x:2*exp(-5*x),0,40))), lv=2)
b5 = bai(r'Sai lệch đo được trên hai thiết bị, $X$ và $Y$, phân phối đều trên miền $D=\{0<x<3,\ 0<y<3,\ |x-y|<1\}$, tức là $f(x,y)=c$ trên $D$.',
 pt('Tìm $c$.', S(r'<p>Lấy hình vuông cạnh 3 trừ đi hai tam giác vuông cân cạnh 2 (phần $|x-y|\ge1$): $S_D=9-2\cdot\frac12\cdot2^2=5$. Vậy $c=\frac15$.</p>'), N(.2,'$c$',chk=1/dq(lambda x,y:1,0,3,lambda x:max(0,x-1),lambda x:min(3,x+1)))),
 pt('Tính $P(X+Y<2)$.', S(r'<p>Tam giác $x>0,y>0,x+y<2$ có diện tích 2. Phần nằm ngoài $D$ là hai tam giác nhỏ, ví dụ đỉnh $(1;0),(2;0),(\frac32;\frac12)$, mỗi cái diện tích $\frac12\cdot1\cdot\frac12=\frac14$.</p>$$P=\frac{2-2\cdot\frac14}5=0.3.$$'), N(.3,chk=.2*sum(integrate.quad(lambda x:max(0,min(2-x,x+1)-max(0,x-1)),a,b)[0] for a,b in ((0,.5),(.5,1),(1,1.5))))),
 pt(r'Tính $P(Y>1\,|\,X=0{,}5)$.', S(r'<p>Khi $X=0.5$, $Y$ phân phối đều trên $(0;1.5)$:</p>$$P(Y>1|X=0.5)=\frac{1.5-1}{1.5}=\frac13.$$'), N(1/3)), lv=3)
b6 = bai(r'Cho $(X,Y)$ có hàm mật độ $f(x,y)=x+y$ với $0<x<1,\ 0<y<1$, bằng 0 ở ngoài.',
 pt(r'Tính $E(X)$, $E(XY)$ và $\mathrm{cov}(X,Y)$.', S(r'$$E(X)=\int_0^1\!\!\int_0^1x(x+y)\,dy\,dx=\int_0^1\Big(x^2+\frac x2\Big)dx=\frac7{12}=E(Y).$$$$E(XY)=\int_0^1\!\!\int_0^1xy(x+y)\,dy\,dx=\int_0^1\Big(\frac{x^2}2+\frac x3\Big)dx=\frac13.$$$$\mathrm{cov}(X,Y)=\frac13-\frac{49}{144}=-\frac1{144}\approx[[-1/144]].$$'), N(7/12,'$E(X)$'), N(1/3,'$E(XY)$'), N(-1/144,r'$\mathrm{cov}(X,Y)$',tol=.0003)),
 pt(r'Tính hệ số tương quan.', S(r'$$E(X^2)=\int_0^1\Big(x^3+\frac{x^2}2\Big)dx=\frac5{12},\quad V(X)=V(Y)=\frac5{12}-\frac{49}{144}=\frac{11}{144},\quad\rho=\frac{-1/144}{11/144}=-\frac1{11}\approx[[-1/11]].$$'), N(-1/11,r'$\rho$',tol=.001,chk=-(1/144)/(quad(lambda x:x**3+x*x/2,0,1)-49/144))), lv=2)
D.append(dang('d32','Biến ngẫu nhiên hai chiều liên tục',3,
 'Đề cho $f(x,y)$ trên một miền phẳng, hoặc nói “phân phối đều trên miền $D$”.',
 r'''<ol><li><b>Vẽ miền</b> $D$ trước. Tìm hằng số từ $\iint_Df=1$. Phân phối đều: $f=\dfrac1{S_D}$ và xác suất là tỷ số diện tích.</li><li><b>Mật độ biên:</b> $f_X(x)=\int f(x,y)dy$, cận của $y$ phụ thuộc $x$ theo hình vẽ.</li><li><b>Độc lập</b> khi $f(x,y)=f_X(x)f_Y(y)$. Nếu miền $D$ không phải hình chữ nhật có cạnh song song với trục thì không độc lập.</li><li><b>Có điều kiện:</b> $f(y|x)=\dfrac{f(x,y)}{f_X(x)}$, $\ E(Y|X=x)=\int yf(y|x)dy$.</li></ol>''',
 ['Đặt cận tích phân 0 đến 1 cho cả hai biến dù miền là tam giác.','$E(Y|X=x)$ là một <b>hàm của $x$</b>. Nhớ ghi điều kiện của $x$.','Quên chia cho mật độ biên khi viết mật độ có điều kiện.'],
 [b1,b2,b3,b4,b5,b6], de='Câu 3 MI2020 kỳ 2024.1 (phân phối đều trên miền) và 2025.2 (miền tam giác, kỳ vọng có điều kiện).'))
