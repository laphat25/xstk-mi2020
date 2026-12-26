from tk import *
D=[]
# ---------- 4.1
M=Mau([(10,12),(12,14),(14,16),(16,18),(18,20)],[9,22,35,24,10],'giờ')
b1=bai('Khảo sát thời gian tự học trong tuần (giờ) của 100 sinh viên:'+M.bang('Thời gian (giờ)','Số sinh viên'),
 ktc_mean(M.n,M.m,M.s,.95,'giờ','thời gian tự học trung bình của sinh viên',dau=M.dt()))
x=[49.2,50.1,48.7,50.4,49.9,50.8,49.5,50.6,49.8]; m9=sum(x)/9; s9=sqrt(sum((a-m9)**2 for a in x)/8)
b2=bai('Cân 9 túi gạo do một máy đóng gói, thu được khối lượng (kg): '+'; '.join(v(a).replace('{,}',',') for a in x)+'. Biết khối lượng túi gạo có phân phối chuẩn.',
 pt('Tính trung bình mẫu và độ lệch chuẩn mẫu hiệu chỉnh.', S(r'$$\bar x=\frac{[[sum(x);1]]}9=[[m9]],\qquad s=\sqrt{\frac1{8}\sum(x_i-\bar x)^2}\approx[[s9]].$$'), N(m9,r'$\bar x$',tol=.002), N(s9,'$s$',chk=stats.tstd(x))),
 ktc_mean(9,m9,s9,.99,'kg','khối lượng trung bình của túi gạo'))
b3=bai('Đường kính vòng bi (mm) có phân phối chuẩn với độ lệch chuẩn $\\sigma=0{,}3$. Đo 25 vòng bi được trung bình 12,4 mm.',
 ktc_mean(25,12.4,None,.95,'mm','đường kính trung bình của vòng bi',sigma=.3),
 co_mau_mean(.3,.05,.95,'mm','đường kính trung bình',sigma=True), lv=1)
M=Mau([80,85,90,95,100],[7,15,22,14,6],'phút')
b4=bai('Thời lượng pin (phút) của 64 máy khoan không dây khi dùng liên tục:'+M.bang('Thời lượng (phút)','Số máy'),
 ktc_mean(M.n,M.m,M.s,.95,'phút','thời lượng pin trung bình',dau=M.dt(),dang2='duoi'),
 ktc_mean(M.n,M.m,M.s,.99,'phút','thời lượng pin trung bình',dang2='tren'), lv=2)
b5=bai('Từ mẫu 100 quan sát, người ta tính được khoảng tin cậy đối xứng 95% cho kỳ vọng là $(48{,}04;\\ 51{,}96)$.',
 pt('Tìm trung bình mẫu và độ lệch chuẩn mẫu.', S(r'$$\bar x=\frac{48.04+51.96}2=50,\quad\varepsilon=\frac{51.96-48.04}2=1.96=1.96\cdot\frac s{\sqrt{100}}\Rightarrow s=10.$$'), N(50,r'$\bar x$'), N(10,'$s$')),
 pt('Với cùng mẫu đó, khoảng $(48{,}5;\\ 51{,}5)$ có độ tin cậy bao nhiêu phần trăm?', S(r'<p>$\varepsilon=1.5=z_{\alpha/2}\cdot\frac{10}{10}$ nên $z_{\alpha/2}=1.5$.</p>$$1-\alpha=2\Phi(1.5)-1=[[2*Phi(1.5)-1]].$$<p>Độ tin cậy khoảng $86.64\%$.</p>'), N(100*(2*Phi(1.5)-1),'Phần trăm',tol=.1)), lv=3)
