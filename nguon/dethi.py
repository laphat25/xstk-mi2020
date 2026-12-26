from tk import *
from hinh import mach
from itertools import product
CO, KHONG = 'Có', 'Không'
XY=r'$X\backslash Y$'
DE=[]
def cau(q,*p): return {'q':q,'p':list(p)}
def de(kieu, cs, t=(), phi=()):
    d=sum(p['d'] for c in cs for p in c['p']); assert abs(d-10)<1e-9,(len(DE)+1,d)
    DE.append({'id':f'de-{len(DE)+1}','ten':f'Đề {len(DE)+1}','kieu':kieu,'c':cs,
      't':[[k]+[t_(a,k) for a in (.05,.025,.01,.005)] for k in t],'phi':[[v(x,2),v(Phi(x))] for x in phi]})
A25='Cấu trúc 2025: 4 câu, câu 4 thống kê 4 điểm'; A24='Cấu trúc 2024: 5 câu, mỗi câu 2 điểm'
def he(f, ps):
    return [(st, math.prod((1-p) if s else p for s,p in zip(st,ps)), f(*st)) for st in product([0,1],repeat=len(ps))]

# ===== Đề 1
R=he(lambda a,b,c,d:a and ((b and c) or d),[.02,.05,.05,.1]); pH=.98*.99025
c1=cau('Nước được bơm từ M đến N qua các van A, B, C, D như hình vẽ. Các van hoạt động độc lập; xác suất hỏng của A là 0,02; của B và C cùng là 0,05; của D là 0,1.'+mach([['B','C'],['D']],['A']),
 pt('Tính xác suất hệ thống hoạt động (nước đến được N).', S(r'<p>Gọi $A,B,C,D$ là biến cố van tương ứng hoạt động tốt, $H$: “hệ hoạt động”; các van độc lập. Nhánh B–C nối tiếp tốt với xác suất $0.95^2=0.9025$, nhánh D tốt với xác suất $0.9$. Cụm song song tốt với xác suất $1-(1-0.9025)\cdot0.1=[[.99025;5]]$. Van A nối tiếp với cụm này:</p>$$P(H)=0.98\cdot[[.99025;5]]\approx[[pH]].$$'),N(pH,chk=sum(p for s,p,o in R if o))),
 pt('Biết hệ thống không hoạt động, tính xác suất van A hỏng.', S(r'<p>A hỏng thì chắc chắn hệ ngừng, nên $P(\bar A\bar H)=P(\bar A)=0.02$.</p>$$P(\bar A|\bar H)=\frac{0.02}{1-[[pH;6]]}=\frac{0.02}{[[1-pH;6]]}\approx[[.02/(1-pH)]].$$'),N(.02/(1-pH),chk=sum(p for s,p,o in R if not o and not s[0])/sum(p for s,p,o in R if not o))))
g=lambda x:.75*x*x*(2-x)
c2=cau(r'Thời gian phản hồi (giây) của một máy chủ là biến ngẫu nhiên $X$ có hàm mật độ $f(x)=kx^2(2-x)$ với $0<x<2$ và $f(x)=0$ với $x$ khác.',
 pt('Tính thời gian phản hồi trung bình.', S(r'$$\int_0^2k(2x^2-x^3)dx=k\Big(\frac{16}3-4\Big)=\frac{4k}3=1\Rightarrow k=\frac34.$$$$E(X)=\frac34\int_0^2(2x^3-x^4)dx=\frac34\Big(8-\frac{32}5\Big)=1.2\text{ (giây)}.$$'),N(1.2,chk=quad(lambda x:x*g(x),0,2))),
 pt('Trong 1000 yêu cầu gửi đến, khả năng cao nhất có bao nhiêu yêu cầu được phản hồi trong vòng dưới 1 giây?', S(r'$$p=P(X<1)=\frac34\Big(\frac23-\frac14\Big)=0.3125.$$<p>Số yêu cầu được phản hồi dưới 1 giây $Y\sim B(1000;0.3125)$. Mốt:</p>$$1001\cdot0.3125-1\le\mathrm{Mod}(Y)\le1001\cdot0.3125\iff311.8125\le\mathrm{Mod}(Y)\le312.8125.$$<p>Vậy khả năng cao nhất có $312$ yêu cầu.</p>'),Z(312,chk=max(range(1001),key=lambda k:stats.binom.pmf(k,1000,quad(g,0,1))))))
G=lambda f:sum(f(x,y) for x in range(70) for y in range(70))
c3=cau(r'Gọi $X,Y$ là số lỗi phát hiện được trong ngày ở hai phân hệ của một phần mềm, có hàm xác suất đồng thời $$p(x,y)=\frac{25}{36}\Big(\frac16\Big)^{x+y},\quad x,y\in\mathbb N.$$',
 pt('$X$ và $Y$ có độc lập không? Vì sao?', S(r'$$P(X=x)=\frac{25}{36}\cdot\frac1{6^x}\sum_{y=0}^\infty\frac1{6^y}=\frac{25}{36}\cdot\frac65\cdot\frac1{6^x}=\frac56\Big(\frac16\Big)^x;\quad\text{tương tự }P(Y=y)=\frac56\Big(\frac16\Big)^y.$$<p>$P(X=x)P(Y=y)=\frac{25}{36}(\frac16)^{x+y}=p(x,y)$ với mọi $x,y\in\mathbb N$. Vậy $X,Y$ <b>độc lập</b>.</p>'),C([CO,KHONG],0,'Độc lập?')),
 pt('Tính xác suất trong ngày có ít hơn 3 lỗi ở cả hai phân hệ.', S(r'$$P(X+Y<3)=\frac{25}{36}\Big(1+\frac26+\frac3{36}\Big)=\frac{25}{36}\cdot\frac{17}{12}\approx[[425/432]].$$<p>Các hệ số 1, 2, 3 là số cặp $(x,y)$ có tổng 0, 1, 2.</p>'),N(425/432,chk=G(lambda x,y:25/36*6.**-(x+y) if x+y<3 else 0),tol=.0006)))
M=Mau([(40,50),(50,60),(60,70),(70,80)],[12,30,38,20],'phút')
c4=cau('Đo thời gian sạc đầy pin (phút) của 100 điện thoại thuộc một dòng máy mới:'+M.bang('Thời gian (phút)','Số máy')+'<p>Dùng giá trị giữa mỗi khoảng làm đại diện.</p>',
 ktc_mean(M.n,M.m,M.s,.95,'phút','thời gian sạc đầy trung bình',dau=M.dt()),
 ktc_prop(100,42,.98,'tỷ lệ máy sạc đầy trong dưới 60 phút',dau='<p>Số máy sạc đầy trong dưới 60 phút: $12+30=42$.</p>'),
 co_mau_mean(M.s,1.5,.99,'phút','thời gian sạc trung bình'),
 kd_mean(M.n,M.m,M.s,60,'>',.05,'thời gian sạc đầy trung bình','có cơ sở cho rằng thời gian sạc trung bình lớn hơn 60 phút','chưa có cơ sở cho rằng thời gian sạc trung bình lớn hơn 60 phút',q='Có ý kiến cho rằng thời gian sạc đầy trung bình lớn hơn 60 phút. Hãy kết luận với mức ý nghĩa 5%.'))
de(A25,[c1,c2,c3,c4])

