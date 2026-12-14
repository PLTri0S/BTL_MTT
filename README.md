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
├── visualizer.py          # Xuất bảng thống kê CSV/Excel và vẽ đồ hình mạng
├── main_part1.py          # File chạy Phần 1 (Định tuyến bình thường)
├── main_part2.py          # File chạy Phần 2 (Phục hồi khi sự cố)
├── main_part3.py          # File chạy Phần 3 (Nâng cấp 5 liên kết)
├── main.py                # File chạy cả 3 phần luôn
├── BTL_Mang_Thong_Tin.pdf # File PDF thầy gửi
└── README.md              # Đọc
```

## 5. Yêu cầu báo cáo
Có 3 phần ở 3 folder
```text
part1/
├── part1_accepted_demands.csv    # Bảng liệt kê 185 demand được chấp nhận kèm BW, tổng khoảng cách và lộ trình đi qua từng thành phố.
├── part1_accepted_demands.xlsx   # Bảng liệt kê 185 demand được chấp nhận kèm BW, tổng khoảng cách và lộ trình đi qua từng thành phố.
├── part1_network_utilization.png # Bản đồ đồ hình mạng AT&T

part2/    
├── part2_all_56_scenarios.csv    # Bảng thống kê 56 kịch bản đứt đơn liên kết.
├── part2_failure_analysis.xlsx   # Có 2 sheet: All_56_Scenarios và Top_5_Critical_Links.

part3/
├── part3_upgrade_comparison.xlsx # Có 2 sheet: 5_Upgraded_Links và Compare_All_56.

```
- Kiến trúc dự án
- Thư viện sử dụng
- Thuật toán sử dụng và giải thích
- Nhận xét và đánh giá kết quả từng phần
- Nhận xét độ phức tạp (tính tối ưu của các thuật toán sử dụng) đại loại thế
- Nói chung làm như yêu cầu từng phần trong BTL_Mang_Thong_Tin.pdf nữa
- Thấy cần thêm gì thì viết vào hoặc nhắn zalo ae trao đổi ok
**Trả lời câu hỏi phần 2**
Liên kết đang mang nhiều lưu lượng nhất có phải là liên kết gây tổn thất băng thông lớn nhất khi bị đứt
hay không? Giải thích dựa trên kết quả mô phỏng.
