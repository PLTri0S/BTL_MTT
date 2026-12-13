# BTL_MTT

### Architecture
```text
BTL_MangThongTin/
├── AttMpls.gml          # Dữ liệu bản đồ mạng
├── AttDemands.csv       # Dữ liệu 200 đơn hàng
├── network_utils.py     # Đọc dữ liệu, tính Haversine & dung lượng
├── routing_engine.py    # Thuật toán Dijkstra tìm đường ngắn nhất
├── restoration_engine.py # Mô phỏng 56 kịch bản đứt cáp & phục hồi
├── visualizer.py        # Xuất báo cáo
├── upgrade_engine.py    # Thuật toán chọn 5 liên kết nâng cấp tối ưu Min-Max
├── main_part1.py        # File chạy Phần 1
├── main_part2.py        # File chạy Phần 2
└── main_part3.py        # File chạy Phần 3
```

### Libraries & Extensions
* **Thư viện Python:** `networkx`, `pandas`, `matplotlib`, `openpyxl`, `numpy`
* **VS Code Extensions:** `Python` (Microsoft), `Jupyter` (Microsoft), `Rainbow CSV`
