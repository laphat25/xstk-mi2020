from lib import *
from hinh import mach
from itertools import combinations, permutations, product
CO, KHONG = 'Có', 'Không'
D = []

# ---------- 1.1
b1 = bai('Một câu lạc bộ có 7 nam và 5 nữ. Cần chọn 5 người vào ban tổ chức.',
 pt('Có bao nhiêu cách chọn để có đúng 2 nữ?', S(r'<p>Chọn 2 nữ từ 5 nữ, rồi 3 nam từ 7 nam. Hai công đoạn nối tiếp nên dùng quy tắc nhân:</p>$$C_5^2\cdot C_7^3=10\cdot35=350.$$'), Z(350, chk=sum(1 for c in combinations(range(12),5) if sum(x>=7 for x in c)==2))),
 pt('Có bao nhiêu cách chọn để có ít nhất 1 nữ?', S(r'<p>Đếm phần bù (không có nữ nào) nhanh hơn đếm trực tiếp:</p>$$C_{12}^5-C_7^5=792-21=771.$$'), Z(771, chk=sum(1 for c in combinations(range(12),5) if any(x>=7 for x in c)))))
b2 = bai('Một két sắt dùng mã gồm 6 chữ số, mỗi chữ số từ 0 đến 9.',
 pt('Có bao nhiêu mã gồm 6 chữ số đôi một khác nhau?', S(r'<p>Có thứ tự, không lặp nên dùng chỉnh hợp:</p>$$A_{10}^6=10\cdot9\cdot8\cdot7\cdot6\cdot5=151200.$$'), Z(151200, chk=math.perm(10,6))),
 pt('Có bao nhiêu mã chứa đúng hai chữ số 9?', S(r'<p>Chọn 2 vị trí cho chữ số 9, bốn vị trí còn lại mỗi vị trí có 9 cách (khác 9):</p>$$C_6^2\cdot9^4=15\cdot6561=98415.$$'), Z(98415, chk=sum(1 for i in range(10**6) if f'{i:06d}'.count('9')==2))))
b3 = bai('Xếp 4 cuốn sách Toán khác nhau và 3 cuốn sách Lý khác nhau thành một hàng trên giá.',
 pt('Có bao nhiêu cách xếp để sách cùng môn đứng liền nhau?', S(r'<p>Coi mỗi môn là một khối: hoán vị 2 khối, rồi hoán vị trong từng khối:</p>$$2!\cdot4!\cdot3!=2\cdot24\cdot6=288.$$'), Z(288, chk=sum(1 for p in permutations(range(7)) if sum((p[i]<4)!=(p[i+1]<4) for i in range(6))==1))),
 pt('Có bao nhiêu cách xếp để không có hai cuốn Lý nào đứng cạnh nhau?', S(r'<p>Xếp 4 cuốn Toán trước ($4!$ cách), tạo ra 5 khe (kể cả hai đầu). Đặt 3 cuốn Lý khác nhau vào 3 khe khác nhau, có thứ tự:</p>$$4!\cdot A_5^3=24\cdot60=1440.$$'), Z(1440, chk=sum(1 for p in permutations(range(7)) if not any(p[i]>=4 and p[i+1]>=4 for i in range(6))))), lv=2)
b4 = bai('Phân 9 kỹ sư vào ba dự án I, II, III, mỗi dự án cần lần lượt 4, 3, 2 người.',
 pt('Có bao nhiêu cách phân công?', S(r'<p>Chọn lần lượt cho từng dự án:</p>$$C_9^4\cdot C_5^3\cdot C_2^2=\frac{9!}{4!\,3!\,2!}=1260.$$'), Z(1260, chk=C_(9,4)*C_(5,3))),
 pt('Có bao nhiêu cách phân công để An và Bình cùng một dự án?', S(r'<p>Chia theo dự án mà hai người cùng vào, rồi phân 7 người còn lại:</p><ul><li>Dự án I: còn thiếu 2 người: $C_7^2C_5^3=210$.</li><li>Dự án II: còn thiếu 1 người: $C_7^4C_3^1=105$.</li><li>Dự án III: đã đủ: $C_7^4C_3^3=35$.</li></ul><p>Tổng cộng $210+105+35=350$ cách.</p>'), Z(350, chk=F(1260*(6+3+1),36))), lv=2)
b5 = bai('Phòng máy có 12 máy chủ ảo giống hệt nhau, cần chia hết cho 4 nhóm nghiên cứu (phân biệt).',
 pt('Có bao nhiêu cách chia, cho phép có nhóm không nhận máy nào?', S(r'<p>Đếm nghiệm nguyên không âm của $x_1+x_2+x_3+x_4=12$ bằng cách đặt 3 vách ngăn vào dãy 12 máy:</p>$$C_{12+3}^3=C_{15}^3=455.$$'), Z(455, chk=sum(1 for p in product(range(13),repeat=3) if sum(p)<=12))),
 pt('Có bao nhiêu cách chia để nhóm nào cũng có ít nhất 1 máy?', S(r'<p>Đặt $y_i=x_i-1\ge0$, khi đó $y_1+\dots+y_4=8$:</p>$$C_{8+3}^3=C_{11}^3=165.$$'), Z(165, chk=sum(1 for p in product(range(1,13),repeat=3) if sum(p)<=11))),
 pt('Có bao nhiêu cách chia để nhóm thứ nhất có ít nhất 3 máy?', S(r'<p>Đưa trước 3 máy cho nhóm thứ nhất, chia tự do 9 máy còn lại:</p>$$C_{9+3}^3=C_{12}^3=220.$$'), Z(220, chk=sum(1 for p in product(range(13),repeat=3) if sum(p)<=12 and p[0]>=3))), lv=3)
