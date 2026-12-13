import copy
from restoration_engine import run_all_failure_scenarios


def select_best_5_links_greedy(G_base, accepted_demands, num_upgrades=5, bonus_bw=50.0):
    """
    Chọn ra `num_upgrades` liên kết để cộng thêm `bonus_bw` (Mbps) mỗi liên kết
    nhằm giảm thiểu băng thông không thể phục hồi ở kịch bản tệ nhất (Min-Max).
    Trả về: (đồ_thị_đã_nâng_cấp, danh_sách_chi_tiết_5_liên_kết_được_chọn)
    """
    G_upgraded = copy.deepcopy(G_base)
    selected_edges = []
    selection_history = []

    all_edges = list(G_upgraded.edges())

    for step in range(1, num_upgrades + 1):
        best_edge = None
        best_score = None  # Bộ 3 tiêu chí: (thiệt_hại_tệ_nhất, số_kịch_bản_tệ_nhất, tổng_thiệt_hại)

        for u, v in all_edges:
            # Bỏ qua nếu liên kết này đã được chọn ở các vòng trước
            if (u, v) in selected_edges or (v, u) in selected_edges:
                continue

            # 1. Thử tăng dung lượng liên kết (u, v) thêm 50 Mbps
            G_upgraded[u][v]["capacity"] += bonus_bw

            # 2. Tái sử dụng hàm Phần 2 để chạy lại toàn bộ 56 kịch bản sự cố
            df_sim = run_all_failure_scenarios(G_upgraded, accepted_demands)

            # 3. Tính điểm đánh giá chất lượng phương án
            max_unrec_bw = float(df_sim["Unrecovered BW (Mbps)"].max())
            num_worst_cases = int((df_sim["Unrecovered BW (Mbps)"] == max_unrec_bw).sum())
            total_unrec_bw = float(df_sim["Unrecovered BW (Mbps)"].sum())

            # Python so sánh tuple từ trái sang phải: ưu tiên max_unrec_bw nhỏ nhất trước
            current_score = (max_unrec_bw, num_worst_cases, total_unrec_bw)

            if best_score is None or current_score < best_score:
                best_score = current_score
                best_edge = (u, v)

            # 4. Hoàn trả dung lượng về mức cũ để thử liên kết tiếp theo
            G_upgraded[u][v]["capacity"] -= bonus_bw

        # Chốt nâng cấp vĩnh viễn cho liên kết tốt nhất của vòng này
        u_best, v_best = best_edge
        old_cap = G_upgraded[u_best][v_best]["capacity"]
        G_upgraded[u_best][v_best]["capacity"] += bonus_bw
        selected_edges.append(best_edge)

        city_u = G_base.nodes[u_best]["label"]
        city_v = G_base.nodes[v_best]["label"]

        info = {
            "Thứ tự chọn": step,
            "Link IDs": f"({u_best}, {v_best})",
            "City Pair": f"{u_best}({city_u}) - {v_best}({city_v})",
            "Dung lượng cũ (Mbps)": old_cap,
            "Dung lượng mới (Mbps)": old_cap + bonus_bw,
            "Tổn thất lớn nhất sau bước này (Mbps)": best_score[0],
            "Tổng tổn thất 56 kịch bản (Mbps)": best_score[2]
        }
        selection_history.append(info)
        print(f"[Bước {step}/{num_upgrades}] Chốt nâng cấp {info['Link IDs']} ({info['City Pair']}) "
              f"-> Tổn thất tệ nhất giảm còn: {best_score[0]} Mbps")

    return G_upgraded, selection_history