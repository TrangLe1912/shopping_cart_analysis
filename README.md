## Mục tiêu ngắn gọn
Xác định sản phẩm xuất hiện nhiều nhất trong các luật (cả làm antecedent lẫn consequent).
Đánh giá vai trò “hub” bằng tần suất, trọng số theo lift/confidence và chỉ số đồ thị (degree/eigenvector centrality).
Đề xuất cách bố trí hàng hóa + chiến lược cross-sell dựa trên sản phẩm hub.
## Code thực hiện (chạy trong project root — sử dụng pandas, networkx, ast)
Tệp luật: data/processed/rules_apriori_filtered.csv
Mã tự động xử lý trường hợp các cột chứa chuỗi dạng list/frozenset.
# Python 3 snippet (chạy trong project root)
import ast
from collections import Counter, defaultdict
import pandas as pd
import networkx as nx

RULES_CSV = "data/processed/rules_apriori_filtered.csv"

def parse_itemset(cell):
    # cell có thể đã là list/set hoặc là chuỗi "frozenset({...})" hoặc "['A','B']"
    if pd.isna(cell):
        return []
    if isinstance(cell, (set, frozenset, list, tuple)):
        return list(cell)
    try:
        val = ast.literal_eval(cell)
        # val có thể là frozenset, set, list, tuple
        if isinstance(val, (set, frozenset)):
            return list(val)
        if isinstance(val, (list, tuple)):
            return list(val)
    except Exception:
        # fallback: tách theo dấu phẩy trong chuỗi
        s = str(cell).strip()
        # loại bỏ ngoặc
        s = s.strip("[](){}")
        if not s:
            return []
        return [p.strip().strip(\"'\\\"\") for p in s.split(",") if p.strip()]
    return []

# Load rules
df = pd.read_csv(RULES_CSV)

# Ensure needed columns exist
for col in ["antecedents", "consequents", "lift", "confidence", "support"]:
    if col not in df.columns:
        raise RuntimeError(f"Thiếu cột {col} trong {RULES_CSV}")

# Parse itemsets
df["ante_list"] = df["antecedents"].apply(parse_itemset)
df["cons_list"] = df["consequents"].apply(parse_itemset)

# Count appearances
ante_count = Counter()
cons_count = Counter()
total_count = Counter()
lift_weighted = defaultdict(float)
conf_weighted = defaultdict(float)
support_weighted = defaultdict(float)

for _, r in df.iterrows():
    lift = float(r.get("lift", 1.0) or 1.0)
    conf = float(r.get("confidence", 0.0) or 0.0)
    supp = float(r.get("support", 0.0) or 0.0)
    for a in r["ante_list"]:
        ante_count[a] += 1
        total_count[a] += 1
        lift_weighted[a] += lift
        conf_weighted[a] += conf
        support_weighted[a] += supp
    for c in r["cons_list"]:
        cons_count[c] += 1
        total_count[c] += 1
        lift_weighted[c] += lift
        conf_weighted[c] += conf
        support_weighted[c] += supp

# Top products by raw count
TOP_N = 20
top_total = total_count.most_common(TOP_N)
top_ante = ante_count.most_common(10)
top_cons = cons_count.most_common(10)

print("Top products by total appearances (antecedent+consequent):")
for p, cnt in top_total:
    print(f"- {p}: {cnt} laws (lift_sum={lift_weighted[p]:.2f}, conf_sum={conf_weighted[p]:.2f})")

# Build directed graph (antecedent -> consequent), weight by lift
G = nx.DiGraph()
for _, r in df.iterrows():
    lift = float(r.get("lift", 1.0) or 1.0)
    for a in r["ante_list"]:
        for c in r["cons_list"]:
            if G.has_edge(a, c):
                G[a][c]["weight"] += lift
                G[a][c]["count"] += 1
            else:
                G.add_edge(a, c, weight=lift, count=1)

# Compute centralities
in_deg = dict(G.in_degree(weight="count"))
out_deg = dict(G.out_degree(weight="count"))
degree = dict(G.degree(weight="count"))
try:
    ev = nx.eigenvector_centrality_numpy(G, weight="weight")
except Exception:
    ev = {n: 0.0 for n in G.nodes()}

# Combine metrics into DataFrame
metrics = []
for node in G.nodes():
    metrics.append({
        "product": node,
        "in_degree": in_deg.get(node, 0),
        "out_degree": out_deg.get(node, 0),
        "degree": degree.get(node, 0),
        "eigenvector": ev.get(node, 0.0),
        "appearance_count": total_count.get(node, 0),
        "lift_sum": lift_weighted.get(node, 0.0),
        "conf_sum": conf_weighted.get(node, 0.0),
    })

metrics_df = pd.DataFrame(metrics).sort_values(["appearance_count", "eigenvector"], ascending=False)
print("\nTop hubs by appearance + eigenvector (sample):")
print(metrics_df.head(10))
## Giải thích và chỉ số đề xuất dùng để xếp hạng “hub”
appearance_count: số lần sản phẩm xuất hiện trong mọi luật (đơn giản, dễ hiểu).
lift_sum / conf_sum: tổng lift / confidence của các luật có sản phẩm đó — cho biết sản phẩm liên quan đến các luật mạnh đến mức nào.
in_degree / out_degree: trong đồ thị antecedent→consequent, in_degree lớn nghĩa nhiều luật chỉ ra sản phẩm này là consequent (hay là “điểm đến” gợi ý), out_degree lớn nghĩa hay là antecedent (khi mua A thường dẫn tới mua B).
eigenvector centrality: sản phẩm có giá trị cao là có kết nối đến các nút quan trọng khác — chỉ số “hub” tổng quát.
## Cách diễn giải kết quả (khi có output)
Nếu một sản phẩm có appearance_count cao và out_degree cao → sản phẩm đó thường là trigger (antecedent) cho nhiều sản phẩm khác → phù hợp để đặt ở vị trí xem nhiều (near entrance) để kích hoạt cross-sell.
Nếu một sản phẩm có appearance_count cao và in_degree cao → nhiều luật dẫn tới nó (consequent) → sản phẩm “mồi” tốt cho khuyến mãi (ví dụ "mua A → đề xuất B"), hoặc đặt gần các trigger.
Eigenvector cao → sản phẩm “trung tâm” trong mạng luật: đặt ở vị trí trung tâm cửa hàng / endcap để tối đa hiển thị.
## Đề xuất bố trí hàng hóa & chiến lược cross-sell
Vị trí vật lý:
Sản phẩm hub (top eigenvector/appearance): đặt ở endcap, khu vực trung chuyển hoặc quầy thanh toán để tăng khả năng tiếp xúc.
Những cặp A→B (lift/ confidence cao): đặt A gần B (cùng kệ, kệ cạnh nhau) hoặc làm combo.
Nếu A là trigger (out_degree cao): đặt A ở lối vào hoặc khu vực promtion để khuyến khích mua thêm.
Chiến lược khuyến mãi:
Thiết kế bundle cho cặp/lũy A+B nếu lift cao (mặc dù support thấp) — phù hợp cho margin cao/khách mục tiêu.
Dùng cross-sell thời gian thực trên web/app: khi khách có A trong giỏ, gợi ý B (dựa trên highest-confidence consequents).
Đánh giá vận hành:
Kiểm tra tồn kho & margin: ưu tiên hubs có margin đủ tốt để làm promotion.
A/B test: triển khai thay đổi bố trí cho 1 tuần, so sánh tăng doanh số trung bình giỏ hàng.