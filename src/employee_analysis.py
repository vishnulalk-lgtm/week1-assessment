#!/usr/bin/env python
# coding: utf-8

# In[10]:


pip install notebook ipykernel pandas numpy matplotlib nbconvert


# # Employee Data Analysis
# 
# ## 1. Introduction
# This notebook analyses employee data.
# 
# ## 2. Load Dataset
# Read employee CSV using Pandas.
# 
# ## 3. Data Analysis
# Calculate department-wise salary statistics.
# 
# ## 4. Findings
# Summarise the analysis results.

# In[11]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully")


# In[12]:


df = pd.read_csv("../data/employees.csv")

print(df.head())
print("Total employees:", len(df))


# In[13]:


print("Dataset Information:")
df.info()

print("\nSalary Description:")
print(df["salary"].describe())

print("\nDepartment-wise Analysis:")
print(
    df.groupby("department")["salary"]
    .agg(["count", "mean", "max"])
)


# In[14]:


chennai = df[df["city"] == "Chennai"]

print("Chennai Employees:")
print(chennai[["name", "department", "salary"]])


# In[15]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')


# In[ ]:




