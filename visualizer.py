import os
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import matplotlib.ticker as mticker
import numpy as np

def build_link_usage_table(G):
    rows = []
    for u, v, data in G.edges(data=True):
        rows.append({
            "Link IDs": f"({u}, {v})",
            "City Pair": f"{u}({G.nodes[u]['label']}) - {v}({G.nodes[v]['label']})",
            "Distance (km)": round(data["distance"], 2),
            "Capacity (Mbps)": data["capacity"],
            "Used BW (Mbps)": round(data["used_bw"], 2),
            "Remaining BW (Mbps)": round(data["capacity"] - data["used_bw"], 2),
            "Utilization (%)": round(data["used_bw"] / data["capacity"] * 100, 2),
        })
    return pd.DataFrame(rows)

def export_accepted_table(accepted_demands, G, output_dir):
    """Lưu bảng danh sách các demand được chấp nhận ra file CSV và Excel."""
    os.makedirs(output_dir, exist_ok=True)
    df_out = pd.DataFrame(accepted_demands)
    df_links = build_link_usage_table(G)

    csv_file = os.path.join(output_dir, "part1_accepted_demands.csv")
    csv_file1 = os.path.join(output_dir, "part1_link_usages.csv")
    excel_file = os.path.join(output_dir, "part1_accepted_demands.xlsx")

    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        df_out.to_excel(writer, sheet_name="Accepted_Demands", index=False)
        df_links.to_excel(writer, sheet_name="Link_Usage", index=False)

    df_out.to_csv(csv_file, index=False, encoding="utf-8-sig")
    df_links.to_csv(csv_file1, index=False, encoding="utf-8-sig")
    print(f"[OK] Export part 1 result to:\n - {csv_file}\n - {csv_file1}\n - {excel_file}")


def plot_network_utilization(G, output_dir):
    """Vẽ đồ hình mạng theo kinh độ - vĩ độ với độ chia chi tiết và tô màu tỷ lệ sử dụng băng thông."""
    os.makedirs(output_dir, exist_ok=True)
    # Tăng kích thước ảnh để các node và tuyến thoáng hơn
    fig, ax = plt.subplots(figsize=(18, 10))

    # Tạo từ điển tọa độ {node_id: (Longitude, Latitude)}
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

    cmap = plt.get_cmap("RdYlGn_r")
    norm = mcolors.Normalize(vmin=0, vmax=100)

    # 1. Vẽ các liên kết (cạnh)
    nx.draw_networkx_edges(
        G, pos,
        edgelist=edges,
        edge_color=utilizations,
        edge_cmap=cmap,
        edge_vmin=0,
        edge_vmax=100,
        width=3.2,
        alpha=0.92,
        ax=ax
    )

    # 2. Vẽ các nút mạng (node to hơn, viền trắng rõ ràng)
    nx.draw_networkx_nodes(
        G, pos,
        node_size=500,
        node_color="#1f77b4",
        edgecolors="white",
        linewidths=1.8,
        ax=ax
    )

    # 3. Gắn nhãn ID + Tên viết tắt có nền trắng mờ để không bị đường cắt chữ
    labels = {node_id: f"{node_id}:{data['label']}" for node_id, data in G.nodes(data=True)}
    label_pos = {node_id: (lon, lat + 0.55) for node_id, (lon, lat) in pos.items()}
    nx.draw_networkx_labels(
        G, label_pos,
        labels=labels,
        font_size=8.5,
        font_weight="bold",
        bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.78),
        ax=ax
    )

    # 4. Thanh chú giải màu (Colorbar)
    sm = cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, shrink=0.82, pad=0.02)
    cbar.set_label("Tỷ lệ dung lượng đã sử dụng (%)", fontsize=11, fontweight="bold")

    # 5. Tăng độ chia trục (vạch chính + vạch phụ) và vẽ lưới hai cấp
    ax.xaxis.set_major_locator(mticker.MultipleLocator(2.5))  # Vạch chính mỗi 2.5° kinh độ
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(0.5))  # Vạch phụ mỗi 0.5° kinh độ
    ax.yaxis.set_major_locator(mticker.MultipleLocator(2.0))  # Vạch chính mỗi 2.0° vĩ độ
    ax.yaxis.set_minor_locator(mticker.MultipleLocator(0.5))  # Vạch phụ mỗi 0.5° vĩ độ

    ax.set_title("Đồ hình mạng AT&T Bắc Mỹ", fontsize=15, fontweight="bold", pad=12)
    ax.set_xlabel("Kinh độ (°)", fontsize=11)
    ax.set_ylabel("Vĩ độ (°)", fontsize=11)

    # Hiển thị cả vạch chính và vạch phụ
    ax.tick_params(which="major", left=True, bottom=True, labelleft=True, labelbottom=True, length=6, width=1.1)
    ax.tick_params(which="minor", left=True, bottom=True, length=3, width=0.8)

    # Lưới chính (đậm hơn) và lưới phụ (mờ hơn)
    ax.grid(which="major", linestyle="--", linewidth=0.8, alpha=0.55)
    ax.grid(which="minor", linestyle=":", linewidth=0.5, alpha=0.35)

    # Nới nhẹ biên để nhãn các node sát rìa (Seattle, Boston, Miami...) không bị cắt
    lons = [x for x, _ in pos.values()]
    lats = [y for _, y in pos.values()]
    ax.set_xlim(min(lons) - 2.0, max(lons) + 2.0)
    ax.set_ylim(min(lats) - 1.5, max(lats) + 2.0)

    plt.tight_layout()
    img_path = os.path.join(output_dir, "part1_network_utilization.png")
    plt.savefig(img_path, dpi=300)
    plt.close(fig)
    print(f"[OK] Saved network map in: {img_path}")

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

    print(f"[OK] Export part 2 result to:\n  - {csv_file}\n  - {excel_file}")


def export_part3_results(df_before, df_after, selection_history, output_dir):
    """Xuất bảng so sánh trước/sau nâng cấp ra Excel."""
    os.makedirs(output_dir, exist_ok=True)

    # Ghép kết quả trước và sau nâng cấp của từng liên kết để dễ đối chiếu
    df_comp = pd.merge(
        df_before[["Link IDs", "City Pair", "Affected Demands", "Recovered Demands", "Unrecovered BW (Mbps)"]],
        df_after[["Link IDs", "Recovered Demands", "Unrecovered BW (Mbps)"]],
        on="Link IDs",
        suffixes=(" (Before)", " (After)")
    )
    df_comp["BW loss reduced by (Mbps)"] = (
        df_comp["Unrecovered BW (Mbps) (Before)"] - df_comp["Unrecovered BW (Mbps) (After)"]
    )

    df_selected = pd.DataFrame(selection_history)
    df_comp_sorted = df_comp.sort_values(by="Unrecovered BW (Mbps) (Before)", ascending=False)

    # 1. Lưu file Excel gồm 3 sheet
    excel_file = os.path.join(output_dir, "part3_upgrade_comparison.xlsx")
    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        df_selected.to_excel(writer, sheet_name="5_Upgraded_Links", index=False)
        df_comp_sorted.to_excel(writer, sheet_name="Compare_All_56", index=False)

    print(f"[OK] Export file to: {excel_file}")
