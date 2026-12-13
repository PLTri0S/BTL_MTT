import copy
import pandas as pd
from routing_engine import find_shortest_valid_path


def simulate_single_link_failure(G_base, accepted_demands, u_fail, v_fail):
    """
    Mô phỏng kịch bản đứt duy nhất 1 liên kết (u_fail, v_fail).
    Trả về từ điển thống kê kết quả phục hồi của kịch bản đó.
    """
    # 1. Tạo bản sao độc lập hoàn toàn từ trạng thái mạng cuối Phần 1
    G_sim = copy.deepcopy(G_base)

    # 2. Lọc ra tất cả các demand có đường đi băng qua liên kết (u_fail, v_fail)
    affected_demands = []
    for demand in accepted_demands:
        path = demand["Path (Node IDs)"]
        # Kiểm tra từng cặp nút liên tiếp trên đường đi của demand
        for i in range(len(path) - 1):
            a, b = path[i], path[i + 1]
            # Vì liên kết vô hướng nên (a, b) trùng với (u_fail, v_fail) hoặc (v_fail, u_fail)
            if (a == u_fail and b == v_fail) or (a == v_fail and b == u_fail):
                affected_demands.append(demand)
                break  # Đã thấy đi qua cạnh đứt thì dừng kiểm tra demand này

    # 3. Giải phóng băng thông trên TOÀN BỘ đường đi cũ của TẤT CẢ demand bị ảnh hưởng
    for demand in affected_demands:
        path = demand["Path (Node IDs)"]
        bw = demand["Bandwidth (Mbps)"]
        for i in range(len(path) - 1):
            G_sim[path[i]][path[i + 1]]["used_bw"] -= bw

    # 4. Xóa liên kết bị đứt khỏi đồ hình mô phỏng
    G_sim.remove_edge(u_fail, v_fail)

    # 5. Sắp xếp các demand bị ảnh hưởng theo thứ tự tăng dần của Demand ID
    affected_sorted = sorted(affected_demands, key=lambda item: item["Demand ID"])

    # 6. Lần lượt định tuyến lại từng demand bằng thuật toán Phần 1
    recovered_count = 0
    unrecovered_bw = 0.0
    unrecovered_ids = []

    for demand in affected_sorted:
        did = demand["Demand ID"]
        src = demand["Source ID"]
        dst = demand["Destination ID"]
        bw = demand["Bandwidth (Mbps)"]

        new_path, _ = find_shortest_valid_path(G_sim, src, dst, bw)

        if new_path is not None:
            # Phục hồi thành công -> Cập nhật băng thông trên đường đi mới
            for i in range(len(new_path) - 1):
                G_sim[new_path[i]][new_path[i + 1]]["used_bw"] += bw
            recovered_count += 1
        else:
            # Không thể phục hồi -> Cộng dồn băng thông tổn thất
            unrecovered_bw += bw
            unrecovered_ids.append(did)

    city_u = G_base.nodes[u_fail]["label"]
    city_v = G_base.nodes[v_fail]["label"]

    return {
        "Link IDs": f"({u_fail}, {v_fail})",
        "City Pair": f"{u_fail}({city_u}) - {v_fail}({city_v})",
        "Initial Traffic (Mbps)": G_base[u_fail][v_fail]["used_bw"],
        "Link Capacity (Mbps)": G_base[u_fail][v_fail]["capacity"],
        "Affected Demands": len(affected_demands),
        "Recovered Demands": recovered_count,
        "Unrecovered Demands": len(affected_demands) - recovered_count,
        "Unrecovered BW (Mbps)": round(unrecovered_bw, 2),
        "Unrecovered IDs": unrecovered_ids
    }


def run_all_failure_scenarios(G_base, accepted_demands):
    """Chạy mô phỏng sự cố cho toàn bộ 56 liên kết trong mạng."""
    scenario_results = []
    for u, v in G_base.edges():
        res = simulate_single_link_failure(G_base, accepted_demands, u, v)
        scenario_results.append(res)

    return pd.DataFrame(scenario_results)