D.append(dang('d11', 'Bài toán đếm và giải tích kết hợp', 1,
 'Đề hỏi “có bao nhiêu cách”, hoặc cần đếm số kết quả thuận lợi trước khi tính xác suất.',
 r'''<p>Trả lời lần lượt ba câu hỏi:</p><ol><li><b>Có thứ tự không?</b> Có thứ tự và không lặp: $A_n^k=\dfrac{n!}{(n-k)!}$. Không thứ tự: $C_n^k=\dfrac{n!}{k!(n-k)!}$.</li><li><b>Có được lặp không?</b> Có thứ tự, được lặp: $n^k$. Chia $n$ vật giống nhau cho $k$ nhóm: $C_{n+k-1}^{k-1}$.</li><li><b>Nối tiếp hay chia trường hợp?</b> Các bước nối tiếp thì nhân, các trường hợp rời nhau thì cộng.</li></ol><p>Gặp “ít nhất một” hãy thử đếm phần bù.</p>''',
 ['Dùng $A_n^k$ khi thứ tự không quan trọng, làm kết quả lớn gấp $k!$ lần.', 'Đếm trùng khi chọn trước 1 phần tử “cho chắc có” rồi chọn tiếp phần còn lại. Với “ít nhất 1”, dùng phần bù.', 'Quên phân biệt vật giống nhau và vật khác nhau.'],
 [b1,b2,b3,b4,b5], de='Thường không đứng riêng trong đề cuối kỳ, nhưng là bước đầu của câu 1 và câu 2.'))

# ---------- 1.2
b1 = bai('Một hộp có 15 linh kiện, trong đó 4 linh kiện lỗi. Lấy ngẫu nhiên cùng lúc 3 linh kiện.',
 pt('Tính xác suất có đúng 1 linh kiện lỗi.', S(r'$$P=\frac{C_4^1\,C_{11}^2}{C_{15}^3}=\frac{4\cdot55}{455}=\frac{44}{91}\approx[[44/91]].$$'), N(44/91, chk=stats.hypergeom.pmf(1,15,4,3))),
 pt('Tính xác suất có ít nhất 1 linh kiện lỗi.', S(r'<p>Biến cố đối là cả 3 đều tốt:</p>$$P=1-\frac{C_{11}^3}{C_{15}^3}=1-\frac{165}{455}=\frac{58}{91}\approx[[58/91]].$$'), N(58/91, chk=1-stats.hypergeom.pmf(0,15,4,3))))
b2 = bai('Năm người vào thang máy ở tầng trệt của toà nhà có 8 tầng phía trên. Mỗi người ra ngẫu nhiên ở một trong 8 tầng, độc lập với nhau.',
 pt('Tính xác suất để 5 người ra ở 5 tầng khác nhau.', S(r'<p>Số kết quả đồng khả năng: $8^5=32768$. Số kết quả thuận lợi: $A_8^5=6720$.</p>$$P=\frac{6720}{32768}\approx[[6720/32768]].$$'), N(6720/32768, chk=sum(1 for p in product(range(8),repeat=5) if len(set(p))==5)/8**5)),
 pt('Tính xác suất để có đúng 2 người ra ở tầng cao nhất.', S(r'<p>Chọn 2 người ra tầng cao nhất, 3 người còn lại mỗi người có 7 lựa chọn:</p>$$P=\frac{C_5^2\cdot7^3}{8^5}=\frac{3430}{32768}\approx[[3430/32768]].$$'), N(3430/32768, chk=stats.binom.pmf(2,5,1/8))))
b3 = bai('Có 20 thẻ đánh số từ 1 đến 20. Rút ngẫu nhiên cùng lúc 2 thẻ.',
 pt('Tính xác suất tổng hai số trên thẻ là số chẵn.', S(r'<p>Tổng chẵn khi hai số cùng chẵn hoặc cùng lẻ; có 10 số chẵn, 10 số lẻ:</p>$$P=\frac{C_{10}^2+C_{10}^2}{C_{20}^2}=\frac{90}{190}=\frac{9}{19}\approx[[9/19]].$$'), N(9/19, chk=sum((a+b)%2==0 for a,b in combinations(range(1,21),2))/190)),
 pt('Tính xác suất tích hai số chia hết cho 3.', S(r'<p>Có 6 số chia hết cho 3 là 3, 6, …, 18. Tích không chia hết cho 3 khi cả hai số đều thuộc 14 số còn lại:</p>$$P=1-\frac{C_{14}^2}{C_{20}^2}=1-\frac{91}{190}=\frac{99}{190}\approx[[99/190]].$$'), N(99/190, chk=sum(a*b%3==0 for a,b in combinations(range(1,21),2))/190)))
b4 = bai('An và Bình hẹn gặp nhau ở thư viện trong khoảng từ 8 giờ đến 9 giờ. Mỗi người đến vào một thời điểm ngẫu nhiên trong khoảng đó, độc lập với nhau. Nếu đến trước, An đợi 20 phút, còn Bình chỉ đợi 10 phút rồi về.',
 pt('Tính xác suất để hai người gặp nhau.', S(r'<p>Gọi $x,y$ (phút) là thời điểm đến của An và Bình; $(x,y)$ rải đều trên hình vuông $[0;60]^2$. Hai người gặp nhau khi</p><ul><li>An đến trước: $0\le y-x\le20$;</li><li>Bình đến trước: $0\le x-y\le10$.</li></ul><p>Phần không gặp là hai tam giác vuông cân có cạnh $60-20=40$ và $60-10=50$:</p>$$P=1-\frac{\frac12\cdot40^2+\frac12\cdot50^2}{60^2}=1-\frac{2050}{3600}=\frac{31}{72}\approx[[31/72]].$$'), N(31/72, chk=dq(lambda x,y:1/3600,0,60,lambda x:max(0,x-10),lambda x:min(60,x+20)))), lv=2)
