import os
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import numpy as np

def export_accepted_table(accepted_demands, output_dir):
    """Lưu bảng danh sách các demand được chấp nhận ra file CSV và Excel."""
    os.makedirs(output_dir, exist_ok=True)
    df_out = pd.DataFrame(accepted_demands)

    csv_file = os.path.join(output_dir, "part1_accepted_demands.csv")
    excel_file = os.path.join(output_dir, "part1_accepted_demands.xlsx")

    df_out.to_csv(csv_file, index=False, encoding="utf-8-sig")
    df_out.to_excel(excel_file, index=False)
    print(f"[OK] Đã xuất bảng kết quả ra:\n  - {csv_file}\n  - {excel_file}")


def plot_network_utilization(G, output_dir):
    """Vẽ đồ hình mạng theo kinh độ - vĩ độ và tô màu tỷ lệ sử dụng băng thông."""
    os.makedirs(output_dir, exist_ok=True)
    fig, ax = plt.subplots(figsize=(14, 8))

    # Tạo từ điển tọa độ {node_id: (Longitude, Latitude)} -> Kinh độ là trục X, Vĩ độ là trục Y
    pos = {
        node_id: (data["Longitude"], data["Latitude"])
        for node_id, data in G.nodes(data=True)
    }

    # Tính tỷ lệ % băng thông đã sử dụng cho từng liên kết
    edges = list(G.edges())
    utilizations = [
        (G[u][v]["used_bw"] / G[u][v]["capacity"]) * 100.0
        for u, v in edges
    ]

    # Chọn dải màu: Xanh lá (0% - thoáng) -> Vàng (50%) -> Đỏ đậm (100% - đầy)
    cmap = plt.get_cmap("RdYlGn_r")
    norm = mcolors.Normalize(vmin=0, vmax=100)

    # 1. Vẽ các liên kết (cạnh) với màu tương ứng tỷ lệ sử dụng
    nx.draw_networkx_edges(
        G, pos,
        edgelist=edges,
        edge_color=utilizations,
        edge_cmap=cmap,
        edge_vmin=0,
        edge_vmax=100,
        width=2.8,
        ax=ax
    )

    # 2. Vẽ các nút mạng (thành phố)
    nx.draw_networkx_nodes(
        G, pos,
        node_size=360,
        node_color="#1f77b4",
        edgecolors="white",
        linewidths=1.5,
        ax=ax
    )

    # 3. Gắn nhãn ID + Tên viết tắt hơi lệch lên trên nút một chút để không đè vào chấm tròn
    labels = {node_id: f"{node_id}:{data['label']}" for node_id, data in G.nodes(data=True)}
    label_pos = {node_id: (lon, lat + 0.45) for node_id, (lon, lat) in pos.items()}
    nx.draw_networkx_labels(
        G, label_pos,
        labels=labels,
        font_size=8,
        font_weight="bold",
        ax=ax
    )

    # 4. Tạo thanh chú giải màu (Colorbar) bên phải biểu đồ
    sm = cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, shrink=0.82)
    cbar.set_label("Tỷ lệ dung lượng đã sử dụng (%)", fontsize=11, fontweight="bold")

    # 5. Trang trí tiêu đề, nhãn trục và hiển thị số tọa độ trên trục
    ax.set_title("Đồ hình mạng AT&T Bắc Mỹ - Mức độ sử dụng băng thông (Phần 1)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Kinh độ (Longitude)", fontsize=11)
    ax.set_ylabel("Vĩ độ (Latitude)", fontsize=11)
    ax.tick_params(left=True, bottom=True, labelleft=True, labelbottom=True)
    ax.grid(True, linestyle="--", alpha=0.4)

    plt.tight_layout()
    img_path = os.path.join(output_dir, "part1_network_utilization.png")
    plt.savefig(img_path, dpi=300)
    plt.close(fig)
    print(f"[OK] Đã lưu bản đồ mạng tại: {img_path}")

