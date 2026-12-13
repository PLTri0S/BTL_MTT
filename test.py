import networkx as nx
import pandas as pd
import matplotlib

# 1. Đọc file đồ hình mạng GML (dùng id làm nhãn nút để khớp với file CSV)
G = nx.read_gml("AttMpls.gml", label="id")
print(f"Đọc thành công AttMpls.gml: {G.number_of_nodes()} nút, {G.number_of_edges()} liên kết.")

# 2. Đọc file CSV và bỏ qua các dòng bắt đầu bằng '#'
df = pd.read_csv(
    "AttDemands.csv",
    comment="#",
    header=None,
    names=["demand_id", "src", "dst", "bw"]
)
print(f"Đọc thành công AttDemands.csv: {len(df)} demands.")
print(df.head(3))