p5 = (C_(45,6)+5*C_(45,5))/C_(50,6)
b5 = bai('Một lô hàng có 50 sản phẩm, trong đó 5 phế phẩm. Bên mua lấy ngẫu nhiên 6 sản phẩm và nhận lô nếu có không quá 1 phế phẩm.',
 pt('Tính xác suất lô hàng được nhận.', S(r'<p>Số phế phẩm trong 6 sản phẩm là 0 hoặc 1:</p>$$P=\frac{C_{45}^6+C_5^1C_{45}^5}{C_{50}^6}=\frac{[[C_(45,6)]]+5\cdot[[C_(45,5)]]}{[[C_(50,6)]]}\approx[[p5]].$$'), N(p5, chk=stats.hypergeom.cdf(1,50,5,6))),
 pt('Biết lô được nhận, tính xác suất trong 6 sản phẩm lấy ra không có phế phẩm nào.', S(r'$$P=\frac{C_{45}^6}{C_{45}^6+C_5^1C_{45}^5}=\frac{[[C_(45,6)]]}{[[C_(45,6)+5*C_(45,5)]]}=\frac{4}{7}\approx[[4/7]].$$'), N(4/7, chk=stats.hypergeom.pmf(0,50,5,6)/stats.hypergeom.cdf(1,50,5,6))), lv=2)
D.append(dang('d12', 'Xác suất cổ điển và hình học', 1,
 'Các kết quả đồng khả năng: rút thẻ, lấy sản phẩm, xếp chỗ. Với thời điểm hay vị trí ngẫu nhiên, dùng xác suất hình học.',
 r'''<ol><li>Mô tả rõ một kết quả của phép thử, tính số kết quả $n$ (hoặc độ đo $|\Omega|$).</li><li>Đếm số kết quả thuận lợi $m$ theo <b>cùng cách mô tả</b>.</li><li>$P(A)=\dfrac mn$, hoặc $P(A)=\dfrac{|A|}{|\Omega|}$ với bài hình học.</li></ol><p>Lấy cùng lúc $k$ sản phẩm từ lô $N$ sản phẩm có $M$ sản phẩm loại A: $P(\text{đúng }i\text{ loại A})=\dfrac{C_M^iC_{N-M}^{k-i}}{C_N^k}$.</p>''',
 ['Tử số đếm có thứ tự, mẫu số đếm không thứ tự (hoặc ngược lại).', 'Coi các kết quả không đồng khả năng là đồng khả năng, ví dụ tổng hai xúc xắc.', 'Bài gặp mặt: vẽ hình trước, chú ý thời gian đợi của hai người có thể khác nhau.'],
 [b1,b2,b3,b4,b5], de='Hay ghép với kỳ vọng ở câu 2: rút vài tờ tiền, vài sản phẩm rồi tính trung bình.'))

# ---------- 1.3
b1 = bai('Khảo sát sinh viên một viện: 45% biết Python, 30% biết Java và 18% biết cả hai. Chọn ngẫu nhiên một sinh viên.',
 pt('Biết sinh viên này biết Python, tính xác suất người đó biết Java.', S(r'<p>Gọi $A$: “biết Python”, $B$: “biết Java”.</p>$$P(B|A)=\frac{P(AB)}{P(A)}=\frac{0.18}{0.45}=0.4.$$'), N(0.4)),
 pt('Biết sinh viên này biết ít nhất một trong hai ngôn ngữ, tính xác suất người đó biết cả hai.', S(r'$$P(A+B)=0.45+0.3-0.18=0.57.$$<p>Vì $AB\subset A+B$ nên</p>$$P(AB\,|\,A+B)=\frac{P(AB)}{P(A+B)}=\frac{0.18}{0.57}\approx[[.18/.57]].$$'), N(.18/.57)))
b2 = bai('Trong 10 viên pin có 3 viên hỏng. Thử lần lượt từng viên, không thử lại viên đã thử.',
 pt('Tính xác suất viên hỏng đầu tiên xuất hiện ở lần thử thứ ba.', S(r'<p>Hai lần đầu gặp pin tốt, lần ba gặp pin hỏng. Công thức nhân:</p>$$P=\frac7{10}\cdot\frac69\cdot\frac38=\frac{7}{40}=0.175.$$'), N(.175, chk=sum(1 for p in permutations(range(10),3) if p[0]>2 and p[1]>2 and p[2]<=2)/720)),
 pt('Tính xác suất lần thử thứ hai gặp pin hỏng.', S(r'<p>Gọi $H_i$: “lần $i$ gặp pin hỏng”. Chia theo lần 1:</p>$$P(H_2)=\frac3{10}\cdot\frac29+\frac7{10}\cdot\frac39=0.3.$$<p>Do tính đối xứng, xác suất gặp pin hỏng ở lần nào cũng bằng $\tfrac3{10}$.</p>'), N(.3, chk=sum(1 for p in permutations(range(10),2) if p[1]<=2)/90)),
 pt('Biết lần thứ hai gặp pin hỏng, tính xác suất lần thứ nhất gặp pin tốt.', S(r'$$P(\bar H_1|H_2)=\frac{P(\bar H_1H_2)}{P(H_2)}=\frac{\frac7{10}\cdot\frac39}{0.3}=\frac79\approx[[7/9]].$$'), N(7/9, chk=sum(1 for p in permutations(range(10),2) if p[1]<=2 and p[0]>2)/sum(1 for p in permutations(range(10),2) if p[1]<=2))))