D.append(dang('d41','Khoảng tin cậy cho kỳ vọng',4,
 'Yêu cầu “ước lượng trung bình”, “tìm khoảng tin cậy cho giá trị trung bình”, hoặc “trung bình tối đa, tối thiểu”.',
 r'''<ol><li>Tính $n,\bar x,s$ từ bảng (khoảng thì lấy điểm giữa).</li><li>Chọn phân phối:<ul><li>đã biết $\sigma$, hoặc $n\ge30$: dùng $z$;</li><li>$n<30$, tổng thể chuẩn, chưa biết $\sigma$: dùng $t$ với $n-1$ bậc tự do.</li></ul></li><li>Viết khoảng:</li></ol>$$\text{đối xứng: }\bar x\pm z_{\alpha/2}\frac s{\sqrt n};\qquad\text{tối đa: }\mu\le\bar x+z_\alpha\frac s{\sqrt n};\qquad\text{tối thiểu: }\mu\ge\bar x-z_\alpha\frac s{\sqrt n}.$$<p>Quy ước trên trang này: $z_\alpha$ là số thoả mãn $P(Z>z_\alpha)=\alpha$, tức $\Phi(z_\alpha)=1-\alpha$. Ví dụ $z_{0{,}025}=1{,}96$, $z_{0{,}05}=1{,}645$.</p>''',
 ['Khoảng một phía mà vẫn dùng $z_{\\alpha/2}$.','Dùng $s$ với mẫu số $n$ thay vì $n-1$. Trên máy tính Casio, chọn $s_x$ (hoặc $x\\sigma_{n-1}$), không phải $\\sigma_x$.','Làm tròn $\\bar x$, $s$ quá sớm. Đề yêu cầu đến 4 chữ số thập phân.'],
 [b1,b2,b3,b4,b5], de='Ý (a) câu 4 của mọi đề MI2020 năm 2025.'))
# ---------- 4.2
b1=bai('Phỏng vấn ngẫu nhiên 400 người dùng một ứng dụng, có 148 người đang trả phí.', ktc_prop(400,148,.95,'tỷ lệ người dùng trả phí'))
M=Mau([(150,155),(155,160),(160,165),(165,170),(170,175)],[14,36,58,29,13],'cm')
b2=bai('Đo chiều cao (cm) của 150 nữ sinh:'+M.bang('Chiều cao (cm)','Số nữ sinh')+'<p>Nữ sinh cao từ 165 cm trở lên được mời vào đội lễ tân.</p>', ktc_prop(150,42,.98,'tỷ lệ nữ sinh đủ chiều cao vào đội lễ tân',dau='<p>Số nữ sinh từ 165 cm trở lên: $29+13=42$.</p>'), lv=2)
b3=bai('Kiểm tra 250 hộp sữa thấy 20 hộp móp vỏ.', ktc_prop(250,20,.95,'tỷ lệ hộp sữa móp vỏ',dang2='tren'), ktc_prop(250,20,.99,'tỷ lệ hộp sữa móp vỏ',dang2='duoi'))
f=.2; ep=1.96*sqrt(.2*.8/400)
b4=bai('Để ước lượng số cá trong hồ, người ta bắt 500 con, đánh dấu rồi thả lại. Vài ngày sau bắt 400 con thì thấy 80 con có dấu.',
 ktc_prop(400,80,.95,'tỷ lệ cá có đánh dấu trong hồ'),
 pt('Suy ra khoảng tin cậy 95% cho số cá trong hồ.', S(r'<p>Nếu hồ có $N$ con thì $p=\dfrac{500}N$, tức $N=\dfrac{500}p$. Hàm này nghịch biến nên đổi chiều hai cận:</p>$$\frac{500}{[[f+ep]]}<N<\frac{500}{[[f-ep]]}\iff[[500/(f+ep);0]]<N<[[500/(f-ep);0]].$$'), N(500/(f+ep),'Cận dưới',tol=5), N(500/(f-ep),'Cận trên',tol=5)), lv=3)
k=.05/sqrt(.4*.6/300)
b5=bai('Thăm dò 300 cử tri, có 120 người ủng hộ một phương án.',
 pt('Nếu lấy sai số $\\varepsilon=0{,}05$ cho tỷ lệ ủng hộ thì độ tin cậy là bao nhiêu phần trăm?', S(r'<p>$f=0.4$. Từ $\varepsilon=z_{\alpha/2}\sqrt{\dfrac{f(1-f)}n}$ suy ra</p>$$z_{\alpha/2}=\frac{0.05}{\sqrt{0.4\cdot0.6/300}}\approx[[k]],\qquad1-\alpha=2\Phi([[k;2]])-1\approx[[2*Phi(k)-1]].$$<p>Độ tin cậy khoảng $[[200*Phi(k)-100;1]]\%$.</p>'), N(200*Phi(k)-100,'Phần trăm',tol=.4)),
 ktc_prop(300,120,.90,'tỷ lệ cử tri ủng hộ'), lv=2)
