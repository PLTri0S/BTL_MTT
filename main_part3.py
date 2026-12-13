import pandas as pd
from network_utils import load_network, load_demands
from routing_engine import run_normal_routing
from restoration_engine import run_all_failure_scenarios
from upgrade_engine import select_best_5_links_greedy
from visualizer import export_part3_results


def main():
    gml_file = "AttMpls.gml"
    csv_file = "AttDemands.csv"
    output_folder = "output_part3"

    # 1. Tái tạo đúng trạng thái mạng và lộ trình các demand đã chấp nhận ở Phần 1
    G_base = load_network(gml_file)
    df_demands = load_demands(csv_file)
    accepted_demands, _ = run_normal_routing(G_base, df_demands)

    # 2. Chạy đánh giá mốc trước khi nâng cấp (kết quả Phần 2)
    df_before = run_all_failure_scenarios(G_base, accepted_demands)

    print("=" * 78)
    print("BẮT ĐẦU TÌM 5 LIÊN KẾT NÂNG CẤP (+50 Mbps/LIÊN KẾT) - THUẬT TOÁN GREEDY MIN-MAX")
    print("=" * 78)

    # 3. Tìm 5 liên kết cần nâng cấp
    G_upgraded, selection_history = select_best_5_links_greedy(
        G_base, accepted_demands, num_upgrades=5, bonus_bw=50.0
    )

    # 4. Chạy lại toàn bộ 56 kịch bản sự cố sau khi nâng cấp
    df_after = run_all_failure_scenarios(G_upgraded, accepted_demands)

    # 5. Tổng hợp và in bảng so sánh trước vs. sau nâng cấp
    worst_before = df_before.sort_values(by="Unrecovered BW (Mbps)", ascending=False).iloc[0]
    worst_after = df_after.sort_values(by="Unrecovered BW (Mbps)", ascending=False).iloc[0]

    total_loss_before = df_before["Unrecovered BW (Mbps)"].sum()
    total_loss_after = df_after["Unrecovered BW (Mbps)"].sum()

    print("\n" + "=" * 78)
    print("DANH SÁCH 5 LIÊN KẾT ĐƯỢC CHỌN NÂNG CẤP")
    print("=" * 78)
    df_selected = pd.DataFrame(selection_history)
    print(df_selected[["Thứ tự chọn", "Link IDs", "City Pair",
                       "Dung lượng cũ (Mbps)", "Dung lượng mới (Mbps)"]].to_string(index=False))

    print("\n" + "=" * 78)
    print("SO SÁNH MỨC TỔN THẤT BĂNG THÔNG TRƯỚC VÀ SAU KHI NÂNG CẤP")
    print("=" * 78)
    print(f"- Kịch bản tệ nhất TRƯỚC nâng cấp : Đứt {worst_before['Link IDs']} ({worst_before['City Pair']}) "
          f"-> Mất {worst_before['Unrecovered BW (Mbps)']} Mbps")
    print(f"- Kịch bản tệ nhất SAU nâng cấp   : Đứt {worst_after['Link IDs']} ({worst_after['City Pair']}) "
          f"-> Mất {worst_after['Unrecovered BW (Mbps)']} Mbps")
    print(f"- Mức giảm tổn thất lớn nhất      : "
          f"{worst_before['Unrecovered BW (Mbps)'] - worst_after['Unrecovered BW (Mbps)']:.2f} Mbps "
          f"(giảm {(1 - worst_after['Unrecovered BW (Mbps)']/worst_before['Unrecovered BW (Mbps)'])*100:.2f}%)")
    print(f"- Tổng tổn thất cả 56 kịch bản    : {total_loss_before:.2f} Mbps -> {total_loss_after:.2f} Mbps "
          f"(giảm {total_loss_before - total_loss_after:.2f} Mbps)")
    print("=" * 78)

    # 6. Xuất file Excel và biểu đồ so sánh
    print()
    export_part3_results(df_before, df_after, selection_history, output_folder)


if __name__ == "__main__":
    main()