# ===== Đề 2
a_,b_=.06*.95**2,.94*.08**2
c1=cau('Trong kho có 6% bo mạch bị lỗi. Một máy kiểm tra báo “lỗi” với xác suất 95% nếu bo mạch bị lỗi, và báo “lỗi” nhầm với xác suất 8% nếu bo mạch tốt.',
 pt('Lấy ngẫu nhiên một bo mạch. Tính xác suất máy báo “lỗi”.', S(r'<p>Gọi $L$: “bo mạch lỗi”, $B$: “máy báo lỗi”. $\{L,\bar L\}$ là hệ đầy đủ.</p>$$P(B)=0.06\cdot0.95+0.94\cdot0.08=0.057+0.0752=0.1322.$$'),N(.1322)),
 pt('Một bo mạch được kiểm tra hai lần độc lập và cả hai lần máy đều báo “lỗi”. Tính xác suất bo mạch đó thực sự bị lỗi.', S(r'$$P(B_1B_2)=0.06\cdot0.95^2+0.94\cdot0.08^2=[[a_;6]]+[[b_;6]]=[[a_+b_;6]].$$$$P(L|B_1B_2)=\frac{[[a_;6]]}{[[a_+b_;6]]}\approx[[a_/(a_+b_)]].$$'),N(a_/(a_+b_))))
c2=cau(r'Thời gian chờ thang máy (phút) là biến ngẫu nhiên $X$ có phân phối đều trên đoạn $[1;7]$.',
 pt(r'Đặt $Y=5-2X$. Tính $E(Y)$ và $V(Y)$.', S(r'$$E(X)=\frac{1+7}2=4,\quad V(X)=\frac{(7-1)^2}{12}=3.$$$$E(Y)=5-2\cdot4=-3,\qquad V(Y)=(-2)^2\cdot3=12.$$'),N(-3,'$E(Y)$'),N(12,'$V(Y)$')),
 pt(r'Gọi $\bar X$ là thời gian chờ trung bình của 75 lượt đi chọn ngẫu nhiên, độc lập. Dùng định lý giới hạn trung tâm, tính $P(3{,}7<\bar X<4{,}3)$.', S(r'<p>$n=75$ lớn nên $\bar X$ xấp xỉ $N\big(4;\frac3{75}\big)=N(4;0.04)$, $\sigma_{\bar X}=0.2$.</p>$$P(3.7<\bar X<4.3)\approx\Phi(1.5)-\Phi(-1.5)=2\cdot[[Phi(1.5)]]-1=[[2*Phi(1.5)-1]].$$'),N(2*Phi(1.5)-1)))
c3=cau(r'Cho $(X,Y)$ có hàm mật độ đồng thời $f(x,y)=ky$ khi $0<x<y<3$ và $f(x,y)=0$ khi trái lại.',
 pt('Tìm hằng số $k$.', S(r'$$\int_0^3\!\!\int_0^yky\,dx\,dy=k\int_0^3y^2dy=9k=1\Rightarrow k=\frac19.$$'),N(1/9,'$k$',chk=1/dq(lambda x,y:y,0,3,lambda x:x,lambda x:3))),
 pt(r'Tính $E(Y\,|\,X=x)$ với $0<x<3$. Điền giá trị tại $x=1$.', S(r'$$f_X(x)=\int_x^3\frac y9dy=\frac{9-x^2}{18},\ 0<x<3;\qquad f(y|x)=\frac{y/9}{(9-x^2)/18}=\frac{2y}{9-x^2},\ x<y<3.$$$$E(Y|X=x)=\int_x^3\frac{2y^2}{9-x^2}dy=\frac{2(27-x^3)}{3(9-x^2)}.$$<p>Tại $x=1$: $\dfrac{2\cdot26}{3\cdot8}=\dfrac{13}6\approx[[13/6]]$.</p>'),N(13/6,'Tại $x=1$',chk=quad(lambda y:y*y,1,3)/quad(lambda y:y,1,3))))
M=Mau([45,47,49,51,53,55],[8,17,26,25,15,9],'gam')
c4=cau('Cân thử 100 bánh quy do một dây chuyền sản xuất:'+M.bang('Khối lượng (gam)','Số bánh')+'<p>Bánh có khối lượng lớn hơn 51 gam được xếp loại A.</p>',
 ktc_mean(M.n,M.m,M.s,.95,'gam','khối lượng trung bình của bánh',dau=M.dt(),dang2='tren',q='Với độ tin cậy 95%, xác định cận trên của khoảng tin cậy một phía cho khối lượng trung bình của bánh.'),
 co_mau_prop(100,24,.05,.95,'tỷ lệ bánh loại A',them=True,q='Với độ tin cậy 95%, cần cân thêm bao nhiêu bánh để khoảng tin cậy đối xứng cho tỷ lệ bánh loại A có sai số không quá 0,05?',dau='<p>Số bánh loại A (trên 51 gam): $15+9=24$.</p>'),
 kd_mean(M.n,M.m,M.s,49,'>',.01,'khối lượng trung bình của bánh','có cơ sở cho rằng khối lượng trung bình lớn hơn 49 gam','chưa có cơ sở cho rằng khối lượng trung bình lớn hơn 49 gam',q='Có ý kiến cho rằng khối lượng trung bình của bánh lớn hơn 49 gam. Hãy kết luận với mức ý nghĩa 1%.'),
 kd_prop(100,24,.3,'!=',.05,'tỷ lệ bánh loại A','tỷ lệ bánh loại A khác 30%','chưa đủ cơ sở bác bỏ rằng tỷ lệ bánh loại A bằng 30%',q='Với mức ý nghĩa 5%, có thể coi tỷ lệ bánh loại A là 30% hay không?'))
de(A25,[c1,c2,c3,c4],phi=[1,1.5,2])

# ===== Đề 3
c1=cau('Khảo sát cách đến trường của sinh viên: 60% có đi xe buýt, 25% có đi xe đạp, 8% có đi xe đạp nhưng không đi xe buýt. Chọn ngẫu nhiên một sinh viên.',
 pt('Tính xác suất người này không dùng cả hai loại phương tiện.', S(r'<p>Gọi $A$: “đi xe buýt”, $B$: “đi xe đạp”. $P(\bar AB)=0.08$ nên $P(A+B)=P(A)+P(\bar AB)=0.68$.</p>$$P(\bar A\bar B)=1-0.68=0.32.$$'),N(.32,chk=1-(.6+.25-.17))),
 pt('Biết người này có đi xe đạp, tính xác suất người đó cũng đi xe buýt.', S(r'$$P(AB)=P(B)-P(\bar AB)=0.17,\qquad P(A|B)=\frac{0.17}{0.25}=0.68.$$'),N(.68)))
c2=cau(r'Tuổi thọ (nghìn giờ) của một loại đèn là biến ngẫu nhiên $X$ có hàm mật độ $f(x)=\dfrac k{x^3}$ với $x\ge2$ và $f(x)=0$ với $x<2$.',
 pt('Tìm $k$ và tuổi thọ trung bình của đèn.', S(r'$$\int_2^{+\infty}\frac k{x^3}dx=\frac k8=1\Rightarrow k=8;\qquad E(X)=\int_2^{+\infty}\frac8{x^2}dx=4\text{ (nghìn giờ)}.$$'),N(8,'$k$'),N(4,'$E(X)$',chk=quad(lambda x:8/x**2,2,math.inf))),
 pt('Lắp 5 đèn hoạt động độc lập. Tính xác suất có ít nhất 2 đèn có tuổi thọ trên 4 nghìn giờ.', S(r'$$p=P(X>4)=\int_4^{+\infty}\frac8{x^3}dx=\frac4{16}=0.25.$$$$P=1-0.75^5-5\cdot0.25\cdot0.75^4\approx1-[[.75**5]]-[[1.25*.75**4]]=[[1-.75**5-1.25*.75**4]].$$'),N(1-.75**5-1.25*.75**4,chk=stats.binom.sf(1,5,.25))))
