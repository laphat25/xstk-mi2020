from tk import *
D=[]
# ---------- 5.1
M=Mau([(40,44),(44,48),(48,52),(52,56),(56,60)],[8,20,38,24,10],'kg')
b1=bai('Khối lượng tịnh (kg) của 100 bao xi măng rời:'+M.bang('Khối lượng (kg)','Số bao'),
 kd_mean(M.n,M.m,M.s,49.5,'>',.05,'khối lượng tịnh trung bình','có cơ sở cho rằng khối lượng trung bình lớn hơn 49,5 kg','chưa có cơ sở cho rằng khối lượng trung bình lớn hơn 49,5 kg',q='Với mức ý nghĩa 5%, có thể cho rằng khối lượng trung bình lớn hơn 49,5 kg không?',dau=M.dt()))
b2=bai('Một máy được cài đặt để rót trung bình 500 ml vào mỗi chai. Kiểm tra 16 chai thấy trung bình 496,8 ml, độ lệch chuẩn mẫu hiệu chỉnh 5,6 ml. Dung tích có phân phối chuẩn.',
 kd_mean(16,496.8,5.6,500,'!=',.05,'dung tích trung bình máy rót vào mỗi chai','máy đã lệch so với mức cài đặt','chưa đủ cơ sở kết luận máy bị lệch',q='Với mức ý nghĩa 5%, máy có còn hoạt động đúng mức cài đặt không?'),
 kd_mean(16,496.8,5.6,500,'<',.05,'dung tích trung bình máy rót vào mỗi chai','có cơ sở cho rằng máy rót thiếu','chưa có cơ sở cho rằng máy rót thiếu',q='Cũng số liệu và mức ý nghĩa đó, nếu đối thuyết là “máy rót thiếu” thì kết luận thế nào?'), lv=2)
b3=bai('Thời gian phản hồi của một hệ thống có phân phối chuẩn với $\\sigma=12$ ms. Sau khi nâng cấp, đo 36 lần được trung bình 146 ms. Trước nâng cấp, thời gian phản hồi trung bình là 150 ms.',
 kd_mean(36,146,None,150,'<',.01,'thời gian phản hồi trung bình sau nâng cấp','việc nâng cấp đã làm giảm thời gian phản hồi','chưa đủ bằng chứng là việc nâng cấp làm giảm thời gian phản hồi',q='Với mức ý nghĩa 1%, việc nâng cấp có làm giảm thời gian phản hồi không?',sigma=12),
 pt('Tính p-giá trị của phép kiểm định trên. Với mức ý nghĩa 5% kết luận có thay đổi không?', S(r'<p>Kiểm định phía trái nên $p\text{-giá trị}=P(Z\le-2)=\Phi(-2)=[[Phi(-2)]]$.</p><p>$[[Phi(-2)]]>0.01$ nên không bác bỏ ở mức 1%, nhưng $[[Phi(-2)]]<0.05$ nên <b>bác bỏ $H_0$ ở mức 5%</b>. Kết luận phụ thuộc mức ý nghĩa, vì vậy phải chọn $\alpha$ trước khi xem số liệu.</p>'), N(Phi(-2),'p-giá trị'), C(['Có thay đổi','Không thay đổi'],0)), lv=2)
M=Mau([68,70,72,74,76],[3,6,8,5,3],'dB')
b4=bai('Độ ồn (dB) của 25 máy hút bụi cùng loại, giả thiết có phân phối chuẩn:'+M.bang('Độ ồn (dB)','Số máy'),
 kd_mean(M.n,M.m,M.s,73,'<',.05,'độ ồn trung bình','có cơ sở cho rằng độ ồn trung bình thấp hơn 73 dB','chưa có cơ sở cho rằng độ ồn trung bình thấp hơn 73 dB',q='Nhà sản xuất công bố độ ồn trung bình thấp hơn 73 dB. Với mức ý nghĩa 5%, số liệu có ủng hộ công bố này không?',dau=M.dt()), lv=2)
gh=80+1.645*15/sqrt(225)
b5=bai('Một kiểm định $H_0:\\mu=80$, $H_1:\\mu>80$ được thực hiện với mẫu $n=225$, độ lệch chuẩn mẫu $s=15$, mức ý nghĩa 5%.',
 pt('Trung bình mẫu phải vượt quá bao nhiêu thì bác bỏ $H_0$?', S(r'$$\frac{\bar x-80}{15}\sqrt{225}>1.645\iff\bar x>80+1.645\cdot\frac{15}{15}=[[gh]].$$'), N(gh,tol=.01)),
 pt('Nếu thực tế $\\mu=82$, tính xác suất mắc sai lầm loại II.', S(r'<p>Sai lầm loại II là không bác bỏ $H_0$ khi $H_0$ sai. Khi $\mu=82$, $\bar X$ xấp xỉ $N(82;1)$:</p>$$\beta=P(\bar X\le[[gh]]\,|\,\mu=82)=\Phi([[gh-82]])\approx[[Phi(gh-82)]].$$'), N(Phi(gh-82),r'$\beta$')), lv=3)
