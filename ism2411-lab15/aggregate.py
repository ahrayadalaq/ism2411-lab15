import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# ============================================
# Q1: Which region brings in the most revenue?
# ============================================
q1 = df.groupby("region")["revenue"].sum().reset_index()
q1 = q1.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(q1["region"], q1["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top = q1.iloc[0]
print(f"Q1 top region: {top['region']} with ${top['revenue']:,.2f}")
# Finding: South drove $610,185.68 in revenue, about 28.6% above the reginal average ($474,613).

# ============================================
# Q2: How does revenue change month to month?
# ============================================
df["month"] = df["order_date"].dt.month
q2 = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(9, 5))
plt.plot(q2.index, q2.values, marker="o", color="darkorange")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13), ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak = q2.idxmax()
pct_above = (q2.max() - q2.mean()) / q2.mean() * 100
print(f"Q2 peak month: {peak} with ${q2.max():,.2f}, {pct_above:.1f}% above average")
# Finding: Month 12 was the peak at $200,429.03, 25.9% above the monthly average.

# ============================================
# Q3: How big is a typical order?
# Exercise 5: Seaborn version. It replaces this matplotlib line:
#   plt.hist(df["revenue"], bins=20, color="seagreen", edgecolor="white")
# Difference I noticed: Seaborn gives more clear deafault styling (bar outlines, softer look) 
# with the same amount of code, and it labels the axis from the column name automatically.
# ============================================
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, color="seagreen")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print(f"Q3 median: ${df['revenue'].median():,.2f} | mean: ${df['revenue'].mean():,.2f}")
# Finding: The mean ($412.76) is much higher than the median ($145.00), so the distributionis 
# right-skewed. A few very large orders pull the mean up, so an analyst should use the median to 
# describe a typical order.

# ============================================
# Q4: Which product categories drive the most revenue?
# Chart type: horizontal bar, because it compares categories and
# long category names are easier to read on the y-axis. Sorted so the
# biggest category is at the top.
# ============================================
q4 = df.groupby("product_category")["revenue"].sum().sort_values()

plt.figure(figsize=(9, 5))
plt.barh(q4.index, q4.values, color="mediumpurple")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

share = q4.max() / q4.sum() * 100
print(f"Q4 top category: {q4.idxmax()} with ${q4.max():,.2f} ({share:.1f}% of total)")
# Finding: Electronics drove $627,982.77 in revenue, 32.4% of total sales.

# ============================================
# Exercise 6: Total revenue and order count per region
# ============================================
q6 = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count"),
)
q6["avg_order_value"] = q6["total_revenue"] / q6["order_count"]
print(q6.sort_values("total_revenue", ascending=False))
# Most orders: South (1,465) | Highest avg order value: North ($459.07)
# ============================================
# Reflection
# ============================================
# 1. Yes. Each chart has a clear title and labeled axes, and the bar charts are sorted, 
# so the top region and category stand out right away. Q3 might need a note in the title saying 
# the data is right-skewed.
# 2. Q1: South drove $610,185.68 in revenue, about 28.6% above the reginal average ($474,613).
#    Q2: Month 12 was the peak at $200,429.03, 25.9% above the monthly average.
#    Q3: The mean order ($412.76) is about 185% higher than the median ($145.00), showing a few 
#        large orders skew average.
# 3. Setup was the hardest part. Installing matplotlib and getting the terminal unstuck had me 
# struggling. Writing finding sentences with numbers and context also takes practice and time.