def export_part2_results(df_scenarios, output_dir):
    """Lưu bảng thống kê 56 kịch bản sự cố và Top 5 liên kết tổn thất lớn nhất."""
    os.makedirs(output_dir, exist_ok=True)

    # Sắp xếp giảm dần theo băng thông không thể phục hồi
    df_ranked = df_scenarios.sort_values(
        by=["Unrecovered BW (Mbps)", "Affected Demands"],
        ascending=[False, False]
    )

    csv_file = os.path.join(output_dir, "part2_all_56_scenarios.csv")
    excel_file = os.path.join(output_dir, "part2_failure_analysis.xlsx")

    df_scenarios.to_csv(csv_file, index=False, encoding="utf-8-sig")

    # Xuất ra file Excel gồm 2 sheet: Toàn bộ 56 kịch bản & Top 5 tử huyệt
    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        df_scenarios.to_excel(writer, sheet_name="All_56_Scenarios", index=False)
        df_ranked.head(5).to_excel(writer, sheet_name="Top_5_Critical_Links", index=False)

    print(f"[OK] Đã xuất kết quả Phần 2 ra:\n  - {csv_file}\n  - {excel_file}")

import numpy as np  # Thêm dòng này lên đầu file visualizer.py


def export_part3_results(df_before, df_after, selection_history, output_dir):
    """Xuất bảng so sánh trước/sau nâng cấp ra Excel và vẽ biểu đồ cột đối chiếu."""
    os.makedirs(output_dir, exist_ok=True)

# ###TEST
#     df_ranked = df_after.sort_values(
#         by=["Unrecovered BW (Mbps)", "Affected Demands"],
#         ascending=[False, False]
#     )

#     excel_file = os.path.join(output_dir, "part3_upgrade_analysis.xlsx")
#     with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
#         df_after.to_excel(writer, sheet_name="All_56_Scenarios", index=False)
#         df_ranked.to_excel(writer, sheet_name="Top_5_Critical_Links", index=False)


# ###TEST
    # Ghép kết quả trước và sau nâng cấp của từng liên kết để dễ đối chiếu
    df_comp = pd.merge(
        df_before[["Link IDs", "City Pair", "Affected Demands", "Recovered Demands", "Unrecovered BW (Mbps)"]],
        df_after[["Link IDs", "Recovered Demands", "Unrecovered BW (Mbps)"]],
        on="Link IDs",
        suffixes=(" (Trước)", " (Sau)")
    )
    df_comp["Mức giảm tổn thất (Mbps)"] = (
        df_comp["Unrecovered BW (Mbps) (Trước)"] - df_comp["Unrecovered BW (Mbps) (Sau)"]
    )

    df_selected = pd.DataFrame(selection_history)
    df_comp_sorted = df_comp.sort_values(by="Unrecovered BW (Mbps) (Trước)", ascending=False)

    # 1. Lưu file Excel gồm 3 sheet
    excel_file = os.path.join(output_dir, "part3_upgrade_comparison.xlsx")
    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        df_selected.to_excel(writer, sheet_name="5_Upgraded_Links", index=False)
        df_comp_sorted.to_excel(writer, sheet_name="Compare_All_56", index=False)

    print(f"[OK] Đã xuất báo cáo Phần 3 ra: {excel_file}")

    # 2. Vẽ biểu đồ cột so sánh Top 10 kịch bản nghiêm trọng nhất trước và sau nâng cấp
    top10 = df_comp_sorted.head(10)
    fig, ax = plt.subplots(figsize=(12, 6))

    x = np.arange(len(top10))
    width = 0.38

    ax.bar(x - width / 2, top10["Unrecovered BW (Mbps) (Trước)"], width,
           label="Trước nâng cấp (Max = 99 Mbps)", color="#d62728")
    ax.bar(x + width / 2, top10["Unrecovered BW (Mbps) (Sau)"], width,
           label="Sau nâng cấp 5 liên kết (Max = 75 Mbps)", color="#2ca02c")

    ax.set_xticks(x)
    ax.set_xticklabels(top10["City Pair"], rotation=28, ha="right", fontsize=9)
    ax.set_ylabel("Băng thông không thể phục hồi (Mbps)", fontsize=11)
    ax.set_title("So sánh tổn thất băng thông trước và sau nâng cấp (Top 10 sự cố lớn nhất)",
                 fontsize=12, fontweight="bold")
    ax.legend(fontsize=10)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()
    img_path = os.path.join(output_dir, "part3_before_after_chart.png")
    plt.savefig(img_path, dpi=300)
    plt.close(fig)
    print(f"[OK] Đã lưu biểu đồ so sánh tại: {img_path}")