rho=.025/sqrt(.25*1.1875)
c3=cau('Cho $(X,Y)$ có bảng phân phối xác suất đồng thời, $a$ và $b$ là hằng số:'+grid(XY,[1,2,4],[(0,['$0,1$','$a$','$0,1$']),(1,['$0,15$','$b$','$0,15$'])]),
 pt('Tìm $a,b$ để $X$ và $Y$ độc lập.', S(r'<p>Tổng bằng 1 nên $a+b=0.5$. Độc lập thì hai hàng tỷ lệ: $\dfrac ab=\dfrac{0.1}{0.15}=\dfrac23$. Suy ra $a=0.2$, $b=0.3$. Khi đó mọi ô đều thoả mãn $p(x,y)=P(X=x)P(Y=y)$.</p>'),N(.2,'$a$'),N(.3,'$b$')),
 pt(r'Với $a=0{,}3$, tính hệ số tương quan của $X$ và $Y$.', S(r'<p>$b=0.2$; $P(X=0)=P(X=1)=0.5$; $P(Y=1)=0.25$, $P(Y=2)=0.5$, $P(Y=4)=0.25$.</p>$$E(X)=0.5,\ E(Y)=2.25,\ E(XY)=0.15+0.4+0.6=1.15,\ \mathrm{cov}=1.15-1.125=0.025.$$$$V(X)=0.25,\ V(Y)=6.25-2.25^2=1.1875,\quad\rho=\frac{0.025}{\sqrt{0.25\cdot1.1875}}\approx[[rho]].$$'),N(rho,r'$\rho$',tol=.0008)))
M=Mau([(20,25),(25,30),(30,35),(35,40),(40,45)],[14,28,41,25,12],'triệu đồng')
c4=cau('Doanh thu ngày (triệu đồng) của 120 cửa hàng trong một chuỗi bán lẻ:'+M.bang('Doanh thu (triệu đồng)','Số cửa hàng')+'<p>Cửa hàng có doanh thu từ 35 triệu đồng trở lên được xếp loại tốt.</p>',
 ktc_mean(M.n,M.m,M.s,.99,'triệu đồng','doanh thu trung bình một ngày',dau=M.dt(),dang2='duoi'),
 ktc_prop(120,37,.95,'tỷ lệ cửa hàng xếp loại tốt',dau='<p>Số cửa hàng loại tốt: $25+12=37$.</p>'),
 co_mau_prop(120,37,.06,.96,'tỷ lệ cửa hàng loại tốt'),
 kd_mean(M.n,M.m,M.s,33,'!=',.05,'doanh thu trung bình một ngày','doanh thu trung bình khác 33 triệu đồng','chưa đủ cơ sở bác bỏ rằng doanh thu trung bình là 33 triệu đồng',q='Với mức ý nghĩa 5%, có thể coi doanh thu trung bình một ngày là 33 triệu đồng không?'))
de(A25,[c1,c2,c3,c4])

# ===== Đề 4
R=he(lambda a,b,c,d:(a and b) or c or d,[.1,.1,.2,.3])
c1=cau('Dữ liệu truyền từ M đến N qua ba đường song song như hình vẽ. Các thiết bị hoạt động độc lập; xác suất hỏng của A và B cùng là 0,1; của C là 0,2; của D là 0,3.'+mach([['A','B'],['C'],['D']]),
 pt('Tính xác suất dữ liệu truyền được từ M đến N.', S(r'<p>Gọi $H$: “dữ liệu truyền được từ M đến N”. Các thiết bị độc lập. Đường A–B thông với xác suất $0.9^2=0.81$, bị gián đoạn với xác suất $0.19$. Hệ hỏng khi cả ba đường cùng gián đoạn:</p>$$P(H)=1-0.19\cdot0.2\cdot0.3=1-0.0114=0.9886.$$'),N(.9886,chk=sum(p for s,p,o in R if o),tol=.0005)),
 pt('Biết dữ liệu truyền được, tính xác suất chỉ có đường A–B hoạt động.', S(r'$$P=\frac{0.81\cdot0.2\cdot0.3}{0.9886}=\frac{0.0486}{0.9886}\approx[[.0486/.9886]].$$'),N(.0486/.9886,tol=.0006,chk=sum(p for s,p,o in R if s==(1,1,0,0))/.9886)))
c2=cau('Đường kính (mm) của một loại chốt có phân phối chuẩn. Có 2,28% số chốt nhỏ hơn 9,3 mm và 6,68% số chốt lớn hơn 10,7 mm.',
 pt(r'Tìm kỳ vọng $\mu$ và độ lệch chuẩn $\sigma$ của đường kính.', S(r'<p>Theo bảng: $\Phi(2)=0.9772$ nên $\Phi(-2)=0.0228$; $\Phi(1.5)=0.9332=1-0.0668$.</p>$$\frac{9.3-\mu}\sigma=-2,\quad\frac{10.7-\mu}\sigma=1.5\Rightarrow3.5\sigma=1.4\Rightarrow\sigma=0.4,\ \mu=10.1.$$'),N(10.1,r'$\mu$'),N(.4,r'$\sigma$')),
 pt(r'Lấy ngẫu nhiên 64 chốt. Tính xác suất đường kính trung bình của chúng nằm trong khoảng từ 10,0 đến 10,15 mm.', S(r'<p>$\bar X\sim N\Big(10.1;\dfrac{0.4^2}{64}\Big)$, $\sigma_{\bar X}=0.05$.</p>$$P(10<\bar X<10.15)=\Phi(1)-\Phi(-2)=[[Phi(1)]]-[[Phi(-2)]]=[[Phi(1)-Phi(-2)]].$$'),N(Phi(1)-Phi(-2))))
c3=cau(r'Điểm $(X,Y)$ phân phối đều trên miền $D=\{0<x<2,\ 0<y<x^2\}$, tức là $f(x,y)=c$ trên $D$ và bằng 0 ở ngoài.',
 pt('Tìm $c$ và hàm mật độ biên của $X$. Điền $c$.', S(r'$$S_D=\int_0^2x^2dx=\frac83\Rightarrow c=\frac38;\qquad f_X(x)=\int_0^{x^2}\frac38dy=\frac{3x^2}8,\ 0<x<2.$$'),N(3/8,'$c$')),
 pt('Tính $P(Y<1)$.', S(r'<p>Phần của $D$ nằm dưới $y=1$: với $0<x<1$ lấy hết $0<y<x^2$; với $1<x<2$ lấy $0<y<1$:</p>$$P(Y<1)=\frac38\Big(\int_0^1x^2dx+\int_1^2dx\Big)=\frac38\Big(\frac13+1\Big)=0.5.$$'),N(.5,chk=3/8*quad(lambda x:min(1,x*x),0,2))))
M=Mau([12,13,14,15,16,17],[10,24,42,38,24,12],'phút')
c4=cau('Thời gian hoàn thành một công đoạn (phút) của 150 công nhân:'+M.bang('Thời gian (phút)','Số công nhân')+'<p>Công nhân hoàn thành trong không quá 13 phút được khen thưởng.</p>',
 ktc_mean(M.n,M.m,M.s,.99,'phút','thời gian hoàn thành trung bình',dau=M.dt()),
 ktc_prop(150,34,.95,'tỷ lệ công nhân được khen thưởng',dang2='tren',dau='<p>Số công nhân được khen thưởng: $10+24=34$.</p>'),
 co_mau_mean(M.s,.2,.98,'phút','thời gian hoàn thành trung bình'),
 kd_prop(150,34,.18,'>',.05,'tỷ lệ công nhân được khen thưởng','tỷ lệ công nhân được khen thưởng cao hơn 18%','chưa đủ cơ sở cho rằng tỷ lệ công nhân được khen thưởng cao hơn 18%',q='Với mức ý nghĩa 5%, có thể cho rằng tỷ lệ công nhân được khen thưởng cao hơn 18% không?'))
