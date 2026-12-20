# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 4
# Question No: 4

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create student dataset
data = {
    "Student": [
        "Rahul", "Priya", "Amit", "Sneha", "Kiran",
        "Anjali", "Rohit", "Neha", "Arjun", "Pooja",
        "Simran", "Vikas", "Riya", "Mohit", "Kavya",
        "Aditya", "Isha", "Varun", "Meera", "Nitin",
        "Sakshi", "Deepak", "Tanya", "Manish", "Rohan"
    ],

    "Python": [
        85, 92, 78, 88, 75, 95, 68, 82, 90, 87,
        72, 80, 91, 76, 89, 84, 93, 70, 86, 79,
        94, 73, 88, 81, 90
    ],

    "Java": [
        80, 95, 75, 90, 78, 92, 65, 85, 88, 84,
        70, 82, 94, 77, 86, 89, 91, 72, 83, 80,
        96, 75, 87, 79, 92
    ],

    "Maths": [
        78, 90, 82, 85, 72, 98, 70, 88, 91, 80,
        74, 85, 93, 79, 90, 86, 95, 68, 84, 77,
        92, 76, 89, 83, 94
    ],

    "DBMS": [
        88, 94, 76, 89, 80, 96, 72, 84, 90, 86,
        75, 83, 92, 78, 88, 85, 97, 71, 87, 82,
        95, 74, 90, 80, 93
    ],

    "Statistics": [
        82, 89, 80, 92, 76, 94, 69, 86, 87, 83,
        73, 88, 90, 75, 91, 82, 96, 70, 85, 78,
        93, 77, 88, 84, 95
    ]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "DBMS", "Statistics"]

# Step 2: Calculate subject averages
subject_averages = df[subjects].mean()

# Step 3: Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Step 4: Assign grades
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

print("STUDENT PERFORMANCE DATA")
print(df.to_string(index=False))

print("\nSUBJECT AVERAGES")
print(subject_averages.round(2))

print("\nGRADE DISTRIBUTION")
print(df["Grade"].value_counts())

# Step 5: Grouped Bar Chart
plt.figure(figsize=(10, 6))

colors = ["skyblue", "orange", "green", "purple", "pink"]

bars = plt.bar(
    subject_averages.index,
    subject_averages.values,
    color=colors,
    label="Average Marks"
)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        f"{height:.2f}",
        ha="center"
    )

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("subject_average.png", dpi=300)
plt.show()

# Step 6: Pie Chart - Grade Distribution
grade_order = ["A", "B", "C", "D", "F"]

grade_counts = (
    df["Grade"]
    .value_counts()
    .reindex(grade_order, fill_value=0)
)

explode = [0.1, 0, 0, 0, 0]

plt.figure(figsize=(8, 7))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(
    grade_counts.index,
    title="Grades",
    loc="best"
)
plt.tight_layout()

plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# Step 7: Histogram - Overall Percentages
plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="skyblue",
    edgecolor="black",
    label="Student Percentages"
)

plt.title("Distribution of Overall Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Step 8: Save student results
df.to_csv("student_results.csv", index=False)

print("\nAll charts and student results saved successfully!")
print("1. subject_average.png")
print("2. grade_distribution.png")
print("3. percentage_histogram.png")
print("4. student_results.csv")
