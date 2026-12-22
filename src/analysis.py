#!/usr/bin/env python
# coding: utf-8

# In[29]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
os.makedirs("../reports/", exist_ok=True)
os.makedirs("../reports/", exist_ok=True)

# 4 students x 3 subjects - Maths, Science, English
marks = np.array([
    [75, 80, 85],  # Arun
    [60, 70, 65],  # Priya
    [90, 85, 95],  # Rahul
    [50, 55, 60],  # Divya
])

print("Shape:", marks.shape)  # (4, 3)
print("Student averages (axis=1):", marks.mean(axis=1))
print("Subject averages (axis=0):", marks.mean(axis=0))

# Add 5 grace marks by broadcasting
marks_grace = marks + 5
print("After +5 grace:\n", marks_grace)

# Weighted scores with np.dot - Maths 40%, Science 30%, English 30%
weights = np.array([0.4, 0.3, 0.3])
weighted = np.dot(marks, weights)
print("Weighted scores:", weighted)

# In[30]:


df = pd.read_csv("../data/employees.csv")
print(df.info())
print(df.describe())
print("loc - IT only:")
print(df.loc[df["department"] == "IT"])
print("iloc - first 3 rows:")
print(df.iloc[0:3])
print("Filtering salary > 50000:")
print(df[df["salary"] > 50000])

# In[31]:


# Make dirty copy - add 1 duplicate + 2 missing salaries
df_dirty = df.copy()
df_dirty = pd.concat([df_dirty, df_dirty.iloc[[0]]], ignore_index=True) # duplicate Arun
df_dirty.loc[1, "salary"] = None  # Priya missing
df_dirty.loc[3, "salary"] = None  # Divya missing
print("Dirty shape:", df_dirty.shape)
print(df_dirty.isnull().sum())

# Clean - 1. drop_duplicates, 2. median fill, 3. correct types
df_clean = df_dirty.drop_duplicates()
median_sal = df_clean["salary"].median()
df_clean["salary"] = df_clean["salary"].fillna(median_sal)
df_clean["salary"] = df_clean["salary"].astype(int)
df_clean["id"] = df_clean["id"].astype(int)
print("Clean shape:", df_clean.shape)
print(df_clean)
df = df_clean  # use clean df now

# In[32]:


# groupby agg
summary = df.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max")
)
print(summary)
# Expected: Sales 2 | HR 2 | IT 3 | Finance 1

# Load departments
dept = pd.read_csv("../data/departments.csv")
print(dept)

inner = pd.merge(df, dept, on="department", how="inner")
left = pd.merge(df, dept, on="department", how="left")
outer = pd.merge(df, dept, on="department", how="outer")
print("Inner shape:", inner.shape)
print("Left shape:", left.shape)
print("Outer shape:", outer.shape)

# Department with no employees
no_emp = outer[outer["name"].isnull()]["department"].unique()
print("Department with no employees:", no_emp)  # Marketing

# In[33]:


import os
os.makedirs("../reports/", exist_ok=True)

# 1. Bar - Avg Salary by Dept
avg = df.groupby("department")["salary"].mean()
plt.figure(figsize=(7,4))
plt.bar(avg.index, avg.values, color="#2E86C1", label="Avg Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary (Rs.)")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/bar_avg_salary.png")
plt.show()
# Insight: Finance has highest average salary.

# 2. Histogram - Salary Distribution
plt.figure(figsize=(7,4))
plt.hist(df["salary"], bins=4, color="#F39C12", edgecolor="white", label="Employees")
plt.title("Distribution of Salary")
plt.xlabel("Salary (Rs.)")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/hist_salary.png")
plt.show()
# Insight: Most employees earn between Rs. 30,000 to Rs. 60,000.

# 3. Scatter - ID vs Salary
plt.figure(figsize=(7,4))
plt.scatter(df["id"], df["salary"], color="#28B463", label="Employee")
plt.title("ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (Rs.)")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/scatter_id_salary.png")
plt.show()
# Insight: No strong relation between ID and Salary.

# 4. Line - Salary Trend Sorted
sorted_df = df.sort_values("salary")
plt.figure(figsize=(7,4))
plt.plot(sorted_df["name"], sorted_df["salary"], marker="o", color="#8E44AD", label="Salary")
plt.title("Salary Trend - Low to High")
plt.xlabel("Employee Name")
plt.ylabel("Salary (Rs.)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("../reports/line_salary_trend.png")
plt.show()
# Insight: Salary increases steadily from Arun to Karthik.

# In[34]:


   %timeit df.groupby("department")["salary"].mean()
