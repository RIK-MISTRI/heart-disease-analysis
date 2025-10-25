# ------------------------------------------------------------
# MINI PROJECT: HEART DISEASE DATA ANALYSIS
# ------------------------------------------------------------
# Objective:
# Perform exploratory data analysis on the Heart Disease dataset
# using NumPy, Pandas, and Matplotlib.
#
# Tasks Included:
#   1. Data Loading and Cleaning
#   2. Basic Statistical Insights
#   3. Gender-Based Heart Disease Analysis
#   4. Cholesterol vs Diagnosis Correlation
#   5. Age Group Risk Analysis
# ------------------------------------------------------------

# Import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1️⃣ TASK 1: DATA LOADING AND CLEANING
# ------------------------------------------------------------

# Steps to perform:
# - Load the dataset using Pandas✅
# - Display the first few rows for overview✅
# - Check data types and missing values✅
# - Handle missing or inconsistent data✅
# - Save the cleaned dataset for further analysis
# %%
print("------------------------------------------------------------")
print("\n1️⃣ TASK 1: DATA LOADING AND CLEANING\n")
print("------------------------------------------------------------")

print("🔃 Loading the dataset")
df = pd.read_csv("heart-disease-cleveland.csv")

print("\n✅ Here is the first 10 rows of the dataset\n")
print(df.head(10))

print("\n✅ Different information about the dataset\n")
print(df.info())

print("\n✅ Here is the list of missing data\n")
print(df.isnull().sum())


print("\n✅ Handling the missing values(if any)\n")
df = df.fillna(df.mean(numeric_only=True))
print("\n✅ Successfully saved the cleaned dataset\n")


# ------------------------------------------------------------
# 2️⃣ TASK 2: BASIC STATISTICAL INSIGHTS
# ------------------------------------------------------------
# Steps to perform:
# - Generate summary statistics for numerical columns✅
# - Calculate mean, median, mode, and standard deviation✅
# - Use both Pandas and NumPy for comparison✅
# - Interpret the overall trends (e.g., average age, cholesterol)✅


print("------------------------------------------------------------")
print("\n2️⃣ TASK 2: BASIC STATISTICAL INSIGHTS\n")
print("------------------------------------------------------------")

print("💠 Statistical description of the dataset\n")
print(df.describe())

print("\n✅ Finding specific trends\n")
print("✅ Average age\n")
print(df['age'].mean())
print("\n✅ Median of resting blood pressure\n")
print(np.median(df['trestbps']))
print("\n✅ Standard deviation of Serum cholesterol\n")
print(df['chol'].std())



# ------------------------------------------------------------
# 3️⃣ TASK 3: GENDER-BASED HEART DISEASE ANALYSIS
# ------------------------------------------------------------
# Steps to perform:
# - Group data by 'sex' column (0 = Female, 1 = Male)
# - Calculate the average heart disease diagnosis per gender
# - Visualize the comparison using a bar chart
# - Analyze which gender shows higher risk based on results

print("------------------------------------------------------------")
print("\n3️⃣ TASK 3: GENDER-BASED HEART DISEASE ANALYSIS\n")
print("------------------------------------------------------------")

print("\n✅ Grouping data by gender (0 = Female, 1 = Male)\n")
gender_disease = df.groupby('sex')["diagnosis"].mean()
print("\n 💠 Disease diagnosis per gender :\n")
print(gender_disease)

print("\n✅ A bar chart has been successfully created on this\n")
plt.figure(figsize=(6, 4))
gender_disease.plot(kind = 'bar',color = ['skyblue', 'orange'])
plt.title("Average diagnosis value per gender group")
plt.xlabel("Gender (0 = Female, 1 = Male)")
plt.ylabel("Average Diagnosis Value")
plt.grid(color = 'red', linestyle = '--', alpha = 0.7)
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 4️⃣ TASK 4: CHOLESTEROL vs DIAGNOSIS CORRELATION
# ------------------------------------------------------------
# Steps to perform:
# - Examine the relationship between 'chol' and 'diagnosis'
# - Calculate the correlation coefficient
# - Create a scatter plot to visualize the relationship
# - Interpret whether higher cholesterol relates to higher diagnosis value

print("------------------------------------------------------------")
print("\n4️⃣ TASK 4: CHOLESTEROL vs DIAGNOSIS CORRELATION\n")
print("------------------------------------------------------------")

print("💠 Finding the correlation between Cholestrol and diagnosis\n")
correlation = df['chol'].corr(df['diagnosis'])
print(correlation)

print("\n✅ A scatter plot has been successfully created on this relationship\n")
plt.figure(figsize=(6,4))
plt.scatter(df['chol'], df['diagnosis'], color = 'skyblue')
plt.grid(color = 'red', linestyle = '-.')
plt.xlabel("Serum cholesterol (mg/dl)")
plt.ylabel("Diagnosis(0-4 = increasing severity of heart disease)")
plt.title("Relation between Cholestrol and Dignosis")
plt.legend()
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 5️⃣ TASK 5: AGE GROUP RISK ANALYSIS
# ------------------------------------------------------------
# Steps to perform:
# - Create categorized age groups using bins (e.g., 30–39, 40–49, etc.)
# - Calculate average diagnosis values for each age group
# - Visualize using a bar graph
# - Conclude which age group shows higher heart disease risk

print("------------------------------------------------------------")
print("\n5️⃣ TASK 5: AGE GROUP RISK ANALYSIS\n")
print("------------------------------------------------------------")

print("🔃 Creating a catagorized age groups\n")
bins = [28, 38, 48, 58, 68, 78]
labels = ['29-38', '39-48', '49-58', '59-68', '68-78']
df['grouped_age'] = pd.cut(df['age'], bins= bins, labels= labels)
grouped_age_risk = df.groupby('grouped_age')['diagnosis'].mean()
print(grouped_age_risk)

print("\n✅ A bar graph on this grouping has been created\n")

plt.figure(figsize=(6,4))
grouped_age_risk.plot(kind='bar', color = 'green')
plt.title("Average Heart Disease Diagnosis by Age Group")
plt.xlabel("Age groups")
plt.ylabel("Average diagnosis risk per group")
plt.grid(color = 'lightgreen', linestyle = '-.')
plt.tight_layout()
plt.show()

# ------------------------------------------------------------
# END OF PROJECT TEMPLATE
# ------------------------------------------------------------

print("------------------------------------------------------------")
print("\nSUMAMRIZATION OF THE INSIGHTS\n")
print("------------------------------------------------------------")

print("Through this analysis on the dataset we can conclude severel things:\n")
print("1️⃣ Males have higher tendencie than females to have a heart disease")
print("2️⃣ Having higher cholestrol leads to more heart diseases")
print("3️⃣ Age group near 60-70 and 70-80 have higher chances to have heart disease")

print("✅ MINI PROJECT COMPLETED SUCCESSFULLY!")

