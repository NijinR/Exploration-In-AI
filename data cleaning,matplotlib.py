# Experiment 8: Data Cleaning and EDA
# Using Pandas and Matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from google.colab import files
# Upload CSV file
uploaded = files.upload()
df = pd.read_csv(&quot;experiment_8_student_performance.csv&quot;)
print(&quot;----- ORIGINAL DATASET -----&quot;)
print(df.head())
print(&quot;\nDataset Shape:&quot;, df.shape)
print(&quot;\n----- MISSING VALUES -----&quot;)
print(df.isnull().sum())
print(&quot;\nDuplicate Records:&quot;, df.duplicated().sum())
# Handle missing numerical values
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
df[col] = df[col].fillna(df[col].median())

Code/Subject: AD/AM/IT/CB/CZ/CS6102 – EXPLORATION IN ARTIFICIAL INTELLIGENCE

21 | Page
# Handle missing categorical values
cat_cols = df.select_dtypes(include=&quot;object&quot;).columns
for col in cat_cols:
df[col] = df[col].fillna(df[col].mode()[0])
# Remove duplicate records
df.drop_duplicates(inplace=True)
# Calculate average score
df[&quot;Average_Score&quot;] = df[
[&quot;Assignment_Score&quot;, &quot;Exam_Score&quot;]
].mean(axis=1)
# Classify student performance
df[&quot;Performance&quot;] = pd.cut(
df[&quot;Average_Score&quot;],
bins=[-1, 50, 70, 85, 100],
labels=[
&quot;Needs Improvement&quot;,
&quot;Average&quot;,
&quot;Good&quot;,
&quot;Excellent&quot;
]
)
print(&quot;\n----- CLEANED DATASET -----&quot;)
print(df.head(10))
print(&quot;\nCleaned Dataset Shape:&quot;, df.shape)
# Statistical analysis
print(&quot;\n----- STATISTICAL SUMMARY -----&quot;)
print(df.describe().round(2))
# Department-wise analysis
dept_analysis = df.groupby(
&quot;Department&quot;
)[&quot;Exam_Score&quot;].mean()
print(&quot;\n----- DEPARTMENT-WISE AVERAGE -----&quot;)
print(dept_analysis.round(2))
# Performance distribution
print(&quot;\n----- PERFORMANCE DISTRIBUTION -----&quot;)
print(df[&quot;Performance&quot;].value_counts())
# Visualization 1: Department-wise average score
plt.figure(figsize=(8, 5))
dept_analysis.plot(
kind=&quot;bar&quot;,
color=&quot;skyblue&quot;,
edgecolor=&quot;black&quot;
)
plt.title(&quot;Department-wise Average Exam Score&quot;)
plt.xlabel(&quot;Department&quot;)
plt.ylabel(&quot;Average Exam Score&quot;)
plt.xticks(rotation=0)
plt.grid(axis=&quot;y&quot;, linestyle=&quot;--&quot;, alpha=0.5)
plt.tight_layout()
plt.show()

Code/Subject: AD/AM/IT/CB/CZ/CS6102 – EXPLORATION IN ARTIFICIAL INTELLIGENCE

22 | Page
# Visualization 2: Student performance distribution
plt.figure(figsize=(8, 5))
df[&quot;Performance&quot;].value_counts().plot(
kind=&quot;bar&quot;,
color=&quot;orange&quot;,
edgecolor=&quot;black&quot;
)
plt.title(&quot;Student Performance Distribution&quot;)
plt.xlabel(&quot;Performance Category&quot;)
plt.ylabel(&quot;Number of Students&quot;)
plt.xticks(rotation=15)
plt.grid(axis=&quot;y&quot;, linestyle=&quot;--&quot;, alpha=0.5)
plt.tight_layout()
plt.show()
print(&quot;\nData Cleaning and EDA Completed Successfully!&quot;)
