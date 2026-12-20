# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 4
# Question No: 1

import re
from collections import Counter
from datetime import datetime

# Step 1: Read server.log file
with open("server.log", "r") as file:
    lines = file.readlines()

# Step 2: Count lines, words and characters
total_lines = len(lines)
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

all_words = []

# Step 3: Process each log line
for line in lines:
    total_words += len(line.split())
    total_characters += len(line)

    parts = line.split(maxsplit=2)

    if len(parts) == 3:
        severity = parts[2].split()[0]

        if severity in severity_count:
            severity_count[severity] += 1

        message = parts[2][len(severity):]
        words = re.findall(r'\b[a-zA-Z]+\b', message)
        all_words.extend(words)

# Step 4: Find top 5 frequent words
word_count = Counter(word.lower() for word in all_words)
top_words = word_count.most_common(5)

# Step 5: Display results
print("SERVER LOG ANALYSIS")
print("-------------------")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)

print("\nSeverity Count:")
for level, count in severity_count.items():
    print(level, ":", count)

print("\nTop 5 Frequent Words:")
for word, count in top_words:
    print(word, ":", count)

# Step 6: Write report.txt
with open("report.txt", "w") as report:
    report.write("SERVER LOG ANALYSIS REPORT\n")
    report.write("==========================\n\n")

    report.write(f"Total Lines: {total_lines}\n")
    report.write(f"Total Words: {total_words}\n")
    report.write(f"Total Characters: {total_characters}\n\n")

    report.write("Severity Summary:\n")
    for level, count in severity_count.items():
        report.write(f"{level}: {count}\n")

    report.write("\nTop 5 Frequent Words:\n")
    for word, count in top_words:
        report.write(f"{word}: {count}\n")

    report.write("\nReport generated successfully.\n")

# Step 7: Append timestamp to audit.txt
with open("audit.txt", "a") as audit:
    audit.write(
        "Program executed at: "
        + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        + "\n"
    )

print("\nReport saved successfully!")
print("Audit log updated successfully!")
