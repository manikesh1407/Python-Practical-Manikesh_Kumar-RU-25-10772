
# Name: Himanshi Sahu
# Roll No: RU-25-10772
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create Student Dataset
data = {
    "Name": [
        "Amit", "Riya", "Rahul", "Priya", "Ankit",
        "Neha", "Rohit", "Sneha", "Karan", "Pooja",
        "Vikas", "Simran", "Arjun", "Kavya", "Manish",
        "Anjali", "Deepak", "Nisha", "Varun", "Meena"
    ],

    "Python": [
        85, 92, 65, 78, 45, 95, 70, 88, 55, 60,
        82, 75, 90, 68, 50, 87, 72, 96, 62, 80
    ],

    "Java": [
        80, 88, 70, 75, 50, 92, 65, 85, 60, 55,
        78, 82, 95, 72, 48, 90, 68, 94, 64, 83
    ],

    "DBMS": [
        90, 85, 60, 80, 40, 96, 75, 90, 58, 65,
        88, 78, 92, 70, 55, 84, 73, 98, 67, 86
    ],

    "Maths": [
        75, 90, 55, 82, 48, 88, 68, 92, 50, 62,
        80, 76, 94, 65, 45, 85, 70, 91, 60, 79
    ],

    "English": [
        88, 95, 72, 85, 60, 98, 78, 90, 65, 70,
        84, 80, 96, 75, 58, 92, 76, 99, 68, 87
    ]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "DBMS", "Maths", "English"]

# Step 2: Calculate Subject Averages
subject_averages = df[subjects].mean()

print("===== SUBJECT AVERAGES =====")
print(subject_averages)

# Step 3: Calculate Total and Percentage
df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / 5

# Step 4: Assign Grades
def calculate_grade(percentage):

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\n===== STUDENT PERFORMANCE =====")
print(df)

# Step 5: Grade Distribution
grade_counts = (
    df["Grade"]
    .value_counts()
    .reindex(["A", "B", "C", "D", "F"], fill_value=0)
)

print("\n===== GRADE DISTRIBUTION =====")
print(grade_counts)

# Step 6: Grouped Bar Chart
x = np.arange(len(subjects))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(
    x - width / 2,
    subject_averages.values,
    width,
    label="Average Marks"
)

ax.bar(
    x + width / 2,
    [100] * len(subjects),
    width,
    label="Maximum Marks"
)

ax.set_xlabel("Subjects")
ax.set_ylabel("Marks")
ax.set_title("Subject Wise Average Marks")

ax.set_xticks(x)
ax.set_xticklabels(subjects)

for container in ax.containers:
    ax.bar_label(container, fmt="%.1f", padding=3)

ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("subject_bar_chart.png", dpi=300)
plt.show()

# Step 7: Pie Chart
fig, ax = plt.subplots(figsize=(8, 8))

explode = [
    0.1 if grade_counts.idxmax() == grade else 0
    for grade in grade_counts.index
]

ax.pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

ax.set_title("Student Grade Distribution")
ax.legend(title="Grades")

plt.savefig("grade_pie_chart.png", dpi=300)
plt.show()

# Step 8: Histogram
fig, ax = plt.subplots(figsize=(10, 6))

ax.hist(
    df["Percentage"],
    bins=8,
    edgecolor="black",
    label="Student Percentages"
)

ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.set_title("Distribution of Student Percentages")

ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Step 9: Display Final Report
print("\n===== FINAL REPORT =====")

print("Total Students:", len(df))
print("Class Average:", round(df["Percentage"].mean(), 2), "%")

print("\nTopper:")
print(df.loc[df["Percentage"].idxmax()])

print("\nAll Charts Saved Successfully!")
