import math
import networkx as nx
import pandas as pd


def calculate_haversine(lat1, lon1, lat2, lon2):
    """Tính khoảng cách đường chim bay (km) giữa 2 tọa độ bằng công thức Haversine."""
    R = 6371.0  # Bán kính Trái Đất (km) theo đề bài

    # Đổi độ (degree) sang radian vì hàm sin, cos trong Python dùng radian
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    # Công thức Haversine chuẩn
    a = (math.sin(delta_phi / 2) ** 2
         + math.cos(phi1) * math.cos(phi2) * (math.sin(delta_lambda / 2) ** 2))
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


def get_link_capacity(distance_km):
    """Quy đổi khoảng cách (km) sang dung lượng tối đa (Mbps) theo bảng đề bài."""
    if 0 <= distance_km < 1000:
        return 100.0
    elif 1000 <= distance_km < 2000:
        return 200.0
    elif 2000 <= distance_km < 3000:
        return 300.0
    else:
        raise ValueError(f"Khoảng cách {distance_km:.2f} km vượt ngoài phạm vi bảng quy định!")


def load_network(gml_path):
    """Đọc tệp GML và gắn sẵn thuộc tính khoảng cách, dung lượng, băng thông đã dùng."""
    G = nx.read_gml(gml_path, label="id")

    for u, v in G.edges():
        lat1, lon1 = G.nodes[u]["Latitude"], G.nodes[u]["Longitude"]
        lat2, lon2 = G.nodes[v]["Latitude"], G.nodes[v]["Longitude"]

        dist = calculate_haversine(lat1, lon1, lat2, lon2)
        cap = get_link_capacity(dist)

        # Lưu trực tiếp thông số vào từng cạnh của đồ thị
        G[u][v]["distance"] = dist
        G[u][v]["capacity"] = cap
        G[u][v]["used_bw"] = 0.0  # Ban đầu chưa có đơn hàng nào đi qua

    return G


def load_demands(csv_path):
    """Đọc tệp CSV chứa 200 yêu cầu truyền thông, bỏ qua các dòng ghi chú '#'."""
    df = pd.read_csv(
        csv_path,
        comment="#",
        header=None,
        names=["demand_id", "src", "dst", "bw"]
    )
    # Ép kiểu dữ liệu chuẩn xác để tránh lỗi so sánh hoặc tìm nút
    df["demand_id"] = df["demand_id"].astype(int)
    df["src"] = df["src"].astype(int)
    df["dst"] = df["dst"].astype(int)
    df["bw"] = df["bw"].astype(float)
    return df