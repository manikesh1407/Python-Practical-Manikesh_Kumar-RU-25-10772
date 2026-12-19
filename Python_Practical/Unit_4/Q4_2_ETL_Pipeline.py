
# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

# Step 1: Create CSV file
students = [
    {"ID": 1, "Name": "Amit", "Branch": "CSE", "Score": 85, "Status": "Pass"},
    {"ID": 2, "Name": "Riya", "Branch": "IT", "Score": 92, "Status": "Pass"},
    {"ID": 3, "Name": "Rahul", "Branch": "CSE", "Score": 45, "Status": "Pass"},
    {"ID": 4, "Name": "Priya", "Branch": "ECE", "Score": 78, "Status": "Pass"},
    {"ID": 5, "Name": "Ankit", "Branch": "IT", "Score": 35, "Status": "Fail"},
    {"ID": 6, "Name": "Neha", "Branch": "CSE", "Score": 95, "Status": "Pass"},
    {"ID": 7, "Name": "Rohit", "Branch": "ECE", "Score": 65, "Status": "Pass"},
    {"ID": 8, "Name": "Sneha", "Branch": "IT", "Score": 88, "Status": "Pass"},
    {"ID": 9, "Name": "Karan", "Branch": "CSE", "Score": 55, "Status": "Pass"},
    {"ID": 10, "Name": "Pooja", "Branch": "ECE", "Score": 30, "Status": "Fail"}
]

with open("students.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["ID", "Name", "Branch", "Score", "Status"]
    )
    writer.writeheader()
    writer.writerows(students)

print("CSV file created successfully!")

# Step 2: Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        records.append(row)

# Step 3: Calculate statistics
scores = [student["Score"] for student in records]

print("\n===== SUMMARY STATISTICS =====")
print("Total Records:", len(records))
print("Mean Score:", round(mean(scores), 2))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# Group-wise statistics
groups = {}

for student in records:
    branch = student["Branch"]

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(student["Score"])

print("\n===== BRANCH WISE STATISTICS =====")

for branch, marks in groups.items():
    print("\nBranch:", branch)
    print("Count:", len(marks))
    print("Mean:", round(mean(marks), 2))
    print("Minimum:", min(marks))
    print("Maximum:", max(marks))

# Step 4: Filter records
threshold = 60

filtered_records = [
    student for student in records
    if student["Score"] >= threshold
]

print("\nFiltered Records (Score >= 60):")
for student in filtered_records:
    print(student)

# Step 5: Export JSON
with open("students.json", "w") as file:
    json.dump(filtered_records, file, indent=4)

print("\nJSON file created successfully!")

# Step 6: Export XML
root = ET.Element("Students")

for student in filtered_records:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        element = ET.SubElement(student_element, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

print("XML file created successfully!")

# Step 7: Export HTML
with open("students.html", "w") as file:

    file.write("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Report</title>
        <style>
            body {
                font-family: Arial;
                margin: 30px;
                background-color: #f4f4f4;
            }
            table {
                border-collapse: collapse;
                width: 100%;
                background: white;
            }
            th, td {
                border: 1px solid black;
                padding: 10px;
                text-align: center;
            }
            th {
                background-color: lightblue;
            }
        </style>
    </head>
    <body>
        <h2>Student Performance Report</h2>
        <table>
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Branch</th>
                <th>Score</th>
                <th>Status</th>
            </tr>
    """)

    for student in filtered_records:
        file.write("<tr>")

        for key in ["ID", "Name", "Branch", "Score", "Status"]:
            file.write("<td>" + str(student[key]) + "</td>")

        file.write("</tr>")

    file.write("""
        </table>
    </body>
    </html>
    """)

print("HTML report created successfully!")
print("\nETL Pipeline Completed Successfully!")
