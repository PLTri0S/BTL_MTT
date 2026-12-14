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
```

## 5. Yêu cầu
* **Phần 1: Định tuyến trong điều kiện bình thường (4 điểm)** *
Lần lượt xét các demand theo thứ tự xuất hiện trong tệp dữ liệu. Với mỗi demand, chọn đường đi có tổng
khoảng cách nhỏ nhất trong số các đường đi mà mọi liên kết đều còn đủ băng thông để đáp ứng yêu cầu.
Nếu tìm được đường đi, chấp nhận demand và cập nhật băng thông còn lại trên từng liên kết thuộc đường đi
đó. Nếu không, từ chối demand.
Xác định số lượng demand được chấp nhận và tổng băng thông được đáp ứng.
Lập bảng liệt kê các demand được chấp nhận cùng đường đi tương ứng.
Vẽ đồ hình mạng dựa trên kinh độ và vĩ độ của các nút. Dùng màu sắc để thể hiện tỷ lệ dung lượng đã
sử dụng trên từng liên kết và kèm chú giải.
2. Phục hồi lưu lượng khi xảy ra sự cố (4 điểm)
Lần lượt mô phỏng sự cố đứt từng liên kết trong mạng. Mỗi kịch bản chỉ có một liên kết bị đứt và bắt đầu từ
trạng thái mạng thu được ở Phần 1.
Giải phóng tài nguyên trên toàn bộ đường đi cũ của tất cả các demand bị ảnh hưởng trước khi định tuyến lại.
Sau đó, lần lượt định tuyến lại các demand này theo thứ tự tăng dần của Demand ID trên đồ hình còn lại, sử
dụng phương pháp ở Phần 1. Giữ nguyên đường đi của các demand khác.
Với mỗi sự cố, xác định số demand bị ảnh hưởng, số demand được phục hồi thành công và tổng băng
thông không thể phục hồi.
Xác định 5 liên kết mà khi bị đứt sẽ gây tổn thất băng thông lớn nhất.
Liên kết đang mang nhiều lưu lượng nhất có phải là liên kết gây tổn thất băng thông lớn nhất khi bị đứt
hay không? Giải thích dựa trên kết quả mô phỏng.
3. Cải thiện khả năng phục hồi của mạng (2 điểm)
Nhà cung cấp dịch vụ có kinh phí nâng cấp 5 liên kết, mỗi liên kết được bổ sung 50 Mbps. Giữ nguyên tập
demand được chấp nhận và các đường đi ban đầu ở Phần 1.
Đề xuất phương pháp lựa chọn 5 liên kết cần nâng cấp nhằm giảm thiểu lượng băng thông không thể
phục hồi trong kịch bản sự cố nghiêm trọng nhất. Không yêu cầu chứng minh tính tối ưu.
Liệt kê 5 liên kết được chọn. Chạy lại các kịch bản ở Phần 2 sau khi nâng cấp và so sánh mức tổn thất
băng thông lớn nhất trước và sau khi nâng cấp.