QT=r'''<p>Trình bày đủ năm bước, mỗi bước đều có điểm:</p><ol><li>Gọi tham số, nêu cặp giả thuyết $H_0,H_1$. Điều <b>cần chứng minh</b> đặt ở $H_1$, dấu “$=$” luôn nằm ở $H_0$.</li><li>Nêu tiêu chuẩn kiểm định và điều kiện dùng nó.</li><li>Tính giá trị quan sát.</li><li>Tìm miền bác bỏ $W_\alpha$: $H_1$ có dấu $>$ thì miền ở bên phải, $<$ thì bên trái, $\ne$ thì hai bên với $\alpha/2$.</li><li>So sánh, kết luận về $H_0$, rồi <b>trả lời bằng lời</b> cho câu hỏi của đề.</li></ol>'''
SAI=['Viết $H_1$ theo kết quả mẫu thay vì theo câu hỏi.','Nói “chấp nhận $H_0$” như thể đã chứng minh $H_0$ đúng. Nên viết “chưa đủ cơ sở bác bỏ $H_0$”.']
D.append(dang('d51','Kiểm định kỳ vọng, một mẫu',5,
 '“Có thể cho rằng trung bình lớn hơn (nhỏ hơn, bằng) … không, với mức ý nghĩa …”.',
 QT+r'''$$n\ge30\text{ hoặc đã biết }\sigma:\ Z_{qs}=\frac{\bar x-\mu_0}s\sqrt n;\qquad n<30,\text{ tổng thể chuẩn}:\ T_{qs}=\frac{\bar x-\mu_0}s\sqrt n\ \text{với }n-1\text{ bậc tự do}.$$''',
 SAI+['Kiểm định một phía mà tra $z_{\\alpha/2}$.'],[b1,b2,b3,b4,b5], de='Ý (c) hoặc (d) câu 4 của các đề năm 2025, câu 5 kỳ 2024.2.'))
# ---------- 5.2
b1=bai('Theo số liệu cũ, 15% khách hàng của một sàn thương mại điện tử hoàn trả hàng. Trong 300 đơn gần đây có 60 đơn hoàn trả.',
 kd_prop(300,60,.15,'>',.05,'tỷ lệ đơn hoàn trả hiện nay','tỷ lệ hoàn trả đã tăng','chưa đủ cơ sở kết luận tỷ lệ hoàn trả tăng',q='Với mức ý nghĩa 5%, có thể cho rằng tỷ lệ hoàn trả đã tăng không?'))
b2=bai('Một trung tâm tiếng Anh cam kết ít nhất 90% học viên đạt chuẩn đầu ra. Kiểm tra 200 học viên có 172 người đạt.',
 kd_prop(200,172,.9,'<',.05,'tỷ lệ học viên đạt chuẩn đầu ra','tỷ lệ đạt thấp hơn cam kết','chưa đủ cơ sở bác bỏ cam kết của trung tâm',q='Với mức ý nghĩa 5%, có cơ sở cho rằng tỷ lệ đạt thực tế thấp hơn cam kết không?'),
 kd_prop(200,172,.9,'<',.01,'tỷ lệ học viên đạt chuẩn đầu ra','tỷ lệ đạt thấp hơn cam kết','chưa đủ cơ sở bác bỏ cam kết của trung tâm',q='Trả lời lại câu hỏi trên với mức ý nghĩa 1%.'), lv=2)
b3=bai('Tung một đồng xu 400 lần thấy 218 lần mặt sấp.',
 kd_prop(400,218,.5,'!=',.05,'xác suất xuất hiện mặt sấp','đồng xu không cân đối','chưa đủ cơ sở cho rằng đồng xu không cân đối',q='Với mức ý nghĩa 5%, có thể cho rằng đồng xu không cân đối không?'))
