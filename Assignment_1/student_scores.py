import requests
import matplotlib.pyplot as plt

url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

response = requests.get(url, timeout=30)
response.raise_for_status()

students = response.json()

print("Total student records:", len(students))
print("\nFirst student record:")
print(students[0])
# Extract mathematics scores
math_scores = [student["math_score"] for student in students]

# Calculate average
average_score = sum(math_scores) / len(math_scores)

print("\nTotal Students:", len(students))
print("Average Mathematics Score:", round(average_score, 2))
# Select the first 20 students for a readable chart
selected_students = students[:20]

names = [
    student["first_name"] + " " + student["last_name"]
    for student in selected_students
]

scores = [student["math_score"] for student in selected_students]

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(names, scores)

plt.xlabel("Student Names")
plt.ylabel("Mathematics Scores")
plt.title("Student Mathematics Test Scores")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save chart
plt.savefig("student_scores_bar_chart.png", dpi=300)

plt.show()