D.append(dang('d42','Khoảng tin cậy cho tỷ lệ',4,
 '“Tỷ lệ sản phẩm loại A”, “xác suất”, “phần trăm khách hàng…”, và một phần tử chỉ có hai trạng thái.',
 r'''<ol><li>Đếm $m$ phần tử có tính chất cần xét, tính $f=\dfrac mn$. Đọc kỹ “trên”, “từ … trở lên”.</li><li>Kiểm tra $nf\ge5$ và $n(1-f)\ge5$.</li><li>Viết khoảng:</li></ol>$$\text{đối xứng: }f\pm z_{\alpha/2}\sqrt{\frac{f(1-f)}n};\quad\text{tối đa: }p\le f+z_\alpha\sqrt{\frac{f(1-f)}n};\quad\text{tối thiểu: }p\ge f-z_\alpha\sqrt{\frac{f(1-f)}n}.$$<p>Ước lượng số phần tử $N$ của tổng thể: đổi từ khoảng của $p$ qua hệ thức như $p=\dfrac MN$.</p>''',
 ['Quên bước kiểm tra điều kiện xấp xỉ chuẩn (mất điểm trình bày).','Đếm nhầm nhóm ở ranh giới.','Đổi từ $p$ sang $N=M/p$ mà không đảo cận.'],
 [b1,b2,b3,b4,b5], de='Ý (b) câu 4 của đề kỳ 2025.1.'))
# ---------- 4.3
b1=bai('Khảo sát thử 50 hộ dân cho thấy lượng điện dùng trong tháng có độ lệch chuẩn mẫu $s=36$ kWh.',
 co_mau_mean(36,5,.95,'kWh','lượng điện trung bình',dau=''), co_mau_mean(36,5,.99,'kWh','lượng điện trung bình',them=50,q='Với độ tin cậy $99\\%$ và cùng sai số $5$ kWh thì cần khảo sát thêm ít nhất bao nhiêu hộ nữa?'))
b2=bai('Kiểm tra ngẫu nhiên 120 sản phẩm thấy có 30 sản phẩm loại B.', co_mau_prop(120,30,.05,.95,'tỷ lệ sản phẩm loại B',them=True,q='Để sai số khi ước lượng tỷ lệ sản phẩm loại B không quá $0{,}05$ với độ tin cậy $95\\%$ thì cần kiểm tra thêm ít nhất bao nhiêu sản phẩm?'), lv=2)
b3=bai('Một viện nghiên cứu muốn ước lượng tỷ lệ người dân biết bơi và chưa có số liệu khảo sát nào trước đó.', co_mau_prop(None,None,.03,.95,'tỷ lệ này'), co_mau_prop(None,None,.04,.99,'tỷ lệ này'))
r=(2*2.576*1.8/.8)**2
b4=bai('Độ bền kéo của sợi có phân phối chuẩn với $\\sigma=1{,}8$ (N).',
 pt('Cần thử ít nhất bao nhiêu sợi để khoảng tin cậy đối xứng 99% cho độ bền trung bình có <b>chiều rộng</b> không quá 0,8 N?', S(r'<p>Chiều rộng khoảng tin cậy là $2\varepsilon$, nên cần $2\cdot z_{0.005}\dfrac\sigma{\sqrt n}\le0.8$:</p>$$n\ge\Big(\frac{2\cdot2.576\cdot1.8}{0.8}\Big)^2\approx[[r;2]]\Rightarrow n_{\min}=[[math.ceil(r)]].$$'), Z(math.ceil(r),'Cỡ mẫu tối thiểu')),
 pt('Nếu tăng cỡ mẫu lên 4 lần thì chiều rộng khoảng tin cậy thay đổi thế nào? Điền tỷ số giữa chiều rộng mới và cũ.', S(r'<p>Chiều rộng tỷ lệ với $\dfrac1{\sqrt n}$, nên khi $n$ tăng 4 lần thì chiều rộng còn một nửa: tỷ số $0.5$.</p>'), N(.5)), lv=2)
M=Mau([20,22,24,26,28],[5,12,18,11,4],'g'); k=.6*sqrt(50)/M.s
b5=bai('Hàm lượng đường (g) trong 50 chai nước:'+M.bang('Hàm lượng (g)','Số chai'),
 pt('Nếu dùng mẫu này và chấp nhận sai số 0,6 g khi ước lượng hàm lượng trung bình thì độ tin cậy là bao nhiêu phần trăm?', M.dt()+S(r'$$z_{\alpha/2}=\frac{\varepsilon\sqrt n}s=\frac{0.6\cdot\sqrt{50}}{[[M.s]]}\approx[[k]],\qquad1-\alpha=2\Phi([[k;2]])-1\approx[[2*Phi(k)-1]].$$'), N(200*Phi(k)-100,'Phần trăm',tol=.4)),
 co_mau_mean(M.s,.5,.96,'g','hàm lượng đường trung bình'), lv=2)