M=Mau([(5,6),(6,7),(7,8),(8,9),(9,10)],[12,30,46,38,24],'điểm')
b4=bai('Điểm cuối kỳ của 150 sinh viên chọn ngẫu nhiên:'+M.bang('Điểm','Số sinh viên')+'<p>Sinh viên từ 8 điểm trở lên được xếp loại giỏi.</p>',
 kd_prop(150,62,.35,'!=',.05,'tỷ lệ sinh viên xếp loại giỏi','tỷ lệ sinh viên giỏi khác 35%','chưa đủ cơ sở cho rằng tỷ lệ sinh viên giỏi khác 35%',q='Với mức ý nghĩa 5%, có thể cho rằng tỷ lệ sinh viên giỏi là 35% không?',dau='<p>Số sinh viên từ 8 điểm trở lên: $38+24=62$.</p>'),
 kd_mean(M.n,M.m,M.s,7.5,'>',.01,'điểm trung bình của sinh viên','điểm trung bình lớn hơn 7,5','chưa đủ cơ sở cho rằng điểm trung bình lớn hơn 7,5',q='Với mức ý nghĩa 1%, có thể cho rằng điểm trung bình lớn hơn 7,5 không?',dau=M.dt()), lv=2)
kt=.08*500+1.645*sqrt(500*.08*.92)
b5=bai('Lô hàng bị trả lại nếu có cơ sở cho rằng tỷ lệ phế phẩm vượt 8% (mức ý nghĩa 5%). Người ta kiểm tra 500 sản phẩm.',
 pt('Phải có ít nhất bao nhiêu phế phẩm trong mẫu thì lô hàng bị trả lại?', S(r'<p>$H_0:p=0.08$, $H_1:p>0.08$. Gọi $m$ là số phế phẩm, bác bỏ $H_0$ khi</p>$$\frac{\frac m{500}-0.08}{\sqrt{0.08\cdot0.92}}\sqrt{500}>1.645\iff m>40+1.645\sqrt{500\cdot0.08\cdot0.92}\approx[[kt;2]].$$<p>Vậy cần ít nhất $m=50$ phế phẩm.</p>'), Z(math.floor(kt)+1)),
 kd_prop(500,46,.08,'>',.05,'tỷ lệ phế phẩm của lô hàng','lô hàng bị trả lại','chưa đủ cơ sở trả lại lô hàng',q='Mẫu thực tế có 46 phế phẩm. Lô hàng có bị trả lại không?'), lv=3)
D.append(dang('d52','Kiểm định tỷ lệ, một mẫu',5,
 '“Tỷ lệ … có vượt quá …% không”, “có bằng …% hay không”.',
 QT+r'''$$Z_{qs}=\frac{f-p_0}{\sqrt{p_0(1-p_0)}}\sqrt n,\qquad\text{điều kiện }np_0\ge5,\ n(1-p_0)\ge5.$$<p>Mẫu số dùng $p_0$ (giá trị giả thuyết), khác với khoảng tin cậy dùng $f$.</p>''',
 SAI+['Thay $f(1-f)$ vào mẫu số thay cho $p_0(1-p_0)$.'],[b1,b2,b3,b4,b5], de='Ý (d) câu 4 kỳ 2025.2; câu 5 ý (1) kỳ 2024.1.'))
# ---------- 5.3
b1=bai('So sánh thời gian giao hàng (phút) của hai hãng: hãng A khảo sát 80 đơn, trung bình 32,4, độ lệch chuẩn mẫu 6,5; hãng B khảo sát 100 đơn, trung bình 34,9, độ lệch chuẩn mẫu 7,2.',
 kd_2mean(80,32.4,6.5,100,34.9,7.2,'!=',.05,'thời gian giao trung bình của hãng A','của hãng B','thời gian giao hàng trung bình của hai hãng khác nhau','chưa đủ cơ sở cho rằng thời gian giao của hai hãng khác nhau',q='Với mức ý nghĩa 5%, thời gian giao hàng trung bình của hai hãng có khác nhau không?'))
b2=bai('Độ cứng của thép do hai lò sản xuất có phân phối chuẩn, cùng phương sai. Lò I đo 10 mẫu: trung bình 62,3, phương sai mẫu 4,84. Lò II đo 14 mẫu: trung bình 60,7, phương sai mẫu 5,29.',
 kd_2mean(10,62.3,2.2,14,60.7,2.3,'!=',.05,'độ cứng trung bình của thép lò I','lò II','độ cứng trung bình của hai lò khác nhau','chưa đủ cơ sở cho rằng độ cứng trung bình của hai lò khác nhau',q='Với mức ý nghĩa 5%, độ cứng trung bình của thép hai lò có khác nhau không?'), lv=2)
