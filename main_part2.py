from network_utils import load_network, load_demands
from routing_engine import run_normal_routing
from restoration_engine import run_all_failure_scenarios
from visualizer import export_part2_results


def main():
    gml_file = "AttMpls.gml"
    csv_file = "AttDemands.csv"
    output_folder = "part2"

    # 1. Tái tạo trạng thái mạng sau Phần 1
    G = load_network(gml_file)
    df_demands = load_demands(csv_file)
    accepted_demands, _ = run_normal_routing(G, df_demands)

    # 2. Chạy mô phỏng đứt lần lượt 56 liên kết (Phần 2)
    df_scenarios = run_all_failure_scenarios(G, accepted_demands)

    # 3. Lấy Top 5 liên kết gây tổn thất băng thông lớn nhất khi bị đứt
    top5_critical = df_scenarios.sort_values(
        by=["Unrecovered BW (Mbps)", "Affected Demands"],
        ascending=[False, False]
    ).head(5)

    print("=" * 75)
    print("PART 2: TOP 5 CRITICAL LINK")
    print("=" * 75)
    cols_to_show = [
        "Link IDs", "City Pair", "Initial Traffic (Mbps)",
        "Affected Demands", "Recovered Demands", "Unrecovered BW (Mbps)"
    ]
    print(top5_critical[cols_to_show].to_string(index=False))

    # 4. Kiểm tra liên kết mang nhiều lưu lượng nhất ở Phần 1
    max_traffic_row = df_scenarios.sort_values(
        by="Initial Traffic (Mbps)", ascending=False
    ).iloc[0]

    print("=" * 75)
    print(f"- Link carry highest BW: {max_traffic_row['Link IDs']} ({max_traffic_row['City Pair']})")
    print(f"- Current Capacity     : {max_traffic_row['Initial Traffic (Mbps)']} / {max_traffic_row['Link Capacity (Mbps)']} Mbps")
    print(f"- Affected demands     : {max_traffic_row['Affected Demands']}")
    print(f"- Recovered demands    : {max_traffic_row['Recovered Demands']}")
    print(f"- Unrecovered demands  : {max_traffic_row['Unrecovered BW (Mbps)']} Mbps")
    print("=" * 75)

    # 5. Xuất toàn bộ bảng số liệu ra file
    print()
    export_part2_results(df_scenarios, output_folder)


if __name__ == "__main__":
    main()