b3 = bai('Trung tâm dữ liệu có một máy chủ chính và một máy dự phòng. Trong một tháng, xác suất máy chính hỏng là 0,04; máy dự phòng hỏng là 0,06; cả hai cùng hỏng là 0,01.',
 pt('Tính xác suất có đúng một máy hỏng.', S(r'<p>Gọi $A,B$ là biến cố máy chính, máy dự phòng hỏng.</p>$$P(A\bar B)+P(\bar AB)=(0.04-0.01)+(0.06-0.01)=0.08.$$'), N(.08)),
 pt('Biết máy chính hỏng, tính xác suất máy dự phòng vẫn hoạt động.', S(r'$$P(\bar B|A)=\frac{P(A)-P(AB)}{P(A)}=\frac{0.03}{0.04}=0.75.$$'), N(.75)),
 pt('Hai máy hỏng có độc lập với nhau không?', S(r'<p>$P(A)P(B)=0.04\cdot0.06=0.0024\ne0.01=P(AB)$ nên $A$ và $B$ <b>không độc lập</b>. Máy chính hỏng làm khả năng máy dự phòng hỏng tăng từ $0.06$ lên $P(B|A)=0.25$.</p>'), C([CO,KHONG],1,'Độc lập?')), lv=2)
b4 = bai('Một học viên thi sát hạch lái xe tối đa 3 lần. Xác suất đỗ ở lần 1 là 0,6; nếu trượt lần 1 thì xác suất đỗ lần 2 là 0,75; nếu trượt cả hai lần thì xác suất đỗ lần 3 là 0,8.',
 pt('Tính xác suất học viên này đỗ.', S(r'<p>Biến cố đối là trượt cả ba lần:</p>$$P=1-0.4\cdot0.25\cdot0.2=0.98.$$'), N(.98, chk=.6+.4*.75+.4*.25*.8, tol=.0006)),
 pt('Biết học viên đã đỗ, tính xác suất người đó đỗ ở lần thi thứ hai.', S(r'$$P=\frac{0.4\cdot0.75}{0.98}=\frac{0.3}{0.98}\approx[[.3/.98]].$$'), N(.3/.98)), lv=2)
b5 = bai('Ba xạ thủ bắn độc lập, mỗi người một viên vào cùng bia, xác suất trúng lần lượt là 0,5; 0,6; 0,8.',
 pt('Tính xác suất có đúng 2 viên trúng.', S(r'<p>Chia theo người bắn trượt:</p>$$0.5\cdot0.6\cdot0.2+0.5\cdot0.4\cdot0.8+0.5\cdot0.6\cdot0.8=0.06+0.16+0.24=0.46.$$'), N(.46, chk=sum((.5)*(.6 if b else .4)*(.8 if c else .2) for a,b,c in product([0,1],repeat=3) if a+b+c==2))),
 pt('Biết có đúng 2 viên trúng, tính xác suất người thứ ba bắn trượt.', S(r'<p>Trong 0,46 ở trên, trường hợp người thứ ba trượt chiếm $0.06$:</p>$$P=\frac{0.06}{0.46}\approx[[.06/.46]].$$'), N(.06/.46)), lv=2)
D.append(dang('d13', 'Xác suất có điều kiện, công thức nhân', 1,
 'Đề có cụm “biết rằng”, “nếu đã”, “trong số những”, hoặc các bước xảy ra lần lượt (rút không hoàn lại, thi nhiều lần).',
 r'''$$P(A|B)=\frac{P(AB)}{P(B)},\qquad P(A_1A_2A_3)=P(A_1)P(A_2|A_1)P(A_3|A_1A_2).$$<ol><li>Đặt tên biến cố, viết các dữ kiện thành $P(A)$, $P(AB)$, $P(A|B)$. Phân biệt rõ “cả hai” ($AB$) với “nếu… thì” ($A|B$).</li><li>Viết biến cố cần tính theo các biến cố đã đặt.</li><li>Với bài nhiều bước, nhân dọc theo thứ tự thời gian; các khả năng khác nhau thì cộng lại.</li></ol><p>$A,B$ độc lập khi và chỉ khi $P(AB)=P(A)P(B)$.</p>''',
 ['Nhân $P(A)P(B)$ khi đề không cho độc lập.', 'Nhầm $P(A|B)$ với $P(AB)$ hoặc với $P(B|A)$.', 'Nhầm “xung khắc” ($AB=\\varnothing$) với “độc lập”.'],
 [b1,b2,b3,b4,b5], de='Ý (b) của câu 1 gần như luôn là một xác suất có điều kiện.'))

# ---------- 1.4
b1 = bai('Một bài trắc nghiệm có 8 câu, mỗi câu 4 phương án và chỉ một phương án đúng. Một sinh viên chọn ngẫu nhiên tất cả các câu.',
 pt('Tính xác suất sinh viên đúng 3 câu.', S(r'<p>Dãy 8 phép thử Bernoulli, $p=0.25$:</p>$$P_8(3)=C_8^3\cdot0.25^3\cdot0.75^5\approx[[C_(8,3)*.25**3*.75**5]].$$'), N(C_(8,3)*.25**3*.75**5, chk=stats.binom.pmf(3,8,.25))),
 pt('Tính xác suất sinh viên đúng ít nhất 2 câu.', S(r'$$P=1-P_8(0)-P_8(1)=1-0.75^8-8\cdot0.25\cdot0.75^7\approx1-[[.75**8]]-[[2*.75**7]]=[[1-.75**8-2*.75**7]].$$'), N(1-.75**8-2*.75**7, chk=stats.binom.sf(1,8,.25))))
