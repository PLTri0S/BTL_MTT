# Bài Tập Lớn – Mạng Thông Tin: Định Tuyến và Phục Hồi Lưu Lượng

---

## 1. Môi trường
* **Ngôn ngữ:** Python 3.x (nên chạy trong môi trường ảo `venv`).
* **IDE:** Visual Studio Code.

---

## 2. Extension
* **Python** *(Microsoft)*

---

## 3. Thư viện

* `networkx`: Đọc đồ thị GML, lọc đồ thị con, tìm đường đi ngắn nhất và vẽ đồ hình mạng.
* `pandas`: Đọc dữ liệu CSV, xử lý bảng thống kê và xuất tệp báo cáo.
* `matplotlib`: Vẽ bản đồ sử dụng băng thông (Phần 1).
* `openpyxl`: Hỗ trợ xuất dữ liệu nhiều trang tính (`sheet`) ra tệp Excel `.xlsx`.

---

## 4. Kiến trúc dự án

```text
BTL_MangThongTin/
├── AttMpls.gml            # Dữ liệu đồ hình mạng AT&T (25 nút, 56 liên kết)
├── AttDemands.csv         # Dữ liệu 200 yêu cầu truyền thông (demands)
├── network_utils.py       # Đọc GML/CSV, tính khoảng cách Haversine và dung lượng liên kết
├── routing_engine.py      # Lọc liên kết đủ băng thông và tìm đường ngắn nhất (Dijkstra)
├── restoration_engine.py  # Mô phỏng kịch bản đứt từng liên kết và tính phục hồi lưu lượng
├── upgrade_engine.py      # Chọn 5 liên kết cần nâng cấp (+50 Mbps/liên kết) theo Greedy Min-Max
├── visualizer.py          # Xuất bảng thống kê CSV/Excel và vẽ các biểu đồ trực quan
├── main_part1.py          # Tệp thực thi chính cho Phần 1 (Định tuyến bình thường)
├── main_part2.py          # Tệp thực thi chính cho Phần 2 (Phục hồi khi sự cố)
├── main_part3.py          # Tệp thực thi chính cho Phần 3 (Nâng cấp 5 liên kết)
└── README.md              # Tài liệu hướng dẫn dự án