import pandas as pd
import matplotlib.pyplot as plt
from google.colab import files
# Upload CSV file
uploaded = files.upload()
# Read dataset
df = pd.read_csv(&quot;experiment_9_retail_sales.csv&quot;)
# Convert Date column
df[&quot;Date&quot;] = pd.to_datetime(df[&quot;Date&quot;])
# Calculate revenue
df[&quot;Revenue&quot;] = df[&quot;Units_Sold&quot;] * df[&quot;Unit_Price&quot;]
print(&quot;----- RETAIL SALES DATASET -----&quot;)
print(df.head())
# Total sales analysis
print(&quot;\nTotal Units Sold:&quot;, df[&quot;Units_Sold&quot;].sum())

Code/Subject: AD/AM/IT/CB/CZ/CS6102 – EXPLORATION IN ARTIFICIAL INTELLIGENCE

28 | Page
print(&quot;Total Revenue: Rs.&quot;,
df[&quot;Revenue&quot;].sum())
# Monthly revenue analysis
monthly_sales = df.groupby(
df[&quot;Date&quot;].dt.to_period(&quot;M&quot;))[&quot;Revenue&quot;].sum()
print(&quot;\n----- MONTHLY REVENUE -----&quot;)
print(monthly_sales)
# Category-wise revenue
category_sales = df.groupby(
&quot;Category&quot;)[&quot;Revenue&quot;].sum()
print(&quot;\n----- CATEGORY-WISE REVENUE -----&quot;)
print(category_sales)
# Region-wise revenue
region_sales = df.groupby(
&quot;Region&quot;)[&quot;Revenue&quot;].sum()
print(&quot;\n----- REGION-WISE REVENUE -----&quot;)
print(region_sales)
# Visualization 1: Monthly Revenue Line Chart
plt.figure(figsize=(9, 5))
monthly_sales.index = monthly_sales.index.astype(str)
plt.plot(
monthly_sales.index,
monthly_sales.values,
marker=&quot;o&quot;,
linewidth=2,
label=&quot;Monthly Revenue&quot;)
plt.title(&quot;Monthly Retail Revenue&quot;)
plt.xlabel(&quot;Month&quot;)
plt.ylabel(&quot;Revenue (Rs.)&quot;)
plt.legend()
plt.grid(True, linestyle=&quot;--&quot;, alpha=0.5)
plt.tight_layout()
plt.show()
# Visualization 2: Category-wise Bar Chart
plt.figure(figsize=(8, 5))
category_sales.plot(
kind=&quot;bar&quot;,
color=&quot;lightgreen&quot;,
edgecolor=&quot;black&quot;)
plt.title(&quot;Category-wise Revenue Comparison&quot;)
plt.xlabel(&quot;Product Category&quot;)
plt.ylabel(&quot;Revenue (Rs.)&quot;)
plt.xticks(rotation=0)
plt.grid(axis=&quot;y&quot;, linestyle=&quot;--&quot;, alpha=0.5)
plt.tight_layout()
plt.show()
# Visualization 3: Region-wise Pie Chart
plt.figure(figsize=(7, 7))
plt.pie(
region_sales,
labels=region_sales.index,
autopct=&quot;%1.1f%%&quot;,
startangle=90)
plt.title(&quot;Region-wise Revenue Distribution&quot;)

Code/Subject: AD/AM/IT/CB/CZ/CS6102 – EXPLORATION IN ARTIFICIAL INTELLIGENCE

29 | Page
plt.tight_layout()
plt.show()
# Visualization 4: Units Sold vs Revenue
plt.figure(figsize=(8, 5))
plt.scatter(
df[&quot;Units_Sold&quot;],
df[&quot;Revenue&quot;],
color=&quot;red&quot;,
marker=&quot;o&quot;)
plt.title(&quot;Units Sold vs Revenue&quot;)
plt.xlabel(&quot;Units Sold&quot;)
plt.ylabel(&quot;Revenue (Rs.)&quot;)
plt.grid(True, linestyle=&quot;--&quot;, alpha=0.5)
plt.tight_layout()
plt.show()
print(&quot;\nData Visualization Completed Successfully!&quot;)
