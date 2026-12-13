from network_utils import load_network, load_demands
from routing_engine import run_normal_routing
from visualizer import export_accepted_table, plot_network_utilization


def main():
    gml_file = "AttMpls.gml"
    csv_file = "AttDemands.csv"
    output_folder = "output_part1"

    # 1. Nạp dữ liệu mạng và danh sách 200 yêu cầu truyền thông
    G = load_network(gml_file)
    df_demands = load_demands(csv_file)

    # 2. Chạy định tuyến trong điều kiện bình thường (Phần 1)
    accepted_demands, rejected_demands = run_normal_routing(G, df_demands)

    # 3. Tính toán các chỉ số tổng hợp theo yêu cầu đề bài
    num_accepted = len(accepted_demands)
    total_accepted_bw = sum(item["Bandwidth (Mbps)"] for item in accepted_demands)
    total_requested_bw = df_demands["bw"].sum()

    print("=" * 60)
    print("KẾT QUẢ PHẦN 1: ĐỊNH TUYẾN TRONG ĐIỀU KIỆN BÌNH THƯỜNG")
    print("=" * 60)
    print(f"- Tổng số demand xử lý     : {len(df_demands)}")
    print(f"- Số demand được chấp nhận : {num_accepted}")
    print(f"- Số demand bị từ chối     : {len(rejected_demands)}")
    print(f"- Tổng băng thông đáp ứng  : {total_accepted_bw:.2f} / {total_requested_bw:.2f} Mbps")
    print("=" * 60)

    # In thử 5 demand đầu tiên ra màn hình để kiểm tra nhanh
    print("\nVí dụ 5 demand đầu tiên được chấp nhận:")
    for item in accepted_demands[:5]:
        print(f"  ID {item['Demand ID']:3d} | {item['Bandwidth (Mbps)']:4.1f} Mbps | "
              f"{item['Total Distance (km)']:7.2f} km | {item['Path (City Labels)']}")

    # 4. Xuất bảng đầy đủ ra file Excel/CSV và vẽ bản đồ mạng
    print()
    export_accepted_table(accepted_demands, output_folder)
    plot_network_utilization(G, output_folder)


if __name__ == "__main__":
    main()