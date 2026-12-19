# Question 2 (Multi-Chart Student Performance Report - Pandas + Matplotlib: Bar, Pie & Histogram Charts)
# Using a Pandas DataFrame of 20+ students across 5 subjects, compute subject averages, total scores, and grade categories (A/B/C/D/F). Generate and save three styled Matplotlib charts: (a) a grouped/colored Bar Chart comparing average marks per subject with value labels, (b) a Pie Chart displaying percentage grade distribution with exploded top slice, and (c) a Histogram showing the distribution of overall percentages. Include legends, grids, titles, and save each as a high-DPI .png.


# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

# Student Data
data = {
    "Name": [
        "Aarohi", "Rahul", "Priya", "Aman", "Riya",
        "Karan", "Neha", "Rohan", "Anjali", "Vikas",
        "Pooja", "Arjun", "Sneha", "Ravi", "Simran",
        "Aditya", "Kavya", "Mohit", "Isha", "Varun"
    ],

    "Python": [90, 75, 85, 60, 95, 70, 80, 55, 88, 65,
               92, 78, 84, 72, 96, 68, 89, 76, 91, 82],

    "Java": [85, 80, 90, 55, 88, 75, 82, 60, 92, 70,
             95, 78, 86, 74, 90, 65, 84, 79, 93, 81],

    "Maths": [95, 70, 88, 65, 90, 80, 85, 50, 94, 72,
              89, 76, 92, 68, 96, 74, 87, 82, 91, 79],

    "DBMS": [88, 85, 92, 60, 86, 78, 90, 55, 89, 75,
             94, 82, 87, 70, 91, 68, 85, 80, 95, 77],

    "AI": [92, 78, 86, 58, 94, 72, 88, 62, 90, 68,
           96, 80, 89, 75, 93, 70, 91, 83, 87, 84]
}

# Create DataFrame
df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "DBMS", "AI"]

# Calculate Total and Percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Grade Calculation
def calculate_grade(per):
    if per >= 90:
        return "A"
    elif per >= 80:
        return "B"
    elif per >= 70:
        return "C"
    elif per >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Display Student Data
print("\n===== STUDENT PERFORMANCE =====")
print(df)

# Subject Averages
averages = df[subjects].mean()

print("\n===== SUBJECT AVERAGES =====")
print(averages)

# Total and Grade Summary
print("\n===== GRADE DISTRIBUTION =====")
print(df["Grade"].value_counts())

print("\nClass Average:", df["Percentage"].mean())
print("Highest Percentage:", df["Percentage"].max())
print("Lowest Percentage:", df["Percentage"].min())

# Chart 1: Bar Chart
plt.figure(figsize=(9, 6))

bars = plt.bar(
    subjects,
    averages,
    label="Average Marks"
)

# Value Labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.2f}",
        ha="center"
    )

plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
plt.figure(figsize=(8, 7))

grade_counts = df["Grade"].value_counts().sort_index()

explode = [0.1 if grade_counts[grade] == grade_counts.max()
           else 0 for grade in grade_counts.index]

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Grade Distribution")
plt.legend(grade_counts.index, title="Grades")

plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    edgecolor="black",
    label="Student Percentage"
)

plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("histogram.png", dpi=300)
plt.show()

# Final Output
print("\n===== CHARTS SAVED SUCCESSFULLY =====")
print("1. bar_chart.png")
print("2. pie_chart.png")
print("3. histogram.png")

print("\nAnalysis Completed Successfully!")