D.append(dang('d43','Sai số ước lượng và kích thước mẫu',4,
 '“Cần khảo sát ít nhất bao nhiêu…”, “cần thêm bao nhiêu…”, “sai số không vượt quá…”, “độ tin cậy là bao nhiêu”.',
 r'''<p>Ba đại lượng $n$, $\varepsilon$, $1-\alpha$ ràng buộc nhau: biết hai thì tìm được cái còn lại.</p>$$n\ge\Big(\frac{z_{\alpha/2}\,s}{\varepsilon_0}\Big)^2,\qquad n\ge\frac{z_{\alpha/2}^2f(1-f)}{\varepsilon_0^2},\qquad n\ge\frac{z_{\alpha/2}^2}{4\varepsilon_0^2}\ (\text{chưa biết }f).$$<ul><li>Luôn làm tròn <b>lên</b>.</li><li>“Cần thêm” thì trừ đi số đã khảo sát.</li><li>“Chiều rộng khoảng tin cậy” bằng $2\varepsilon$.</li><li>Tìm độ tin cậy: tính $z_{\alpha/2}$ rồi $1-\alpha=2\Phi(z_{\alpha/2})-1$.</li></ul>''',
 ['Làm tròn xuống, hoặc làm tròn theo quy tắc thông thường.','Trả lời tổng cỡ mẫu khi đề hỏi “thêm”.','Lẫn đơn vị: sai số 500 giờ trong khi số liệu tính bằng nghìn giờ.'],
 [b1,b2,b3,b4,b5], de='Có trong cả bốn đề MI2020 năm 2025 và đề kỳ 2024.1.'))
# ---------- 4.4
b1=bai(r'Cho $(X_1,\dots,X_8)$ là mẫu ngẫu nhiên từ tổng thể có kỳ vọng $\mu$ và phương sai $\sigma^2>0$. Xét $$\theta_1=\frac{X_1+X_2+\dots+X_8}8,\qquad\theta_2=\frac{4X_1-X_4+2X_8}5.$$',
 pt(r'$\theta_1,\theta_2$ có là ước lượng không chệch của $\mu$ không?', S(r'$$E(\theta_1)=\frac{8\mu}8=\mu,\qquad E(\theta_2)=\frac{4\mu-\mu+2\mu}5=\mu.$$<p>Cả hai đều <b>không chệch</b>.</p>'), C(['Cả hai đều không chệch',r'Chỉ $\theta_1$ không chệch','Cả hai đều chệch'],0)),
 pt(r'Ước lượng nào hiệu quả hơn? Điền tỷ số $V(\theta_2)/V(\theta_1)$.', S(r'<p>Các $X_i$ độc lập nên</p>$$V(\theta_1)=\frac{\sigma^2}8=0.125\sigma^2,\qquad V(\theta_2)=\frac{16+1+4}{25}\sigma^2=0.84\sigma^2.$$<p>$V(\theta_1)<V(\theta_2)$ nên $\theta_1$ <b>hiệu quả hơn</b> (cùng không chệch, phương sai nhỏ hơn). Tỷ số: $\dfrac{0.84}{0.125}=6.72$.</p>'), N(6.72), C([r'$\theta_1$ hiệu quả hơn',r'$\theta_2$ hiệu quả hơn'],0)), lv=2)
b2=bai(r'Hai phòng thí nghiệm đo độc lập cùng một đại lượng có kỳ vọng $\mu$, phương sai mỗi lần đo là $\sigma^2$. Phòng I đo 10 lần được trung bình $\bar X_1$, phòng II đo 15 lần được trung bình $\bar X_2$. Xét ước lượng $\hat\mu=a\bar X_1+b\bar X_2$.',
 pt(r'Tìm $a,b$ để $\hat\mu$ không chệch và có phương sai nhỏ nhất.', S(r'<p>Không chệch: $E(\hat\mu)=(a+b)\mu=\mu\iff b=1-a$.</p>$$V(\hat\mu)=\sigma^2\Big(\frac{a^2}{10}+\frac{(1-a)^2}{15}\Big),\qquad\frac{dV}{da}=\sigma^2\Big(\frac a5-\frac{2(1-a)}{15}\Big)=0\iff a=0.4.$$<p>Vậy $a=0.4$, $b=0.6$: mỗi phòng được tính trọng số tỷ lệ với số lần đo, và $\hat\mu$ chính là trung bình của cả 25 lần đo.</p>'), N(.4,'$a$'), N(.6,'$b$')), lv=3)
