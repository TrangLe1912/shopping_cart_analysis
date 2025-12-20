import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
from mlxtend.frequent_patterns import apriori, association_rules
import os

# =========================
# 1. PIPELINE OOP
# =========================

class DataCleaner:
    def __init__(self, file_path):
        self.file_path = file_path

    def load_and_clean(self):
        print("Reading data from:", self.file_path)

        df = pd.read_csv(self.file_path, encoding="ISO-8859-1")

        # Loại bỏ hóa đơn huỷ
        df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

        # Chỉ lấy UK
        df = df[df['Country'] == 'United Kingdom']

        # Bỏ dòng thiếu CustomerID
        df = df.dropna(subset=['CustomerID'])

        # Bỏ quantity và price <= 0
        df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]

        return df


class BasketPreparer:
    def __init__(self, df):
        self.df = df

    def prepare_basket(self):
        basket = (
            self.df
            .groupby(['InvoiceNo', 'Description'])['Quantity']
            .sum()
            .unstack()
            .fillna(0)
        )

        basket_bool = basket.applymap(lambda x: 1 if x > 0 else 0)
        return basket_bool.astype(bool)


class AprioriPipeline:
    def __init__(self, basket_bool, min_support, min_conf, min_lift):
        self.basket_bool = basket_bool
        self.min_support = min_support
        self.min_conf = min_conf
        self.min_lift = min_lift

    def run(self):
        frequent_itemsets = apriori(
            self.basket_bool,
            min_support=self.min_support,
            use_colnames=True
        )

        rules = association_rules(
            frequent_itemsets,
            metric="confidence",
            min_threshold=self.min_conf
        )

        rules = rules[rules['lift'] >= self.min_lift]
        return rules


# =========================
# 2. THAY ĐỔI THAM SỐ
# =========================

def run_experiments(basket_bool):
    experiments = {
        "Default": (0.01, 0.3, 1.2),
        "Low support": (0.005, 0.3, 1.2),
        "High confidence": (0.01, 0.5, 1.2)
    }

    results = {}

    for name, (sup, conf, lift) in experiments.items():
        pipeline = AprioriPipeline(basket_bool, sup, conf, lift)
        rules = pipeline.run()
        results[name] = rules
        print(f"{name}: {len(rules)} rules")

    return results


# =========================
# 3. TRỰC QUAN HÓA
# =========================

def plot_top_lift(rules, title):
    top_rules = rules.sort_values("lift", ascending=False).head(10)

    labels = (
        top_rules['antecedents'].astype(str)
        + " → "
        + top_rules['consequents'].astype(str)
    )

    plt.figure(figsize=(10, 6))
    plt.barh(labels, top_rules['lift'])
    plt.xlabel("Lift")
    plt.title(title)
    plt.gca().invert_yaxis()
    plt.show()


def plot_support_confidence(rules, title):
    plt.figure(figsize=(8, 6))
    plt.scatter(rules['support'], rules['confidence'])
    plt.xlabel("Support")
    plt.ylabel("Confidence")
    plt.title(title)
    plt.show()


def plot_network(rules, title):
    G = nx.Graph()
    top_rules = rules.sort_values("lift", ascending=False).head(15)

    for _, row in top_rules.iterrows():
        for a in row['antecedents']:
            for c in row['consequents']:
                G.add_edge(a, c, weight=row['lift'])

    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, k=0.5)
    nx.draw(G, pos, with_labels=True, node_size=1200)
    plt.title(title)
    plt.show()


# =========================
# MAIN
# =========================

if __name__ == "__main__":

    # 👉 XÁC ĐỊNH ĐƯỜNG DẪN CHUẨN
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "online_retail.csv")

    # 1. Làm sạch dữ liệu
    cleaner = DataCleaner(DATA_PATH)
    df_clean = cleaner.load_and_clean()

    # 2. Chuẩn bị giỏ hàng
    basket_preparer = BasketPreparer(df_clean)
    basket_bool = basket_preparer.prepare_basket()

    # 3. Chạy Apriori với nhiều tham số
    results = run_experiments(basket_bool)

    # 4. Trực quan hóa kết quả (lấy bộ Default)
    rules_default = results["Default"]

    plot_top_lift(rules_default, "Top Rules by Lift")
    plot_support_confidence(rules_default, "Support vs Confidence")
    plot_network(rules_default, "Product Association Network")
