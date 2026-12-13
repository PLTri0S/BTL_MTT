import networkx as nx


def find_shortest_valid_path(G, src, dst, req_bw):
    """
    Tìm đường đi ngắn nhất theo khoảng cách (km) từ src đến dst
    sao cho mọi liên kết trên đường đi đều còn dư >= req_bw (Mbps).
    Trả về tuple: (danh_sách_nút_đường_đi, tổng_khoảng_cách) hoặc (None, None).
    """
    # Bước 1: Lọc ra danh sách các cạnh còn đủ băng thông trống
    valid_edges = [
        (u, v) for u, v, data in G.edges(data=True)
        if (data["capacity"] - data["used_bw"]) >= req_bw
    ]

    # Tạo đồ thị con chỉ chứa các cạnh hợp lệ vừa lọc
    G_valid = G.edge_subgraph(valid_edges)

    # Kiểm tra nhanh: nếu điểm đầu hoặc điểm cuối không dính với cạnh hợp lệ nào thì dừng luôn
    if src not in G_valid or dst not in G_valid:
        return None, None

    # Bước 2: Chạy thuật toán Dijkstra trên đồ thị con hợp lệ
    try:
        path = nx.shortest_path(
            G_valid,
            source=src,
            target=dst,
            weight="distance",
            method="dijkstra"
        )
        total_dist = nx.shortest_path_length(
            G_valid,
            source=src,
            target=dst,
            weight="distance",
            method="dijkstra"
        )
        return path, total_dist
    except nx.NetworkXNoPath:
        # Có tồn tại nút nhưng các cạnh đủ băng thông bị đứt đoạn, không nối tới đích được
        return None, None


def run_normal_routing(G, df_demands):
    """
    Chạy định tuyến Phần 1: Xét lần lượt từng demand theo thứ tự file CSV.
    Trả về danh sách các demand được chấp nhận và danh sách bị từ chối.
    """
    accepted_demands = []
    rejected_demands = []

    for _, row in df_demands.iterrows():
        did = int(row["demand_id"])
        src = int(row["src"])
        dst = int(row["dst"])
        bw = float(row["bw"])

        # Gọi hàm tìm đường ngắn nhất đủ băng thông
        path, total_dist = find_shortest_valid_path(G, src, dst, bw)

        if path is not None:
            # Chấp nhận demand -> Cộng dồn băng thông đã dùng lên từng liên kết thuộc đường đi
            for i in range(len(path) - 1):
                u, v = path[i], path[i + 1]
                G[u][v]["used_bw"] += bw

            # Tạo chuỗi hiển thị tên thành phố cho dễ đọc trong báo cáo
            path_labels = " -> ".join(f"{node}({G.nodes[node]['label']})" for node in path)

            accepted_demands.append({
                "Demand ID": did,
                "Source ID": src,
                "Destination ID": dst,
                "Bandwidth (Mbps)": bw,
                "Total Distance (km)": round(total_dist, 2),
                "Path (Node IDs)": path,
                "Path (City Labels)": path_labels
            })
        else:
            # Không tìm được đường -> Từ chối demand
            rejected_demands.append(did)

    return accepted_demands, rejected_demands