b2 = bai('Mỗi gói tin gửi qua một đường truyền bị lỗi với xác suất 0,02, độc lập với các gói khác.',
 pt('Gửi 50 gói tin, tính xác suất có ít nhất 1 gói lỗi.', S(r'$$P=1-0.98^{50}\approx1-[[.98**50]]=[[1-.98**50]].$$'), N(1-.98**50, chk=stats.binom.sf(0,50,.02))),
 pt('Cần gửi ít nhất bao nhiêu gói để xác suất có ít nhất 1 gói lỗi không nhỏ hơn 0,9?', S(r'<p>Cần $1-0.98^n\ge0.9\iff0.98^n\le0.1$. Lấy logarit, chú ý $\ln0.98<0$ nên đổi chiều:</p>$$n\ge\frac{\ln0.1}{\ln0.98}\approx[[math.log(.1)/math.log(.98);2]]\Rightarrow n_{\min}=114.$$'), Z(114, chk=next(n for n in range(1,999) if 1-.98**n>=.9))))
b3 = bai('Hai đội A và B đấu với nhau, đội nào thắng trước 3 ván thì thắng chung cuộc và trận đấu dừng. Xác suất A thắng mỗi ván là 0,6, không có ván hoà, các ván độc lập.',
 pt('Tính xác suất trận đấu kết thúc sau đúng 4 ván.', S(r'<p>Đội thắng chung cuộc phải thắng ván 4 và thắng đúng 2 trong 3 ván đầu. Có hai khả năng:</p>$$\underbrace{C_3^2\,0.6^2\cdot0.4\cdot0.6}_{A\text{ thắng}}+\underbrace{C_3^2\,0.4^2\cdot0.6\cdot0.4}_{B\text{ thắng}}=0.2592+0.1152=0.3744.$$'), N(.3744, chk=sum(math.prod(.6 if x else .4 for x in p) for p in product([0,1],repeat=4) if (sum(p[:3])==2 and p[3]==1) or (sum(p[:3])==1 and p[3]==0)))),
 pt('Tính xác suất đội A thắng chung cuộc.', S(r'<p>A thắng sau 3, 4 hoặc 5 ván; ván cuối luôn do A thắng:</p>$$0.6^3+C_3^2\,0.6^3\cdot0.4+C_4^2\,0.6^3\cdot0.4^2=0.216+0.2592+0.20736\approx[[.68256]].$$'), N(.68256, chk=stats.binom.sf(2,5,.6))), lv=2)
pa = stats.binom.sf(9,12,.9)
b4 = bai('Một hệ thống gồm 12 cảm biến hoạt động độc lập, mỗi cảm biến hoạt động tốt với xác suất 0,9. Hệ thống vận hành được khi có ít nhất 10 cảm biến tốt.',
 pt('Tính xác suất hệ thống vận hành được.', S(r'$$P=C_{12}^{10}0.9^{10}0.1^2+C_{12}^{11}0.9^{11}0.1+0.9^{12}\approx[[66*.9**10*.01]]+[[12*.9**11*.1]]+[[.9**12]]=[[pa]].$$'), N(pa, chk=66*.9**10*.01+12*.9**11*.1+.9**12)),
 pt('Biết hệ thống đang vận hành được, tính xác suất cả 12 cảm biến đều tốt.', S(r'$$P=\frac{0.9^{12}}{P(\text{vận hành})}\approx\frac{[[.9**12]]}{[[pa]]}\approx[[.9**12/pa]].$$'), N(.9**12/pa)), lv=2)
pb = 1-.9**10-.9**9
b5 = bai('Tỷ lệ sản phẩm lỗi của một dây chuyền là 10%. Kiểm tra ngẫu nhiên 10 sản phẩm.',
 pt('Tính xác suất có ít nhất 2 sản phẩm lỗi.', S(r'$$P(X\ge2)=1-0.9^{10}-10\cdot0.1\cdot0.9^9\approx1-[[.9**10]]-[[.9**9]]=[[pb]].$$'), N(pb, chk=stats.binom.sf(1,10,.1))),
 pt('Biết có ít nhất 2 sản phẩm lỗi, tính xác suất sản phẩm được kiểm tra đầu tiên bị lỗi.', S(r'<p>Gọi $L_1$: “sản phẩm đầu tiên lỗi”. Khi $L_1$ xảy ra, để có ít nhất 2 sản phẩm lỗi thì 9 sản phẩm còn lại phải có ít nhất 1 lỗi:</p>$$P(L_1\cdot\{X\ge2\})=0.1\cdot(1-0.9^9)\approx[[.1*(1-.9**9)]].$$$$P(L_1|X\ge2)\approx\frac{[[.1*(1-.9**9)]]}{[[pb]]}\approx[[.1*(1-.9**9)/pb]].$$'), N(.1*(1-.9**9)/pb, chk=sum(math.prod(.1 if x else .9 for x in p) for p in product([0,1],repeat=10) if p[0] and sum(p)>=2)/pb)), lv=3)
D.append(dang('d14', 'Công thức Bernoulli', 1,
 'Lặp lại một phép thử $n$ lần độc lập, mỗi lần chỉ quan tâm xảy ra hay không, xác suất $p$ không đổi.',
 r'''$$P_n(k)=C_n^k\,p^k(1-p)^{n-k}.$$<ul><li><b>Ít nhất một lần:</b> $1-(1-p)^n$.</li><li><b>Tìm $n$ để xác suất có ít nhất một lần $\ge\gamma$:</b> $n\ge\dfrac{\ln(1-\gamma)}{\ln(1-p)}$, làm tròn lên.</li><li><b>Dừng khi đủ $r$ lần thành công ở đúng lần thứ $n$:</b> lần cuối bắt buộc thành công, nên xác suất là $C_{n-1}^{r-1}p^r(1-p)^{n-r}$.</li></ul>''',
 ['Bài “dừng khi đủ”: dùng $C_n^r$ thay vì $C_{n-1}^{r-1}$.', 'Chia hai vế cho $\\ln(1-p)<0$ mà quên đổi chiều bất đẳng thức.', 'Dùng Bernoulli khi lấy không hoàn lại từ lô nhỏ. Trường hợp đó phải dùng tổ hợp.'],
 [b1,b2,b3,b4,b5]))

