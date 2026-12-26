# Ôn thi Xác suất thống kê MI2020

Trang ôn thi cuối kỳ, chạy ngay trong trình duyệt: https://laphat25.github.io/xstk-mi2020/

- 22 dạng bài theo 5 chương, 111 bài có lời giải từng bước
- 10 đề thi thử tự luận 90 phút, tự chấm theo thang điểm từng bước
- Bảng công thức, công cụ tra giá trị tới hạn và tính đặc trưng mẫu
- Nền tối và nền sáng

Đề bài và lời giải được soạn mới theo các dạng thường gặp, không phải đề gốc của trường. Thang điểm chỉ để tham khảo.

## Chạy trên máy

Mở `index.html` bằng trình duyệt là dùng được.

## Thêm hoặc sửa bài

Nội dung nằm trong `nguon/` (`ch1.py` đến `ch5.py`, `dethi.py`, `barem.py`). Sửa xong chạy lệnh dưới đây để tạo lại `data/`; lệnh sẽ báo lỗi nếu có đáp số lệch với cách tính độc lập. Cần Python 3 và `scipy`.

```bash
python3 nguon/build.py
```

Công thức hiển thị bằng [KaTeX](https://katex.org) (giấy phép MIT, xem `vendor/katex/LICENSE.txt`).