de(A25,[c1,c2,c3,c4],phi=[1,1.5,2,2.5])

# ===== Đề 5
w=[.4*.02**2,.35*.04**2,.25*.06**2]
c1=cau('Một nhà máy nhập linh kiện của ba nhà cung cấp I, II, III với tỷ lệ 40%, 35%, 25%. Tỷ lệ linh kiện lỗi của ba nhà cung cấp lần lượt là 2%, 4%, 6%. Mỗi thùng chỉ chứa linh kiện của một nhà cung cấp.',
 pt('Lấy ngẫu nhiên một thùng rồi lấy ra một linh kiện. Tính xác suất linh kiện đó bị lỗi.', S(r'<p>Gọi $H_i$: “thùng của nhà cung cấp $i$” ($i=1,\ 2,\ 3$), $L$: “linh kiện lấy ra bị lỗi”. $\{H_1,H_2,H_3\}$ là hệ đầy đủ.</p>$$P(L)=0.4\cdot0.02+0.35\cdot0.04+0.25\cdot0.06=0.008+0.014+0.015=0.037.$$'),N(.037)),
 pt('Lấy ngẫu nhiên một thùng rồi kiểm tra 2 linh kiện (coi như độc lập) thì cả hai đều lỗi. Tính xác suất thùng đó của nhà cung cấp III.', S(r'<p>Gọi $A$: “cả hai linh kiện lỗi”. Trong mỗi thùng, xác suất này là bình phương tỷ lệ lỗi:</p>$$P(A)=0.4\cdot0.02^2+0.35\cdot0.04^2+0.25\cdot0.06^2=0.00016+0.00056+0.0009=0.00162.$$$$P(H_3|A)=\frac{0.0009}{0.00162}=\frac59\approx[[5/9]].$$'),N(5/9,chk=w[2]/sum(w))))
c2=cau(r'Sai số của một phép đo (mm) là biến ngẫu nhiên $X$ có hàm mật độ $f(x)=k(1-x^2)$ với $-1<x<1$ và bằng 0 ở ngoài.',
 pt('Tính $E(X)$ và $V(X)$.', S(r'$$k\int_{-1}^1(1-x^2)dx=\frac{4k}3=1\Rightarrow k=\frac34.$$<p>$f$ là hàm chẵn nên $E(X)=0$.</p>$$V(X)=E(X^2)=\frac34\cdot2\int_0^1(x^2-x^4)dx=\frac32\Big(\frac13-\frac15\Big)=0.2.$$'),N(0,'$E(X)$'),N(.2,'$V(X)$',chk=quad(lambda x:.75*x*x*(1-x*x),-1,1))),
 pt('Trong 500 lần đo độc lập, số lần đo có sai số tuyệt đối nhỏ hơn 0,5 mm có khả năng nhất là bao nhiêu?', S(r'$$p=P(|X|<0.5)=\frac32\int_0^{0.5}(1-x^2)dx=\frac32\Big(0.5-\frac1{24}\Big)=0.6875.$$$$501\cdot0.6875=344.4375\Rightarrow343.4375\le\mathrm{Mod}\le344.4375\Rightarrow\mathrm{Mod}=344.$$'),Z(344,chk=max(range(501),key=lambda k:stats.binom.pmf(k,500,.6875)))))
c3=cau(r'Cho $(X,Y)$ có hàm xác suất đồng thời $p(x,y)=k\Big(\dfrac12\Big)^x\Big(\dfrac14\Big)^y$ với $x,y\in\mathbb N$.',
 pt('Tìm $k$. $X$ và $Y$ có độc lập không?', S(r'$$k\sum_{x=0}^\infty\frac1{2^x}\sum_{y=0}^\infty\frac1{4^y}=k\cdot2\cdot\frac43=1\Rightarrow k=\frac38.$$$$P(X=x)=\frac38\cdot\frac43\cdot\frac1{2^x}=\frac12\Big(\frac12\Big)^x,\quad P(Y=y)=\frac38\cdot2\cdot\frac1{4^y}=\frac34\Big(\frac14\Big)^y.$$<p>Tích bằng $p(x,y)$ với mọi $x,y$ nên $X,Y$ <b>độc lập</b>.</p>'),N(3/8,'$k$',chk=1/G(lambda x,y:2.**-x*4.**-y)),C([CO,KHONG],0,'Độc lập?')),
 pt('Tính $P(X<Y)$.', S(r'<p>Với mỗi $x$: $P(Y>x)=\sum_{y=x+1}^\infty\frac34\cdot\frac1{4^y}=\frac1{4^{x+1}}$. Do độc lập:</p>$$P(X<Y)=\sum_{x=0}^\infty\frac1{2^{x+1}}\cdot\frac1{4^{x+1}}=\sum_{x=0}^\infty\frac1{8^{x+1}}=\frac17\approx[[1/7]].$$'),N(1/7,chk=G(lambda x,y:3/8*2.**-x*4.**-y if x<y else 0))))
M=Mau([(0,2),(2,4),(4,6),(6,8),(8,10)],[9,23,36,22,10],'km')
c4=cau('Quãng đường đi làm mỗi ngày (km) của 100 nhân viên một công ty:'+M.bang('Quãng đường (km)','Số nhân viên')+'<p>Nhân viên đi từ 6 km trở lên được hỗ trợ tiền xăng.</p>',
 ktc_mean(M.n,M.m,M.s,.95,'km','quãng đường đi làm trung bình',dau=M.dt()),
 co_mau_prop(100,32,.07,.98,'tỷ lệ nhân viên được hỗ trợ',them=True,q='Với độ tin cậy 98%, cần khảo sát thêm bao nhiêu nhân viên để sai số khi ước lượng tỷ lệ nhân viên được hỗ trợ không quá 0,07?',dau='<p>Số nhân viên được hỗ trợ: $22+10=32$.</p>'),
 kd_mean(M.n,M.m,M.s,5.5,'<',.05,'quãng đường đi làm trung bình','quãng đường trung bình nhỏ hơn 5,5 km','chưa đủ cơ sở cho rằng quãng đường trung bình nhỏ hơn 5,5 km',q='Với mức ý nghĩa 5%, có thể cho rằng quãng đường đi làm trung bình nhỏ hơn 5,5 km không?'),
 kd_prop(100,32,.4,'<',.01,'tỷ lệ nhân viên được hỗ trợ tiền xăng','tỷ lệ nhân viên được hỗ trợ thấp hơn 40%','chưa đủ cơ sở cho rằng tỷ lệ nhân viên được hỗ trợ thấp hơn 40%',q='Với mức ý nghĩa 1%, có thể cho rằng tỷ lệ nhân viên được hỗ trợ thấp hơn 40% không?'))
de(A25,[c1,c2,c3,c4])

# ===== Đề 6
c1=cau('Một người có 4 viên đạn, bắn lần lượt từng viên vào bia cho đến khi trúng đủ 2 viên hoặc hết đạn thì dừng. Xác suất trúng của mỗi viên là 0,6, các lần bắn độc lập.',
 pt('Tính xác suất người đó dừng sau đúng 3 lần bắn.', S(r'<p>Các lần bắn độc lập, mỗi lần trúng với xác suất $0.6$. Dừng sau đúng 3 lần khi viên thứ ba trúng và trong hai viên đầu có đúng một viên trúng:</p>$$P=C_2^1\cdot0.6\cdot0.4\cdot0.6=0.288.$$'),N(.288)),
 pt('Biết người đó đã bắn trúng đủ 2 viên, tính xác suất người đó dùng hết 4 viên đạn.', S(r'<p>Trúng đủ 2 viên sau 2, 3 hoặc 4 lần bắn:</p>$$0.6^2+0.288+C_3^1\cdot0.6\cdot0.4^2\cdot0.6=0.36+0.288+0.1728=0.8208.$$$$P=\frac{0.1728}{0.8208}=\frac4{19}\approx[[4/19]].$$'),N(4/19,chk=.1728/stats.binom.sf(1,4,.6))))
