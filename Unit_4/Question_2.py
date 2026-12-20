# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 4
# Question No: 2

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean
from html import escape

# Step 1: Read CSV file
records = []

with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["Score"] = float(row["Score"])
        records.append(row)

# Step 2: Calculate summary statistics
scores = [row["Score"] for row in records]

print("STUDENT DATA ANALYSIS")
print("---------------------")
print("Total Records:", len(records))
print("Mean Score:", round(mean(scores), 2))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# Step 3: Count and calculate statistics per branch
groups = defaultdict(list)

for row in records:
    groups[row["Branch"]].append(row["Score"])

print("\nBRANCH-WISE SUMMARY")

summary = {}

for branch, marks in groups.items():
    summary[branch] = {
        "count": len(marks),
        "mean": round(mean(marks), 2),
        "min": min(marks),
        "max": max(marks)
    }

    print("\nBranch:", branch)
    print("Count:", len(marks))
    print("Mean:", round(mean(marks), 2))
    print("Minimum:", min(marks))
    print("Maximum:", max(marks))

# Step 4: Filter records with score >= 70
cleaned_records = [
    row for row in records if row["Score"] >= 70
]

print("\nFiltered Records (Score >= 70):")
for row in cleaned_records:
    print(row)

# Step 5: Export to JSON
json_data = {
    "summary": summary,
    "students": cleaned_records
}

with open("students.json", "w") as file:
    json.dump(json_data, file, indent=4)

# Step 6: Export to XML
root = ET.Element("StudentReport")

summary_element = ET.SubElement(root, "Summary")

for branch, values in summary.items():
    branch_element = ET.SubElement(
        summary_element, "Branch", name=branch
    )

    for key, value in values.items():
        ET.SubElement(branch_element, key).text = str(value)

students_element = ET.SubElement(root, "Students")

for row in cleaned_records:
    student = ET.SubElement(students_element, "Student")

    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")

tree.write("students.xml", encoding="utf-8",
           xml_declaration=True)

# Step 7: Generate styled HTML report
html_content = """
<!DOCTYPE html>
<html>
<head>
<title>Student Performance Report</title>
<style>
body {
    font-family: Arial, sans-serif;
    background-color: #f2f5fa;
    padding: 25px;
}
h1, h2 {
    color: #243b64;
    text-align: center;
}
table {
    width: 90%;
    margin: 20px auto;
    border-collapse: collapse;
    background-color: white;
}
th {
    background-color: #294c80;
    color: white;
}
td, th {
    border: 1px solid #ccc;
    padding: 12px;
    text-align: center;
}
tr:nth-child(even) {
    background-color: #e8eef7;
}
.pass {
    color: green;
    font-weight: bold;
}
</style>
</head>
<body>

<h1>Student Performance Report</h1>

<h2>Summary Statistics</h2>
<table>
<tr>
<th>Branch</th>
<th>Count</th>
<th>Mean</th>
<th>Minimum</th>
<th>Maximum</th>
</tr>
"""

for branch, values in summary.items():
    html_content += f"""
<tr>
<td>{escape(branch)}</td>
<td>{values['count']}</td>
<td>{values['mean']}</td>
<td>{values['min']}</td>
<td>{values['max']}</td>
</tr>
"""

html_content += """
</table>
<h2>Filtered Student Records (Score >= 70)</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for row in cleaned_records:
    html_content += f"""
<tr>
<td>{escape(row['ID'])}</td>
<td>{escape(row['Name'])}</td>
<td>{escape(row['Branch'])}</td>
<td>{row['Score']}</td>
<td class="pass">{escape(row['Status'])}</td>
</tr>
"""

html_content += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html_content)

# Step 8: Display completion message
print("\nFiles generated successfully!")
print("1. students.json")
print("2. students.xml")
print("3. students.html")