b3=bai('Hai dây chuyền đóng gói có khối lượng gói phân phối chuẩn với $\\sigma_1=2$ g và $\\sigma_2=2{,}5$ g. Mẫu 25 gói của dây chuyền 1 có trung bình 101,5 g; mẫu 20 gói của dây chuyền 2 có trung bình 99,6 g.',
 kd_2mean(25,101.5,2,20,99.6,2.5,'>',.01,'khối lượng trung bình gói của dây chuyền 1','dây chuyền 2','dây chuyền 1 đóng gói nặng hơn','chưa đủ cơ sở cho rằng dây chuyền 1 đóng gói nặng hơn',q='Với mức ý nghĩa 1%, có thể cho rằng dây chuyền 1 đóng gói nặng hơn không?',sigma=True), lv=2)
A=[7.1,6.8,7.4,7.9,6.5,7.2,7.0,7.3]; B=[6.4,6.9,6.2,7.0,6.6,6.1,6.8]
import statistics as st
b4=bai('Năng suất lúa (tấn/ha) khi dùng hai loại phân bón, giả thiết phân phối chuẩn, cùng phương sai:<ul><li>Loại A: '+'; '.join(str(a).replace('.',',') for a in A)+'</li><li>Loại B: '+'; '.join(str(a).replace('.',',') for a in B)+'</li></ul>',
 pt('Tính các đặc trưng của hai mẫu.', S(r'$$\bar x_A=[[st.mean(A)]],\ s_A^2\approx[[st.variance(A)]];\qquad\bar x_B=[[st.mean(B)]],\ s_B^2\approx[[st.variance(B)]].$$'), N(st.mean(A),r'$\bar x_A$'), N(st.mean(B),r'$\bar x_B$'), N(st.variance(A),'$s_A^2$'), N(st.variance(B),'$s_B^2$')),
 kd_2mean(8,st.mean(A),st.stdev(A),7,st.mean(B),st.stdev(B),'>',.05,'năng suất trung bình khi dùng phân loại A','loại B','phân bón loại A cho năng suất cao hơn','chưa đủ cơ sở cho rằng loại A cho năng suất cao hơn',q='Với mức ý nghĩa 5%, phân bón loại A có cho năng suất trung bình cao hơn không?'), lv=2)
M1=Mau([2,3,4,5,6],[6,14,22,12,6],'giờ'); M2=Mau([2,3,4,5,6],[12,20,18,8,2],'giờ')
b5=bai('Thời gian dùng điện thoại mỗi ngày (giờ) của 60 sinh viên năm nhất và 60 sinh viên năm cuối:<div class="scroll"><table class="data"><tr><th>Số giờ</th>'+''.join(f'<td>${a}$</td>' for a in M1.x)+'</tr><tr><th>Năm nhất</th>'+''.join(f'<td>${a}$</td>' for a in M1.f)+'</tr><tr><th>Năm cuối</th>'+''.join(f'<td>${a}$</td>' for a in M2.f)+'</tr></table></div>',
 kd_2mean(60,M1.m,M1.s,60,M2.m,M2.s,'>',.01,'thời gian dùng điện thoại trung bình của sinh viên năm nhất','sinh viên năm cuối','sinh viên năm nhất dùng điện thoại nhiều hơn','chưa đủ cơ sở cho rằng sinh viên năm nhất dùng điện thoại nhiều hơn',q='Với mức ý nghĩa 1%, có thể cho rằng sinh viên năm nhất dùng điện thoại nhiều hơn sinh viên năm cuối không?',dau=S(r'<p>Đặc trưng mẫu: $\bar x_1=[[M1.m]]$, $s_1^2\approx[[M1.s2]]$; $\bar x_2=[[M2.m]]$, $s_2^2\approx[[M2.s2]]$.</p>')), lv=2)
D.append(dang('d53','So sánh hai kỳ vọng',5,
 'Hai nhóm, hai máy, hai phương pháp; câu hỏi “có khác nhau không”, “có cao hơn không” về giá trị <b>trung bình</b>.',
 QT+r'''<ul><li>$n_1,n_2\ge30$ (hoặc biết $\sigma_1,\sigma_2$): $\ Z_{qs}=\dfrac{\bar x_1-\bar x_2}{\sqrt{\dfrac{s_1^2}{n_1}+\dfrac{s_2^2}{n_2}}}$.</li><li>Mẫu nhỏ, hai tổng thể chuẩn, phương sai bằng nhau: $$s_p^2=\frac{(n_1-1)s_1^2+(n_2-1)s_2^2}{n_1+n_2-2},\qquad T_{qs}=\frac{\bar x_1-\bar x_2}{s_p\sqrt{\frac1{n_1}+\frac1{n_2}}},\qquad n_1+n_2-2\text{ bậc tự do}.$$</li></ul>''',
 SAI+['Đọc nhầm phương sai mẫu thành độ lệch chuẩn mẫu.','Sai bậc tự do: phải là $n_1+n_2-2$.'],[b1,b2,b3,b4,b5], de='Câu 5 ý (2) MI2020 kỳ 2024.1.'))