c2=cau('Thời gian một cuộc gọi tư vấn (phút) có phân phối mũ với trung bình 8 phút.',
 pt('Tính xác suất một cuộc gọi kéo dài hơn 10 phút. Nếu cuộc gọi đã kéo dài 5 phút, tính xác suất nó kéo dài hơn 15 phút.', S(r'<p>$\lambda=\frac18$, $P(X>x)=e^{-x/8}$.</p>$$P(X>10)=e^{-1.25}\approx[[exp(-1.25)]].$$$$P(X>15|X>5)=\frac{e^{-15/8}}{e^{-5/8}}=e^{-1.25}\approx[[exp(-1.25)]]\ \text{(tính không nhớ)}.$$'),N(exp(-1.25),'$P(X>10)$'),N(exp(-1.25),r'$P(X>15|X>5)$')),
 pt('Chọn ngẫu nhiên 64 cuộc gọi. Dùng định lý giới hạn trung tâm, tính xác suất thời gian trung bình của chúng nằm trong khoảng từ 7 đến 9,5 phút.', S(r'<p>Phân phối mũ có $E(X)=8$, $\sigma(X)=8$ nên $\sigma_{\bar X}=\frac8{\sqrt{64}}=1$.</p>$$P(7<\bar X<9.5)\approx\Phi(1.5)-\Phi(-1)=[[Phi(1.5)]]-[[Phi(-1)]]=[[Phi(1.5)-Phi(-1)]].$$'),N(Phi(1.5)-Phi(-1))))
c3=cau(r'Cho $(X,Y)$ có hàm mật độ đồng thời $f(x,y)=k(x+y)$ khi $0<y<x<1$ và bằng 0 khi trái lại.',
 pt('Tìm hằng số $k$.', S(r'$$\int_0^1\!\!\int_0^xk(x+y)\,dy\,dx=k\int_0^1\frac{3x^2}2dx=\frac k2=1\Rightarrow k=2.$$'),N(2,'$k$',chk=1/dq(lambda x,y:x+y,0,1,lambda x:0,lambda x:x))),
 pt(r'Tính $E(Y\,|\,X=x)$ với $0<x<1$. Điền giá trị tại $x=0{,}9$.', S(r'$$f_X(x)=\int_0^x2(x+y)dy=3x^2,\qquad f(y|x)=\frac{2(x+y)}{3x^2},\ 0<y<x.$$$$E(Y|X=x)=\int_0^x\frac{2y(x+y)}{3x^2}dy=\frac2{3x^2}\Big(\frac{x^3}2+\frac{x^3}3\Big)=\frac{5x}9.$$<p>Tại $x=0.9$: $E(Y|X=0.9)=0.5$.</p>'),N(.5,'Tại $x=0{,}9$',chk=quad(lambda y:y*(.9+y),0,.9)/quad(lambda y:.9+y,0,.9))))
M=Mau([3,4,5,6,7],[8,19,28,17,8],'MPa')
c4=cau('Cường độ chịu kéo (MPa) của 80 mẫu vật liệu:'+M.bang('Cường độ (MPa)','Số mẫu')+'<p>Mẫu có cường độ từ 6 MPa trở lên là đạt yêu cầu cao.</p>',
 ktc_mean(M.n,M.m,M.s,.95,'MPa','cường độ chịu kéo trung bình',dau=M.dt(),dang2='tren'),
 ktc_prop(80,25,.95,'tỷ lệ mẫu đạt yêu cầu cao',dang2='duoi',dau='<p>Số mẫu đạt yêu cầu cao: $17+8=25$.</p>'),
 co_mau_mean(M.s,.2,.95,'MPa','cường độ trung bình',them=80,q='Để sai số khi ước lượng cường độ trung bình không quá 0,2 MPa với độ tin cậy 95% thì cần thử thêm ít nhất bao nhiêu mẫu nữa?'),
 kd_mean(M.n,M.m,M.s,5.4,'!=',.01,'cường độ chịu kéo trung bình','cường độ trung bình khác 5,4 MPa','chưa đủ cơ sở bác bỏ rằng cường độ trung bình bằng 5,4 MPa',q='Với mức ý nghĩa 1%, có thể coi cường độ trung bình là 5,4 MPa không?'))
de(A25,[c1,c2,c3,c4],phi=[.5,1,1.5,2])

# ===== Đề 7
c1=cau('Tỷ lệ mắc một bệnh trong cộng đồng là 2%. Xét nghiệm nhanh cho kết quả dương tính với 90% người mắc bệnh và 5% người không mắc. Xét nghiệm chuyên sâu cho kết quả dương tính với 80% người mắc bệnh và 10% người không mắc. Với cùng một người, kết quả hai xét nghiệm độc lập khi đã biết tình trạng bệnh.',
 pt('Tính xác suất một người bất kỳ có xét nghiệm nhanh dương tính.', S(r'<p>Gọi $B$: “người đó mắc bệnh”; $N,S$: “xét nghiệm nhanh, chuyên sâu dương tính”. $\{B,\bar B\}$ là hệ đầy đủ.</p>$$P(N)=0.02\cdot0.9+0.98\cdot0.05=0.018+0.049=0.067.$$'),N(.067)),
 pt('Một người có cả hai xét nghiệm đều dương tính. Tính xác suất người đó mắc bệnh.', S(r'<p>Khi đã biết tình trạng bệnh, hai xét nghiệm độc lập nên</p>$$P(NS)=0.02\cdot0.9\cdot0.8+0.98\cdot0.05\cdot0.1=0.0144+0.0049=0.0193.$$$$P(B|NS)=\frac{0.0144}{0.0193}\approx[[144/193]].$$'),N(144/193)))
c2=cau('Số tiền (nghìn đồng) một khách chi ở quán cà phê là biến ngẫu nhiên $X$ có phân phối đều trên $[50;170]$.',
 pt('Doanh thu sau khi trừ phí của một khách là $Y=0{,}9X-5$. Tính $E(Y)$ và $V(Y)$.', S(r'$$E(X)=110,\quad V(X)=\frac{120^2}{12}=1200;\qquad E(Y)=0.9\cdot110-5=94,\quad V(Y)=0.81\cdot1200=972.$$'),N(94,'$E(Y)$'),N(972,'$V(Y)$')),
 pt('Một ngày quán có 108 khách, chi tiêu độc lập. Tính gần đúng xác suất tổng số tiền khách chi vượt quá 11340 nghìn đồng.', S(r'<p>Tổng $S$ có $E(S)=108\cdot110=11880$, $V(S)=108\cdot1200=129600$, $\sigma(S)=360$. Theo định lý giới hạn trung tâm:</p>$$P(S>11340)\approx1-\Phi\Big(\frac{11340-11880}{360}\Big)=1-\Phi(-1.5)=\Phi(1.5)=[[Phi(1.5)]].$$'),N(Phi(1.5))))
