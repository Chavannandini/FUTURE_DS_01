"""
============================================================
FUTURE INTERNS — Data Science & Analytics Internship
Task 01 : Business Sales Performance Analytics
Repository : FUTURE_DS_01
Author     : DS Intern
Dataset    : 1,000 transactions · Jan–Dec 2024
============================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import warnings
warnings.filterwarnings('ignore')

# ── 0. Load Data ────────────────────────────────────────────
df = pd.read_csv('sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month_Num'] = df['Date'].dt.month
df['Month'] = df['Date'].dt.month_name()

print("=" * 60)
print("FUTURE INTERNS | Task 01 — Sales Performance Analytics")
print("=" * 60)

# ── 1. KPI Summary ──────────────────────────────────────────
total_revenue = df['Revenue'].sum()
total_orders  = len(df)
avg_order_val = df['Revenue'].mean()
total_units   = df['Quantity'].sum()
num_products  = df['Product'].nunique()
num_customers = df['Customer_ID'].nunique()

print(f"\n{'KPI':=<40}")
print(f"  Total Revenue        : ₹{total_revenue:>12,.2f}")
print(f"  Total Orders         : {total_orders:>12,}")
print(f"  Avg Order Value      : ₹{avg_order_val:>12,.2f}")
print(f"  Total Units Sold     : {total_units:>12,}")
print(f"  Unique Products      : {num_products:>12,}")
print(f"  Unique Customers     : {num_customers:>12,}")

# ── 2. Category Performance ─────────────────────────────────
cat = df.groupby('Category').agg(
    Revenue=('Revenue', 'sum'),
    Orders=('Revenue', 'count'),
    Units=('Quantity', 'sum'),
    AvgPrice=('Unit_Price', 'mean')
).sort_values('Revenue', ascending=False).reset_index()
cat['Revenue_Share%'] = (cat['Revenue'] / total_revenue * 100).round(2)

print(f"\n{'Category Performance':=<60}")
print(cat[['Category','Revenue','Orders','Units','Revenue_Share%']].to_string(index=False))

# ── 3. Regional Performance ─────────────────────────────────
reg = df.groupby('Region').agg(
    Revenue=('Revenue', 'sum'),
    Orders=('Revenue', 'count'),
    AvgOrderVal=('Revenue', 'mean')
).sort_values('Revenue', ascending=False).reset_index()
reg['Revenue_Share%'] = (reg['Revenue'] / total_revenue * 100).round(2)

print(f"\n{'Regional Performance':=<60}")
print(reg.to_string(index=False))

# ── 4. Top 10 Products ──────────────────────────────────────
top10 = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(10).reset_index()
top10.columns = ['Product', 'Revenue']

print(f"\n{'Top 10 Products by Revenue':=<60}")
print(top10.to_string(index=False))

# ── 5. Monthly Trend ────────────────────────────────────────
monthly = df.groupby('Month_Num').agg(
    Revenue=('Revenue','sum'), Orders=('Revenue','count')
).reset_index().sort_values('Month_Num')
month_names = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
monthly['Month'] = month_names

print(f"\n{'Monthly Revenue':=<40}")
print(monthly[['Month','Revenue','Orders']].to_string(index=False))

# ── 6. Quarterly Summary ────────────────────────────────────
quarterly = df.groupby('Quarter').agg(
    Revenue=('Revenue','sum'), Orders=('Revenue','count')
).reset_index().sort_values('Quarter')

print(f"\n{'Quarterly Summary':=<40}")
print(quarterly.to_string(index=False))

# ── 7. Discount Impact ──────────────────────────────────────
disc = df.groupby('Discount').agg(
    Revenue=('Revenue','sum'), Orders=('Revenue','count')
).reset_index()
disc['Discount_Label'] = disc['Discount'].map(
    {0:'No Discount',0.05:'5%',0.10:'10%',0.15:'15%',0.20:'20%'})

print(f"\n{'Discount Impact':=<40}")
print(disc[['Discount_Label','Revenue','Orders']].to_string(index=False))

# ── 8. Visualizations ───────────────────────────────────────
COLORS = ['#6c63ff','#00d4aa','#ffd166','#ff6b6b','#06b6d4','#f97316','#ec4899']
BG = '#0b0e1a'; CARD = '#1a1f35'; TEXT = '#e8eaf0'; MUTED = '#7b82a0'

plt.rcParams.update({
    'figure.facecolor': BG, 'axes.facecolor': CARD,
    'text.color': TEXT, 'axes.labelcolor': TEXT,
    'xtick.color': MUTED, 'ytick.color': MUTED,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.edgecolor': '#252d4a', 'grid.color': '#252d4a',
    'grid.alpha': 0.5
})

fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.patch.set_facecolor(BG)
fig.suptitle('Business Sales Performance Analytics — 2024\nFUTURE_DS_01 | Future Interns',
             fontsize=15, fontweight='bold', color=TEXT, y=1.01)

# (a) Monthly Revenue
ax = axes[0, 0]
ax.plot(monthly['Month'], monthly['Revenue'], color=COLORS[0], linewidth=2.5, marker='o', markersize=5)
ax.fill_between(range(12), monthly['Revenue'], alpha=0.15, color=COLORS[0])
ax.set_title('Monthly Revenue Trend', fontweight='bold', color=TEXT)
ax.set_xticklabels(month_names, rotation=45, ha='right', fontsize=8)
ax.set_xticks(range(12))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax.grid(True, axis='y', alpha=0.3)

# (b) Category Pie
ax = axes[0, 1]
wedges, texts, autotexts = ax.pie(
    cat['Revenue'], labels=cat['Category'], colors=COLORS[:len(cat)],
    autopct='%1.1f%%', pctdistance=0.8,
    wedgeprops={'linewidth': 2, 'edgecolor': BG}
)
for t in texts: t.set_color(TEXT); t.set_fontsize(8)
for at in autotexts: at.set_color(BG); at.set_fontweight('bold'); at.set_fontsize(7)
ax.set_title('Revenue by Category', fontweight='bold', color=TEXT)

# (c) Regional Bar
ax = axes[0, 2]
bars = ax.bar(reg['Region'], reg['Revenue'], color=COLORS[:5], edgecolor='none', width=0.6)
ax.set_title('Revenue by Region', fontweight='bold', color=TEXT)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax.grid(True, axis='y', alpha=0.3)
for bar, val in zip(bars, reg['Revenue']):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+2000,
            f'₹{val/1000:.0f}K', ha='center', fontsize=8, color=TEXT, fontweight='bold')

# (d) Top 10 Products
ax = axes[1, 0]
colors_prod = [COLORS[0]]*5 + [COLORS[1]]*2 + [COLORS[2]]*3
h = ax.barh(top10['Product'][::-1], top10['Revenue'][::-1],
            color=colors_prod[::-1], edgecolor='none', height=0.65)
ax.set_title('Top 10 Products by Revenue', fontweight='bold', color=TEXT)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax.grid(True, axis='x', alpha=0.3)

# (e) Quarterly
ax = axes[1, 1]
qcols = [MUTED, COLORS[1], COLORS[1], COLORS[0]]
bars2 = ax.bar(quarterly['Quarter'], quarterly['Revenue'], color=qcols, edgecolor='none', width=0.5)
ax.set_title('Quarterly Revenue', fontweight='bold', color=TEXT)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax.grid(True, axis='y', alpha=0.3)
for bar, val in zip(bars2, quarterly['Revenue']):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+2000,
            f'₹{val/1000:.0f}K', ha='center', fontsize=9, color=TEXT, fontweight='bold')

# (f) Discount analysis
ax = axes[1, 2]
disc_sorted = disc.sort_values('Discount')
ax.bar(disc_sorted['Discount_Label'], disc_sorted['Orders'],
       color=COLORS[3], edgecolor='none', width=0.6, label='Orders', alpha=0.85)
ax2b = ax.twinx()
ax2b.plot(disc_sorted['Discount_Label'], disc_sorted['Revenue'],
          color=COLORS[2], marker='D', linewidth=2, markersize=7)
ax.set_title('Discount vs Orders & Revenue', fontweight='bold', color=TEXT)
ax.set_ylabel('Orders', color=MUTED)
ax2b.set_ylabel('Revenue (₹)', color=COLORS[2])
ax2b.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax2b.tick_params(colors=COLORS[2])
ax.grid(True, axis='y', alpha=0.2)

plt.tight_layout()
plt.savefig('FUTURE_DS_01_charts.png', dpi=150, bbox_inches='tight', facecolor=BG)
print("\n✅ Charts saved: FUTURE_DS_01_charts.png")

# ── 9. Recommendations ──────────────────────────────────────
print(f"\n{'ACTIONABLE RECOMMENDATIONS':=<60}")
recommendations = [
    ("1", "Scale Electronics", "70.7% of revenue. Add bundles, increase Q4 stock."),
    ("2", "Boost Central Region", "Only 11.7% share vs West's 24%. Target campaigns needed."),
    ("3", "Smooth Q1–Q3 Revenue", "Mid-year sales events to reduce Q4 over-dependence."),
    ("4", "Grow Low-Rev Categories", "Books + F&B < 2.5%. Cross-sell from Electronics."),
    ("5", "Personalise Discounts", "60% orders discounted. Shift to LTV-based targeting."),
    ("6", "Launch Loyalty Programme", "Leverage 888 unique customers for repeat purchases."),
]
for num, title, detail in recommendations:
    print(f"  [{num}] {title:<26} — {detail}")

print("\n" + "=" * 60)
print("Analysis Complete | FUTURE_DS_01 | Future Interns")
print("=" * 60)