# ---------- 1.5
b1 = bai(r'Cho hai sự kiện $A,B$ với $P(A)=0{,}5$; $P(B)=0{,}45$ và $P(A\bar B)=0{,}3$.',
 pt(r'$A$ và $B$ có xung khắc không? Tính $P(AB)$.', S(r'<p>Vì $P(A)=P(AB)+P(A\bar B)$ nên</p>$$P(AB)=0.5-0.3=0.2\ne0.$$<p>Vậy $A,B$ <b>không xung khắc</b>.</p>'), N(.2,r'$P(AB)$'), C([CO,KHONG],1,'Xung khắc?')),
 pt(r'$A$ và $B$ có độc lập không?', S(r'<p>$P(A)P(B)=0.5\cdot0.45=0.225\ne0.2=P(AB)$, vậy $A,B$ <b>không độc lập</b>.</p>'), C([CO,KHONG],1,'Độc lập?')),
 pt(r'Tính $P(A+B)$ và $P(\bar A\bar B)$.', S(r'$$P(A+B)=0.5+0.45-0.2=0.75,\qquad P(\bar A\bar B)=1-P(A+B)=0.25.$$'), N(.75,r'$P(A+B)$'), N(.25,r'$P(\bar A\bar B)$')))
def he(f, ps):  # duyệt mọi trạng thái; ps = xác suất hỏng
    r=[]
    for st in product([0,1],repeat=len(ps)):  # 1 = tốt
        r.append((st, math.prod((1-p) if s else p for s,p in zip(st,ps)), f(*st)))
    return r
R=he(lambda a,b,c: a and (b or c),[.05,.1,.2])
b2 = bai('Tín hiệu đi từ M đến N qua các khối A, B, C như hình vẽ. Các khối hoạt động độc lập, xác suất hỏng của A, B, C lần lượt là 0,05; 0,1; 0,2.'+mach([['B'],['C']],['A']),
 pt('Tính xác suất hệ hoạt động (tín hiệu đi được từ M đến N).', S(r'<p>A nối tiếp với cụm song song (B, C). Cụm (B, C) chỉ hỏng khi cả hai cùng hỏng: $1-0.1\cdot0.2=0.98$.</p>$$P(H)=0.95\cdot0.98=0.931.$$'), N(.931, chk=sum(p for s,p,o in R if o))),
 pt('Biết hệ bị hỏng, tính xác suất khối B hỏng.', S(r'<p>$P(\bar H)=0.069$. Tính phần “B hỏng và hệ hỏng” bằng cách trừ đi phần “B hỏng nhưng hệ vẫn chạy” (khi đó A và C phải tốt):</p>$$P(\bar B\bar H)=0.1-0.1\cdot0.95\cdot0.8=0.024.$$$$P(\bar B|\bar H)=\frac{0.024}{0.069}\approx[[24/69]].$$'), N(24/69, chk=sum(p for s,p,o in R if not o and not s[1])/sum(p for s,p,o in R if not o))), lv=2)
R=he(lambda a,b,c: (a and b) or c,[.05,.05,.1])
b3 = bai('Hệ thống cấp điện từ M đến N gồm hai nhánh song song như hình vẽ. Các trạm hoạt động độc lập; A và B hỏng với xác suất 0,05, C hỏng với xác suất 0,1.'+mach([['A','B'],['C']]),
 pt('Tính xác suất hệ hoạt động bình thường.', S(r'<p>Nhánh trên chạy khi A và B cùng tốt: $0.95^2=0.9025$. Nhánh dưới chạy với xác suất $0.9$. Hệ hỏng khi cả hai nhánh hỏng:</p>$$P(H)=1-(1-0.9025)\cdot0.1=1-0.00975=[[.99025;5]].$$'), N(.99025, chk=sum(p for s,p,o in R if o), tol=.0004)),
 pt('Biết hệ đang hoạt động, tính xác suất trạm C bị hỏng.', S(r'<p>C hỏng mà hệ vẫn chạy thì nhánh trên phải tốt:</p>$$P(\bar C|H)=\frac{0.1\cdot0.9025}{0.99025}\approx[[.09025/.99025]].$$'), N(.09025/.99025, chk=sum(p for s,p,o in R if o and not s[2])/sum(p for s,p,o in R if o))), lv=2)
b4 = bai(r'Cho $P(A)=0{,}7$ và $P(B)=0{,}6$.',
 pt(r'Tìm giá trị nhỏ nhất và lớn nhất có thể có của $P(AB)$.', S(r'<p>Từ $P(A+B)=P(A)+P(B)-P(AB)\le1$ suy ra $P(AB)\ge0.7+0.6-1=0.3$.</p><p>Mặt khác $AB\subset B$ nên $P(AB)\le0.6$. Dấu bằng đạt được khi $A+B=\Omega$ và khi $B\subset A$.</p>$$0.3\le P(AB)\le0.6.$$'), N(.3,'Nhỏ nhất'), N(.6,'Lớn nhất')),
 pt(r'Nếu $A,B$ độc lập, tính $P(A\,|\,A+B)$.', S(r'<p>$P(A+B)=1-0.3\cdot0.4=0.88$. Vì $A\subset A+B$ nên</p>$$P(A|A+B)=\frac{P(A)}{P(A+B)}=\frac{0.7}{0.88}\approx[[.7/.88]].$$'), N(.7/.88)), lv=2)