c3=cau('Gọi $X$ là số môn trượt và $Y$ là số môn cải thiện trong một kỳ của một sinh viên chọn ngẫu nhiên:'+grid(XY,[0,1],[(0,[.1,.2]),(1,[.25,.2]),(2,[.15,.1])]),
 pt(r'Tính $\mathrm{cov}(X,Y)$. $X$ và $Y$ có độc lập không?', S(r'$$E(X)=0.45+2\cdot0.25=0.95,\quad E(Y)=0.5,\quad E(XY)=0.2+2\cdot0.1=0.4.$$$$\mathrm{cov}(X,Y)=0.4-0.95\cdot0.5=-0.075\ne0.$$<p>Hiệp phương sai khác 0 nên $X,Y$ <b>không độc lập</b>.</p>'),N(-.075,r'$\mathrm{cov}(X,Y)$'),C([CO,KHONG],1,'Độc lập?')),
 pt('Đặt $T=X+2Y$. Tính $E(T)$ và $V(T)$.', S(r'$$V(X)=0.45+4\cdot0.25-0.95^2=0.5475,\qquad V(Y)=0.25.$$$$E(T)=0.95+1=1.95,\qquad V(T)=V(X)+4V(Y)+4\,\mathrm{cov}(X,Y)=0.5475+1-0.3=1.2475.$$'),N(1.95,'$E(T)$'),N(1.2475,'$V(T)$',chk=sum(p*(x+2*y)**2 for x,y,p in [(0,0,.1),(0,1,.2),(1,0,.25),(1,1,.2),(2,0,.15),(2,1,.1)])-1.95**2)))
M=Mau([(6,7),(7,8),(8,9),(9,10),(10,11)],[7,21,34,26,12],'giờ')
c4=cau('Thời lượng pin (giờ) của 100 tai nghe hãng P:'+M.bang('Thời lượng (giờ)','Số tai nghe')+'<p>Tai nghe có thời lượng từ 9 giờ trở lên được xếp loại bền.</p>',
 ktc_mean(M.n,M.m,M.s,.96,'giờ','thời lượng pin trung bình',dau=M.dt()),
 ktc_prop(100,38,.99,'tỷ lệ tai nghe loại bền',dau='<p>Số tai nghe loại bền: $26+12=38$.</p>'),
 kd_mean(M.n,M.m,M.s,8.5,'>',.05,'thời lượng pin trung bình','thời lượng pin trung bình lớn hơn 8,5 giờ','chưa đủ cơ sở cho rằng thời lượng pin trung bình lớn hơn 8,5 giờ',q='Với mức ý nghĩa 5%, có thể cho rằng thời lượng pin trung bình lớn hơn 8,5 giờ không?'),
 kd_2prop(100,38,150,75,'!=',.05,'tỷ lệ tai nghe loại bền của hãng P','hãng Q','tỷ lệ loại bền của hai hãng khác nhau','chưa đủ cơ sở cho rằng tỷ lệ loại bền của hai hãng khác nhau',q='Kiểm tra 150 tai nghe hãng Q thấy 75 chiếc loại bền. Với mức ý nghĩa 5%, tỷ lệ loại bền của hai hãng có khác nhau không?'))
de(A25,[c1,c2,c3,c4],phi=[1,1.5,2])

# ===== Đề 8
c1=cau(r'Cho $A,B$ là hai sự kiện với $P(A)=0{,}6$; $P(B)=0{,}35$ và $P(A\bar B)=0{,}4$.',
 pt('$A$ và $B$ có xung khắc không? Có độc lập không?', S(r'$$P(AB)=P(A)-P(A\bar B)=0.6-0.4=0.2\ne0\Rightarrow\text{không xung khắc}.$$$$P(A)P(B)=0.6\cdot0.35=0.21\ne0.2\Rightarrow\text{không độc lập}.$$'),C([CO,KHONG],1,'Xung khắc?'),C([CO,KHONG],1,'Độc lập?')),
 pt(r'Tính $P(A+B)$ và $P(\bar A\,|\,\bar B)$.', S(r'$$P(A+B)=0.6+0.35-0.2=0.75.$$$$P(\bar A|\bar B)=\frac{P(\bar A\bar B)}{P(\bar B)}=\frac{1-0.75}{0.65}\approx[[.25/.65]].$$'),N(.75,'$P(A+B)$'),N(.25/.65,r'$P(\bar A|\bar B)$')))
c2=cau(r'Biến ngẫu nhiên $X$ có hàm mật độ $f(x)=\dfrac x8$ với $x\in[0;4]$ và bằng 0 ở ngoài. Đặt $Y=[X]$ là số nguyên lớn nhất không vượt quá $X$, và $Z=3-2Y$.',
 pt('Tìm phân phối xác suất của $Z$. Điền $P(Z=-1)$.', S(r'<p>Với $k=0,1,2,3$: $P(Y=k)=\int_k^{k+1}\frac x8dx=\frac{2k+1}{16}$; $P(X=4)=0$.</p>')+tbl(('$Z$',[3,1,-1,-3]),('$P$',[r'$\frac1{16}$',r'$\frac3{16}$',r'$\frac5{16}$',r'$\frac7{16}$'])),N(5/16,'$P(Z=-1)$',chk=quad(lambda x:x/8,2,3))),
 pt('Tính $E(Z)$ và $V(Z)$.', S(r'$$E(Y)=\frac{3+10+21}{16}=2.125,\quad E(Y^2)=\frac{3+20+63}{16}=5.375,\quad V(Y)=5.375-2.125^2=[[.859375]].$$$$E(Z)=3-2\cdot2.125=-1.25,\qquad V(Z)=4V(Y)=3.4375.$$'),N(-1.25,'$E(Z)$'),N(3.4375,'$V(Z)$',chk=(9+3+5+63)/16-1.5625)))
c3=cau(r'Hai số đo $X,Y$ có phân phối đồng thời là phân phối đều trên miền $D=\{0<x<2,\ 0<y<x+1\}$, tức là $f(x,y)=c$ với $(x,y)\in D$.',
 pt('Tìm hằng số $c$.', S(r'$$S_D=\int_0^2(x+1)dx=4\Rightarrow c=\frac14.$$'),N(.25,'$c$'),d=1),
 pt('Tính $P(Y>2)$.', S(r'<p>$y>2$ trong $D$ đòi hỏi $x+1>2$, tức $1<x<2$ và $2<y<x+1$. Đó là tam giác vuông cân cạnh 1, diện tích $\frac12$.</p>$$P(Y>2)=\frac14\cdot\frac12=0.125.$$'),N(.125,chk=.25*quad(lambda x:max(0,x-1),1,2))))
c4=cau('Trả lời hai câu hỏi sau.',
 pt(r'Cho mẫu ngẫu nhiên $(X_1,\dots,X_6)$ từ tổng thể có kỳ vọng $\mu$, phương sai $\sigma^2$. Xét $\theta_1=\dfrac{X_1+\dots+X_6}6$ và $\theta_2=\dfrac{X_1+2X_2+3X_3}6$. Hai ước lượng này có không chệch không? Ước lượng nào hiệu quả hơn? Điền $V(\theta_2)/\sigma^2$.', S(r'$$E(\theta_1)=\mu,\qquad E(\theta_2)=\frac{(1+2+3)\mu}6=\mu\Rightarrow\text{cả hai không chệch}.$$$$V(\theta_1)=\frac{\sigma^2}6\approx[[1/6]]\sigma^2,\qquad V(\theta_2)=\frac{1+4+9}{36}\sigma^2\approx[[14/36]]\sigma^2.$$<p>$V(\theta_1)<V(\theta_2)$ nên $\theta_1$ <b>hiệu quả hơn</b>.</p>'),N(14/36,r'$V(\theta_2)/\sigma^2$'),C([r'$\theta_1$ hiệu quả hơn',r'$\theta_2$ hiệu quả hơn'],0)),
 ktc_mean(25,482,None,.95,'giờ','tuổi thọ trung bình của loại pin',d=.5,sigma=15,q='Tuổi thọ (giờ) của một loại pin có phân phối chuẩn với $\\sigma=15$. Mẫu 25 pin có tuổi thọ trung bình 482 giờ. Tìm khoảng tin cậy đối xứng 95% cho tuổi thọ trung bình.'),
 pt('Muốn <b>chiều rộng</b> khoảng tin cậy trên không quá 6 giờ thì cần cỡ mẫu tối thiểu bao nhiêu?', S(r'$$2\cdot1.96\cdot\frac{15}{\sqrt n}\le6\iff n\ge\Big(\frac{2\cdot1.96\cdot15}6\Big)^2=[[96.04]]\Rightarrow n_{\min}=97.$$'),Z(97,chk=next(n for n in range(1,999) if 2*1.96*15/sqrt(n)<=6)),d=.5))
