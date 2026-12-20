# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Aman", "Riya", "Karan", "Neha", "Raj", "Pooja", "Amit",
             "Sita", "Rohit", "Anu", "Vikash", "Meena", "Rahul", "Priya",
             "Deepak", "Kavya", "Manish", "Isha", "Sahil", "Tina"],
    "Python": [85, 78, 92, 66, 73, 88, 55, 91, 69, 82, 74, 95, 61, 80, 87, 72, 90, 64, 77, 84],
    "Math": [80, 75, 89, 70, 68, 91, 58, 86, 72, 79, 76, 93, 65, 82, 85, 74, 88, 67, 73, 81],
    "AI": [88, 82, 94, 72, 75, 90, 60, 93, 71, 85, 78, 96, 66, 84, 89, 76, 91, 69, 80, 86],
    "English": [76, 81, 85, 74, 70, 88, 62, 90, 73, 83, 77, 92, 68, 86, 80, 75, 89, 71, 79, 84],
    "DSA": [90, 79, 91, 68, 74, 87, 57, 94, 70, 84, 75, 95, 63, 83, 88, 73, 92, 66, 78, 85]
}

df = pd.DataFrame(data)
subjects = ["Python", "Math", "AI", "English", "DSA"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)

print("--- STUDENT PERFORMANCE ---")
print(df)
averages = df[subjects].mean()
print("\nSubject averages:")
print(averages)

plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, averages)
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

grade_counts = df["Grade"].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=[0.08] + [0] * (len(grade_counts) - 1))
plt.title("Grade Distribution")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nSaved: subject_averages.png, grade_distribution.png, percentage_histogram.png")
