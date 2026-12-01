import matplotlib.pyplot as plt
import pandas as pd 
import seaborn as sns
sns.set_theme(style="darkgrid")

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
print(df.head())
df['revenue'] = df['unit_price'] * df['quantity_sold']
print(df.groupby('region')['revenue'].sum().reset_index())

df['month'] = df['order_date'].dt.month


by_region = df.groupby('region').agg({'revenue': 'sum', 'order_id': 'count'}).reset_index()
by_region['aov'] = by_region['revenue'] / by_region['order_id']
print(by_region.sort_values("aov", ascending=False))

by_region = (df.groupby('region')['revenue'].sum().reset_index()
             .sort_values('revenue', ascending=False))

print(by_region)

# plt.figure(figsize=(10, 5))

# plt.bar(by_region['region'], by_region['revenue'], color ='#fbbf24')

# plt.title('Total Revenue by Region')
# plt.xlabel('Region')
# plt.ylabel('Revenue ($)')
# plt.tight_layout()
# plt.savefig('charts/q1_revenue_by_region.png', dpi=150)
# plt.show()


# monthly = df.groupby('month')['revenue'].sum().reset_index()

# plt.plot(monthly['month'], monthly['revenue'], marker='o', linewidth=2, color='#60af5a')
# plt.savefig('charts/q2_revenue_by_month.png', dpi=150)
# plt.show()

# sns.barplot(data=df, x="region", y="revenue", errorbar=('ci',95), palette="Set2")
# plt.title('Revenue by Region')
# plt.savefig('charts/q2_seaborn_revenue.png', dpi=150)
# plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df['revenue'], bins=20, color='#60af5a',edgecolor='black',alpha=0.8)
plt.title('Order Size Distribution')
plt.xlabel('Revenue ($)')
plt.ylabel('Number of Orders')
plt.tight_layout()
plt.savefig('charts/q3_order_size_distribution.png', dpi=150)
plt.show()

print(df['revenue'].mean())
print(df['revenue'].median())
#from both these measures and the graph I think the data is left skewed meaning that there is are lots of negative values that may need to be looked at.

# ranked_cats = (df.groupby('product_category')['revenue'].sum().reset_index()
#                .sort_values('revenue', ascending=False))


# plt.figure(figsize=(10, 5))
# plt.bar(ranked_cats['product_category'], ranked_cats['revenue'], color ='#fbbf24')
# plt.title('Total Revenue by Product Category')
# plt.xlabel('Product Category')
# plt.ylabel('Revenue ($)')
# plt.tight_layout()
# plt.savefig('charts/q4_revenue_by_product_category.png', dpi=150)
# plt.show()

#reflection questions
#1. All the charts are clear and easy to understand.
#2. For the south drove 605,454.95 in revnue being 32% of total revenue. December had the highest revenue of $200,000. 2500 orders were returns leading to less revenue.
# 3.I think the only thing I was unclear on was if seaborn operated on its own or not but I figured out you need to use matplotlib to display seaborn graphs. 