c5=cau('Trả lời hai câu hỏi sau.',
 kd_prop(240,41,.12,'>',.05,'tỷ lệ trục máy không đạt độ nhẵn','tỷ lệ không đạt vượt quá 12%','chưa đủ bằng chứng là tỷ lệ không đạt vượt quá 12%',q='Kiểm tra 240 trục máy thấy 41 trục không đạt độ nhẵn. Với mức ý nghĩa 5%, có thể cho rằng tỷ lệ không đạt vượt quá 12% không?'),
 kd_2mean(12,15.42,sqrt(.2916),15,15.18,sqrt(.3249),'!=',.05,'chiều dài trung bình của thanh do máy 1 cắt','máy 2','hai máy cắt ra thanh có chiều dài trung bình khác nhau','chưa đủ bằng chứng là hai máy cắt ra thanh có chiều dài trung bình khác nhau',q='Chiều dài (cm) thanh nhôm do hai máy cắt có phân phối chuẩn, cùng phương sai. Mẫu của máy 1: $n_1=12$, $\\bar x_1=15{,}42$, $s_1^2=0{,}2916$. Mẫu của máy 2: $n_2=15$, $\\bar x_2=15{,}18$, $s_2^2=0{,}3249$. Với mức ý nghĩa 5%, chiều dài trung bình của hai máy có khác nhau không?'))
de(A24,[c1,c2,c3,c4,c5],t=(11,14,25,27))

# ===== Đề 9
c1=cau('Một hộp có 12 sản phẩm, trong đó 8 sản phẩm loại I và 4 sản phẩm loại II. Lấy lần lượt không hoàn lại 3 sản phẩm.',
 pt('Tính xác suất cả 3 sản phẩm đều là loại I.', S(r'<p>Gọi $A_i$: “sản phẩm thứ $i$ là loại I”. Theo công thức nhân:</p>$$P(A_1A_2A_3)=\frac8{12}\cdot\frac7{11}\cdot\frac6{10}=\frac{14}{55}\approx[[14/55]].$$'),N(14/55,chk=stats.hypergeom.pmf(3,12,8,3))),
 pt('Biết sản phẩm thứ hai là loại II, tính xác suất sản phẩm thứ nhất là loại I.', S(r'$$P(\bar A_2)=\frac8{12}\cdot\frac4{11}+\frac4{12}\cdot\frac3{11}=\frac13,\qquad P(A_1|\bar A_2)=\frac{\frac8{12}\cdot\frac4{11}}{\frac13}=\frac8{11}\approx[[8/11]].$$'),N(8/11)))
c2=cau('Trong 18 lốp xe tồn kho có 3 lốp kém chất lượng. Thợ lấy ngẫu nhiên 4 lốp lắp cho một xe. Mỗi lốp kém chất lượng gây thiệt hại 800 nghìn đồng.',
 pt('Tính xác suất xe có ít nhất một lốp kém chất lượng.', S(r'$$P=1-\frac{C_{15}^4}{C_{18}^4}=1-\frac{1365}{3060}\approx[[1-1365/3060]].$$'),N(1-1365/3060,chk=stats.hypergeom.sf(0,18,3,4))),
 pt('Tính thiệt hại trung bình cho một xe.', S(r'<p>Gọi $X$ là số lốp kém, $P(X=k)=\dfrac{C_3^kC_{15}^{4-k}}{3060}$, $k=0,1,2,3$:</p>$$P(X=1)=\frac{1365}{3060},\ P(X=2)=\frac{315}{3060},\ P(X=3)=\frac{15}{3060};\quad E(X)=\frac{1365+630+45}{3060}=\frac23.$$<p>Thiệt hại trung bình: $800\cdot\frac23\approx[[1600/3;2]]$ (nghìn đồng).</p>'),N(1600/3,'Nghìn đồng',chk=800*stats.hypergeom.mean(18,3,4))))
c3=cau('Cho $(X,Y)$ có bảng phân phối đồng thời, $a,b$ là hằng số:'+grid(XY,[-1,0,1],[(0,['$0,1$','$a$','$0,1$']),(1,['$0,2$','$b$','$0,2$'])]),
 pt('Tìm $a,b$ để $X$ và $Y$ độc lập.', S(r'<p>$a+b=0.4$ và hai hàng tỷ lệ: $\dfrac ab=\dfrac{0.1}{0.2}=\dfrac12$. Suy ra $a=\dfrac2{15}\approx[[2/15]]$, $b=\dfrac4{15}\approx[[4/15]]$.</p>'),N(2/15,'$a$'),N(4/15,'$b$')),
 pt(r'Với $a=0{,}3$, tính $\mathrm{cov}(X,Y)$. Khi đó $X,Y$ có độc lập không?', S(r'<p>$b=0.1$. $E(Y)=-0.3+0.3=0$, $E(XY)=-0.2+0.2=0$ nên $\mathrm{cov}(X,Y)=0$: $X,Y$ không tương quan.</p><p>Nhưng $P(X=0)P(Y=0)=0.5\cdot0.4=0.2\ne0.3$, nên $X,Y$ <b>không độc lập</b>. Không tương quan không kéo theo độc lập.</p>'),N(0,r'$\mathrm{cov}(X,Y)$'),C([CO,KHONG],1,'Độc lập?')))
M=Mau([1.8,1.9,2.0,2.1,2.2],[4,9,12,8,3],'lít')
c4=cau('Đo mức tiêu thụ nhiên liệu (lít/100 km) của 36 xe máy cùng loại:'+M.bang('Mức tiêu thụ (lít)','Số xe'),
 ktc_mean(M.n,M.m,M.s,.95,'lít','mức tiêu thụ trung bình',dau=M.dt()),
 co_mau_mean(M.s,.025,.95,'lít','mức tiêu thụ trung bình'))
c5=cau('Trả lời hai câu hỏi sau.',
 kd_mean(M.n,M.m,M.s,2.05,'<',.01,'mức tiêu thụ trung bình','mức tiêu thụ trung bình nhỏ hơn 2,05 lít','chưa đủ cơ sở khẳng định mức tiêu thụ trung bình nhỏ hơn 2,05 lít',q='Với số liệu ở câu 4 và mức ý nghĩa 1%, có thể khẳng định mức tiêu thụ trung bình nhỏ hơn 2,05 lít không?'),
 kd_2prop(320,72,280,46,'>',.05,'tỷ lệ khách tỉnh thành phố hài lòng về xe','khách khu vực nông thôn','tỷ lệ hài lòng ở thành phố cao hơn','chưa đủ cơ sở cho rằng tỷ lệ hài lòng ở thành phố cao hơn',q='Trong 320 khách ở thành phố có 72 người rất hài lòng về xe; trong 280 khách ở nông thôn có 46 người rất hài lòng. Với mức ý nghĩa 5%, tỷ lệ rất hài lòng ở thành phố có cao hơn ở nông thôn không?'))