b5 = bai(r'Ba sự kiện $A,B,C$ độc lập toàn bộ với xác suất lần lượt 0,3; 0,4; 0,5.',
 pt('Tính xác suất có ít nhất một sự kiện xảy ra.', S(r'$$P(A+B+C)=1-P(\bar A)P(\bar B)P(\bar C)=1-0.7\cdot0.6\cdot0.5=0.79.$$'), N(.79)),
 pt('Tính xác suất có đúng một sự kiện xảy ra.', S(r'$$P(A\bar B\bar C)+P(\bar AB\bar C)+P(\bar A\bar BC)=0.3\cdot0.6\cdot0.5+0.7\cdot0.4\cdot0.5+0.7\cdot0.6\cdot0.5=0.09+0.14+0.21=0.44.$$'), N(.44, chk=sum(math.prod(q if s else 1-q for s,q in zip(p,(.3,.4,.5))) for p in product([0,1],repeat=3) if sum(p)==1))),
 pt(r'Biết có đúng một sự kiện xảy ra, tính xác suất đó là $C$.', S(r'$$P=\frac{0.21}{0.44}\approx[[.21/.44]].$$'), N(.21/.44)))
D.append(dang('d15', 'Phép toán sự kiện và độ tin cậy hệ thống', 1,
 r'Đề cho vài con số $P(A)$, $P(B)$, $P(A\bar B)$… và hỏi xung khắc, độc lập, $P(A+B)$; hoặc cho sơ đồ mạch nối tiếp, song song.',
 r'''<ul><li>Tách một sự kiện theo sự kiện khác: $P(A)=P(AB)+P(A\bar B)$.</li><li>Công thức cộng: $P(A+B)=P(A)+P(B)-P(AB)$.</li><li>De Morgan: $\overline{A+B}=\bar A\bar B$, $\overline{AB}=\bar A+\bar B$.</li></ul><p><b>Hệ thống:</b> nối tiếp thì nhân xác suất <i>tốt</i>; song song thì nhân xác suất <i>hỏng</i>. Làm từ cụm nhỏ ra cụm lớn.</p><p><b>“Hệ hỏng, tính xác suất khối A hỏng”:</b> $P(\bar A|\bar H)=\dfrac{P(\bar A\bar H)}{P(\bar H)}$. Tính $P(\bar A\bar H)$ bằng cách giả sử A hỏng rồi xem phần còn lại phải hỏng thế nào.</p>''',
 ['Cho rằng xung khắc thì độc lập. Hai sự kiện có xác suất dương mà xung khắc thì chắc chắn không độc lập.', 'Nhân xác suất tốt cho mạch song song.', r'Tính $P(\bar A\bar H)$ bằng $P(\bar A)P(\bar H)$: sai vì khối A và cả hệ không độc lập.'],
 [b1,b2,b3,b4,b5], de='Câu 1 của MI2020 kỳ 2024.1 (phép toán sự kiện) và 2025.1 (sơ đồ trạm điện).'))

# ---------- 1.6
b1 = bai('Một cửa hàng nhập cùng loại bóng đèn từ ba nhà máy I, II, III với tỷ lệ 50%, 30%, 20%. Tỷ lệ bóng lỗi của ba nhà máy lần lượt là 1%, 2%, 4%.',
 pt('Lấy ngẫu nhiên một bóng, tính xác suất bóng đó bị lỗi.', S(r'<p>Gọi $H_i$: “bóng của nhà máy $i$”, $L$: “bóng lỗi”. $\{H_1,H_2,H_3\}$ là hệ đầy đủ.</p>$$P(L)=0.5\cdot0.01+0.3\cdot0.02+0.2\cdot0.04=0.005+0.006+0.008=0.019.$$'), N(.019)),
 pt('Biết bóng lấy ra bị lỗi, tính xác suất bóng đó do nhà máy III sản xuất.', S(r'$$P(H_3|L)=\frac{0.2\cdot0.04}{0.019}=\frac{8}{19}\approx[[8/19]].$$'), N(8/19)))
b2 = bai('Trong số thư gửi đến một hộp thư, 25% là thư rác. Bộ lọc đánh dấu đúng 96% thư rác, nhưng cũng đánh dấu nhầm 3% thư thường.',
 pt('Tính xác suất một thư bất kỳ bị đánh dấu là thư rác.', S(r'<p>Gọi $R$: “thư rác”, $D$: “bị đánh dấu”.</p>$$P(D)=0.25\cdot0.96+0.75\cdot0.03=0.24+0.0225=0.2625.$$'), N(.2625)),
 pt('Biết thư bị đánh dấu, tính xác suất đó đúng là thư rác.', S(r'$$P(R|D)=\frac{0.24}{0.2625}\approx[[.24/.2625]].$$'), N(.24/.2625)),
 pt('Biết thư không bị đánh dấu, tính xác suất đó lại là thư rác.', S(r'$$P(R|\bar D)=\frac{0.25\cdot0.04}{1-0.2625}=\frac{0.01}{0.7375}\approx[[.01/.7375]].$$'), N(.01/.7375)))