# ---------- 5.4
b1=bai('Khảo sát việc dùng thẻ thư viện số: trong 250 sinh viên Viện Cơ khí có 140 người dùng, trong 300 sinh viên Viện Điện có 189 người dùng.',
 kd_2prop(250,140,300,189,'!=',.05,'tỷ lệ sinh viên Viện Cơ khí dùng thẻ thư viện số','của Viện Điện','tỷ lệ ở hai viện khác nhau','chưa đủ cơ sở cho rằng tỷ lệ ở hai viện khác nhau',q='Với mức ý nghĩa 5%, tỷ lệ sinh viên dùng thẻ thư viện số ở hai viện có khác nhau không?'))
b2=bai('Thử nghiệm một loại vắc-xin: nhóm tiêm 600 người có 24 người mắc bệnh, nhóm đối chứng 500 người có 45 người mắc bệnh.',
 kd_2prop(600,24,500,45,'<',.01,'tỷ lệ mắc bệnh của nhóm tiêm','nhóm đối chứng','vắc-xin làm giảm tỷ lệ mắc bệnh','chưa đủ cơ sở cho rằng vắc-xin làm giảm tỷ lệ mắc bệnh',q='Với mức ý nghĩa 1%, vắc-xin có làm giảm tỷ lệ mắc bệnh không?'))
b3=bai('Trang web thử hai giao diện. Giao diện mới: 1200 lượt xem, 102 lượt mua. Giao diện cũ: 1000 lượt xem, 70 lượt mua.',
 kd_2prop(1200,102,1000,70,'>',.05,'tỷ lệ mua hàng với giao diện mới','giao diện cũ','giao diện mới có tỷ lệ mua cao hơn','chưa đủ cơ sở cho rằng giao diện mới có tỷ lệ mua cao hơn',q='Với mức ý nghĩa 5%, giao diện mới có tỷ lệ mua cao hơn không?'), lv=2)
b4=bai('Kiểm tra chất lượng: ca ngày sản xuất 400 sản phẩm có 18 phế phẩm, ca đêm sản xuất 350 sản phẩm có 28 phế phẩm.',
 kd_2prop(400,18,350,28,'<',.05,'tỷ lệ phế phẩm ca ngày','ca đêm','tỷ lệ phế phẩm ca ngày thấp hơn ca đêm','chưa đủ cơ sở cho rằng tỷ lệ phế phẩm ca ngày thấp hơn',q='Với mức ý nghĩa 5%, có thể cho rằng tỷ lệ phế phẩm ca ngày thấp hơn ca đêm không?'),
 ktc_prop(350,28,.95,'tỷ lệ phế phẩm của ca đêm',dang2='tren'), lv=2)
b5=bai('Khảo sát 180 nam và 220 nữ về ý định học thạc sĩ: 63 nam và 99 nữ có ý định học.',
 kd_2prop(180,63,220,99,'!=',.05,'tỷ lệ nam có ý định học thạc sĩ','tỷ lệ nữ','tỷ lệ ở nam và nữ khác nhau','chưa đủ cơ sở cho rằng tỷ lệ ở nam và nữ khác nhau',q='Với mức ý nghĩa 5%, tỷ lệ có ý định học thạc sĩ ở nam và nữ có khác nhau không?'),
 kd_2prop(180,63,220,99,'!=',.01,'tỷ lệ nam có ý định học thạc sĩ','tỷ lệ nữ','tỷ lệ ở nam và nữ khác nhau','chưa đủ cơ sở cho rằng tỷ lệ ở nam và nữ khác nhau',q='Trả lời lại với mức ý nghĩa 1%.'), lv=2)
D.append(dang('d54','So sánh hai tỷ lệ',5,
 'Hai nhóm, mỗi nhóm có số phần tử đạt tính chất; câu hỏi “tỷ lệ có khác nhau không”.',
 QT+r'''$$f_1=\frac{m_1}{n_1},\quad f_2=\frac{m_2}{n_2},\quad\bar f=\frac{m_1+m_2}{n_1+n_2},\qquad Z_{qs}=\frac{f_1-f_2}{\sqrt{\bar f(1-\bar f)\Big(\dfrac1{n_1}+\dfrac1{n_2}\Big)}}.$$''',
 SAI+['Dùng riêng $f_1,f_2$ trong mẫu số thay cho tỷ lệ gộp $\\bar f$.','Đổi thứ tự hai nhóm giữa chừng làm sai dấu.'],[b1,b2,b3,b4,b5]))