de(A24,[c1,c2,c3,c4,c5])

# ===== Đề 10
c1=cau('Kho I có 10 sản phẩm gồm 9 tốt, 1 hỏng; kho II có 10 sản phẩm gồm 6 tốt, 4 hỏng. Chọn ngẫu nhiên một kho rồi lấy cùng lúc 2 sản phẩm.',
 pt('Tính xác suất cả 2 sản phẩm đều tốt.', S(r'<p>Gọi $H_1,H_2$: “chọn kho I, kho II”, $T$: “cả 2 sản phẩm đều tốt”. $\{H_1,H_2\}$ là hệ đầy đủ.</p>$$P(T)=\frac12\cdot\frac{C_9^2}{C_{10}^2}+\frac12\cdot\frac{C_6^2}{C_{10}^2}=\frac12\cdot\frac{36}{45}+\frac12\cdot\frac{15}{45}=\frac{17}{30}\approx[[17/30]].$$'),N(17/30)),
 pt('Biết cả 2 sản phẩm đều tốt, tính xác suất chúng được lấy từ kho I.', S(r'$$P(H_1|T)=\frac{\frac12\cdot\frac{36}{45}}{\frac{17}{30}}=\frac{12}{17}\approx[[12/17]].$$'),N(12/17)))
c2=cau(r'Biến ngẫu nhiên liên tục $X$ có hàm phân phối $$F(x)=\begin{cases}0,&x\le0\\ax^2+bx,&0<x\le2\\1,&x>2\end{cases}$$ và $P(X<1)=0{,}375$.',
 pt('Tìm $a$ và $b$.', S(r'<p>$F$ liên tục tại $x=2$: $4a+2b=1$. Mặt khác $F(1)=a+b=0.375$. Giải hệ được $a=0.125$, $b=0.25$. Khi đó $f(x)=0.25x+0.25\ge0$ trên $(0;2)$, thoả mãn.</p>'),N(.125,'$a$'),N(.25,'$b$')),
 pt('Tính $E(X)$ và $V(X)$.', S(r'$$E(X)=\int_0^2x\cdot\frac{x+1}4dx=\frac14\Big(\frac83+2\Big)=\frac76\approx[[7/6]].$$$$E(X^2)=\frac14\int_0^2(x^3+x^2)dx=\frac14\Big(4+\frac83\Big)=\frac53,\quad V(X)=\frac53-\frac{49}{36}=\frac{11}{36}\approx[[11/36]].$$'),N(7/6,'$E(X)$'),N(11/36,'$V(X)$',chk=quad(lambda x:x*x*(x+1)/4,0,2)-49/36)))
c3=cau(r'Cho $(X,Y)$ có hàm mật độ đồng thời $f(x,y)=e^{-y}$ khi $0<x<y$ và bằng 0 khi trái lại.',
 pt('Tìm các hàm mật độ biên. $X$ và $Y$ có độc lập không?', S(r'$$f_X(x)=\int_x^{+\infty}e^{-y}dy=e^{-x},\ x>0;\qquad f_Y(y)=\int_0^ye^{-y}dx=ye^{-y},\ y>0.$$<p>$f_X(x)f_Y(y)=ye^{-x-y}\ne f(x,y)$ nên $X,Y$ <b>không độc lập</b>.</p>'),C([CO,KHONG],1,'Độc lập?')),
 pt('Tính $P(X+Y<2)$.', S(r'<p>Miền: $0<x<1$, $x<y<2-x$.</p>$$P=\int_0^1\!\!\int_x^{2-x}e^{-y}dy\,dx=\int_0^1\big(e^{-x}-e^{x-2}\big)dx=(1-e^{-1})-(e^{-1}-e^{-2})=(1-e^{-1})^2\approx[[(1-exp(-1))**2]].$$'),N((1-exp(-1))**2,chk=quad(lambda x:exp(-x)-exp(x-2),0,1))))
c4=cau('Trả lời hai câu hỏi sau.',
 pt(r'Cho mẫu ngẫu nhiên $(X_1,\dots,X_5)$ từ tổng thể có kỳ vọng $\mu\ne0$, phương sai $\sigma^2$. Xét $\theta_1=\dfrac{X_1+\dots+X_5}5$, $\theta_2=\dfrac{2X_1+X_3+X_5}5$, $\theta_3=\dfrac{3X_1-X_2+2X_4}4$. Những ước lượng nào không chệch cho $\mu$? Trong số đó, cái nào hiệu quả nhất?', S(r'$$E(\theta_1)=\mu,\qquad E(\theta_2)=\frac{4\mu}5\ne\mu,\qquad E(\theta_3)=\frac{3-1+2}4\mu=\mu.$$<p>$\theta_1,\theta_3$ không chệch, $\theta_2$ chệch.</p>$$V(\theta_1)=\frac{\sigma^2}5=0.2\sigma^2,\qquad V(\theta_3)=\frac{9+1+4}{16}\sigma^2=0.875\sigma^2.$$<p>Vậy $\theta_1$ hiệu quả nhất trong các ước lượng không chệch đã cho.</p>'),C([r'$\theta_1$ và $\theta_2$',r'$\theta_1$ và $\theta_3$','Cả ba'],1,'Không chệch'),C([r'$\theta_1$',r'$\theta_2$',r'$\theta_3$'],0,'Hiệu quả nhất')),
 ktc_mean(12,73.5,4.2,.95,'điểm','điểm trung bình của học viên',q='Điểm kiểm tra năng lực có phân phối chuẩn. Mẫu 12 học viên có điểm trung bình 73,5, độ lệch chuẩn mẫu hiệu chỉnh 4,2. Tìm khoảng tin cậy đối xứng 95% cho điểm trung bình.'))
c5=cau('Trả lời hai câu hỏi sau.',
 kd_2mean(60,7.42,1.15,75,6.98,1.24,'>',.05,'điểm trung bình của lớp học trực tiếp','lớp học trực tuyến','lớp học trực tiếp có điểm trung bình cao hơn','chưa đủ cơ sở cho rằng lớp học trực tiếp có điểm trung bình cao hơn',q='Lớp học trực tiếp có 60 sinh viên, điểm trung bình 7,42, độ lệch chuẩn mẫu 1,15. Lớp học trực tuyến có 75 sinh viên, điểm trung bình 6,98, độ lệch chuẩn mẫu 1,24. Với mức ý nghĩa 5%, có thể cho rằng học trực tiếp cho điểm trung bình cao hơn không?'),
 kd_prop(180,57,.25,'!=',.05,'tỷ lệ sinh viên đăng ký học hè','tỷ lệ sinh viên đăng ký học hè khác 25%','chưa đủ cơ sở bác bỏ rằng tỷ lệ này là 25%',q='Hỏi 180 sinh viên thì có 57 người đăng ký học hè. Với mức ý nghĩa 5%, có thể coi tỷ lệ sinh viên đăng ký học hè là 25% không?'))
de(A24,[c1,c2,c3,c4,c5],t=(11,12,24))

# ===== gắn thang điểm; đề tự luận nên bỏ các câu “Điền …” vốn dành cho ô nhập
import re
from barem import BM
dung = set()
for i, d in enumerate(DE, 1):
    for j, c in enumerate(d['c'], 1):
        for k, p in enumerate(c['p']):
            p['q'] = re.sub(r'\s*Điền [^.]*\.', '', p['q'])
            m = f'{i}-{j}{"abcde"[k]}'
            if m in BM: assert not p['bm'], m; p['bm'] = BM[m]; dung.add(m)
            assert p['bm'] and abs(sum(x for x, _ in p['bm']) - p['d']) < 1e-9, m
assert dung == set(BM), set(BM) - dung