q1,q2 = .03*.92**2, .97*.06**2
b3 = bai('Một lô cảm biến có 3% sản phẩm lỗi. Thiết bị kiểm tra báo “lỗi” với xác suất 0,92 nếu cảm biến lỗi và 0,06 nếu cảm biến tốt.',
 pt('Chọn ngẫu nhiên một cảm biến, tính xác suất thiết bị báo “lỗi”.', S(r'$$P(B)=0.03\cdot0.92+0.97\cdot0.06=0.0276+0.0582=0.0858.$$'), N(.0858)),
 pt('Một cảm biến được kiểm tra hai lần độc lập và cả hai lần đều báo “lỗi”. Tính xác suất cảm biến đó thực sự lỗi.', S(r'<p>Gọi $L$: “cảm biến lỗi”, $B_1,B_2$: hai lần báo lỗi. Khi đã biết tình trạng cảm biến thì hai lần kiểm tra độc lập:</p>$$P(B_1B_2)=0.03\cdot0.92^2+0.97\cdot0.06^2\approx[[q1;6]]+[[q2;6]]=[[q1+q2;6]].$$$$P(L|B_1B_2)=\frac{[[q1;6]]}{[[q1+q2;6]]}\approx[[q1/(q1+q2)]].$$<p>Lưu ý $P(B_1B_2)\ne P(B)^2$: hai lần báo chỉ độc lập <i>có điều kiện</i>.</p>'), N(q1/(q1+q2))), lv=2)
pr = (5+1.2)/12
b4 = bai('Hộp I có 6 bi đỏ, 4 bi xanh; hộp II có 5 bi đỏ, 5 bi xanh. Lấy ngẫu nhiên 2 bi từ hộp I bỏ sang hộp II, trộn đều rồi lấy 1 bi từ hộp II.',
 pt('Tính xác suất bi lấy ra từ hộp II là bi đỏ.', S(r'<p>Gọi $H_i$: “có $i$ bi đỏ trong 2 bi chuyển sang”, $i=0,1,2$:</p>$$P(H_0)=\frac{C_4^2}{C_{10}^2}=\frac{6}{45},\quad P(H_1)=\frac{6\cdot4}{45}=\frac{24}{45},\quad P(H_2)=\frac{C_6^2}{45}=\frac{15}{45}.$$<p>Sau khi chuyển, hộp II có 12 bi, trong đó $5+i$ bi đỏ:</p>$$P(D)=\frac{6}{45}\cdot\frac5{12}+\frac{24}{45}\cdot\frac6{12}+\frac{15}{45}\cdot\frac7{12}=\frac{279}{540}\approx[[pr]].$$'), N(pr, chk=(6*5+24*6+15*7)/540)),
 pt('Biết bi lấy ra là bi đỏ, tính xác suất cả hai bi đã chuyển đều đỏ.', S(r'$$P(H_2|D)=\frac{\frac{15}{45}\cdot\frac7{12}}{\frac{279}{540}}=\frac{105}{279}\approx[[105/279]].$$'), N(105/279)), lv=2)
u,w = .7*5*.02*.98**4, .3*5*.1*.9**4
b5 = bai('Xưởng có hai loại máy: 70% là máy mới (tỷ lệ phế phẩm 2%), 30% là máy cũ (tỷ lệ phế phẩm 10%). Chọn ngẫu nhiên một máy rồi lấy 5 sản phẩm do máy đó làm ra.',
 pt('Tính xác suất có đúng 1 phế phẩm trong 5 sản phẩm.', S(r'<p>Trong mỗi loại máy, số phế phẩm tuân theo công thức Bernoulli:</p>$$P(A)=0.7\cdot C_5^1\,0.02\cdot0.98^4+0.3\cdot C_5^1\,0.1\cdot0.9^4\approx[[u]]+[[w]]=[[u+w]].$$'), N(u+w, chk=.7*stats.binom.pmf(1,5,.02)+.3*stats.binom.pmf(1,5,.1))),
 pt('Biết có đúng 1 phế phẩm, tính xác suất đã chọn phải máy cũ.', S(r'$$P(C|A)\approx\frac{[[w]]}{[[u+w]]}\approx[[w/(u+w)]].$$'), N(w/(u+w))),
 pt('Với điều kiện ở ý trên, lấy thêm 1 sản phẩm của chính máy đó. Tính xác suất sản phẩm này là phế phẩm.', S(r'<p>Dùng công thức đầy đủ lần nữa, với xác suất loại máy <b>đã cập nhật</b>:</p>$$P=[[u/(u+w)]]\cdot0.02+[[w/(u+w)]]\cdot0.1\approx[[(u*.02+w*.1)/(u+w)]].$$'), N((u*.02+w*.1)/(u+w))), lv=3)
D.append(dang('d16', 'Công thức đầy đủ và công thức Bayes', 1,
 'Phép thử có hai giai đoạn: giai đoạn đầu chọn “nguồn” (nhà máy, loại sản phẩm, hộp), giai đoạn sau quan sát kết quả.',
 r'''<ol><li>Đặt hệ đầy đủ $H_1,\dots,H_n$ (các nguồn), kiểm tra tổng xác suất bằng 1.</li><li>Công thức đầy đủ, hỏi xuôi từ nguồn đến kết quả: $$P(A)=\sum_i P(H_i)P(A|H_i).$$</li><li>Công thức Bayes, hỏi ngược từ kết quả về nguồn: $$P(H_k|A)=\frac{P(H_k)P(A|H_k)}{P(A)}.$$</li></ol><p><b>Kiểm tra hai lần cùng báo lỗi:</b> trong mỗi nhánh $H_i$, xác suất hai lần cùng báo là $P(A|H_i)^2$.</p>''',
 ['Không nêu hệ đầy đủ trong bài làm nên bị trừ điểm trình bày.', 'Kiểm tra hai lần: bình phương $P(A)$ thay vì bình phương từng $P(A|H_i)$.', 'Đọc nhầm “báo nhầm 3% thư thường” thành “3% số thư bị báo là thư thường”.'],
 [b1,b2,b3,b4,b5], de='Câu 1 của MI2020 kỳ 2025.2, đúng kiểu kiểm tra hai lần độc lập.'))