b3=bai(r'Cho mẫu ngẫu nhiên $(X_1,\dots,X_n)$ từ phân phối đều trên $[0;\theta]$, $\theta>0$ chưa biết.',
 pt(r'Tìm $c$ để $\hat\theta=c\bar X$ là ước lượng không chệch của $\theta$.', S(r'<p>$E(X_i)=\dfrac\theta2$ nên $E(c\bar X)=\dfrac{c\theta}2=\theta\iff c=2$.</p>'), N(2,'$c$')),
 pt(r'Với $c$ đó và $n=12$, tính $V(\hat\theta)$ theo $\theta^2$ (điền hệ số của $\theta^2$).', S(r'$$V(2\bar X)=4\cdot\frac{V(X)}n=\frac4n\cdot\frac{\theta^2}{12}=\frac{\theta^2}{3n}=\frac{\theta^2}{36}\approx[[1/36]]\,\theta^2.$$'), N(1/36,tol=.0005)), lv=2)
b4=bai('Số cuộc gọi hỗ trợ mỗi giờ có phân phối Poisson với tham số $\\lambda$ chưa biết. Quan sát 40 giờ:'+tbl(('Số cuộc gọi',[0,1,2,3,4,5]),('Số giờ',[4,9,12,8,5,2])),
 pt(r'Tìm ước lượng hợp lý cực đại của $\lambda$ theo mẫu tổng quát rồi tính cho số liệu trên.', S(r'$$L(\lambda)=\prod_{i=1}^ne^{-\lambda}\frac{\lambda^{x_i}}{x_i!},\qquad\ln L=-n\lambda+\Big(\sum x_i\Big)\ln\lambda-\sum\ln(x_i!).$$$$\frac{d\ln L}{d\lambda}=-n+\frac{\sum x_i}\lambda=0\iff\hat\lambda=\bar x;\qquad\frac{d^2\ln L}{d\lambda^2}=-\frac{\sum x_i}{\lambda^2}<0.$$<p>Với số liệu đã cho: $\bar x=\dfrac{9+24+24+20+10}{40}=\dfrac{87}{40}=2.175$.</p>'), N(2.175,r'$\hat\lambda$')), lv=3)
b5=bai(r'Biến ngẫu nhiên $X$ có hàm mật độ $f(x)=(\theta+1)x^\theta$ với $0<x<1$, $\theta>-1$ chưa biết. Mẫu quan sát có trung bình $\bar x=0{,}75$.',
 pt(r'Ước lượng $\theta$ bằng phương pháp mômen.', S(r'$$E(X)=\int_0^1(\theta+1)x^{\theta+1}dx=\frac{\theta+1}{\theta+2}.$$<p>Cho $E(X)=\bar x$:</p>$$\frac{\theta+1}{\theta+2}=0.75\iff\theta+1=0.75\theta+1.5\iff\hat\theta=2.$$'), N(2,r'$\hat\theta$')), lv=3)
D.append(dang('d44','Ước lượng điểm: không chệch, hiệu quả',4,
 r'Đề cho một mẫu $(X_1,\dots,X_n)$ và các biểu thức $\theta_1,\theta_2$, hỏi “không chệch không”, “cái nào tốt hơn”.',
 r'''<ul><li><b>Không chệch:</b> $E(\hat\theta)=\theta$. Với tổ hợp tuyến tính $\sum c_iX_i$ ước lượng $\mu$: không chệch khi và chỉ khi $\sum c_i=1$.</li><li><b>Hiệu quả hơn:</b> trong hai ước lượng cùng không chệch, chọn cái có phương sai nhỏ hơn. $V\big(\sum c_iX_i\big)=\sigma^2\sum c_i^2$.</li><li><b>Mômen:</b> giải $E(X)=\bar x$.</li><li><b>Hợp lý cực đại:</b> lập $\ln L(\theta)$, đạo hàm bằng 0, kiểm tra đạo hàm cấp hai âm.</li></ul>''',
 ['Tính $V(X_1-X_2)=V(X_1)-V(X_2)$. Hệ số âm khi bình phương vẫn cộng.','So sánh phương sai khi chưa kiểm tra tính không chệch.','Trả lời “tốt hơn” mà không nói theo nghĩa nào (phương sai nhỏ hơn, tức hiệu quả hơn).'],
 [b1,b2,b3,b4,b5], de='Câu 4 ý (1) MI2020 kỳ 2024.1.'))
