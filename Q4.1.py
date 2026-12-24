# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 4
# Question Number: 4.1

from datetime import datetime
from collections import Counter
import re

# Step 1: Generate server.log file
log_data = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login successful",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Server response normal",
    "2026-12-01 09:25:00 INFO User logout successful",
    "2026-12-01 09:30:00 WARNING CPU usage is high",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Backup completed successfully",
    "2026-12-01 09:45:00 INFO New user registered",
    "2026-12-01 09:50:00 WARNING Disk space is low",
    "2026-12-01 09:55:00 ERROR Network connection failed",
    "2026-12-01 10:00:00 INFO Server running normally",
    "2026-12-01 10:05:00 INFO Data saved successfully",
    "2026-12-01 10:10:00 WARNING Slow response detected",
    "2026-12-01 10:15:00 ERROR Authentication failed",
    "2026-12-01 10:20:00 INFO Update completed",
    "2026-12-01 10:25:00 INFO User login successful",
    "2026-12-01 10:30:00 WARNING Memory usage is high",
    "2026-12-01 10:35:00 ERROR Server timeout occurred"
]

with open("server.log", "w") as file:
    file.write("\n".join(log_data))

# Step 2: Read and analyze log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# Step 3: Count severity levels
severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity_count:
        if f" {level} " in line:
            severity_count[level] += 1

# Step 4: Find top 5 frequent words
words = re.findall(r"\b[a-zA-Z]+\b", content.lower())
word_frequency = Counter(words)
top_words = word_frequency.most_common(5)

# Step 5: Generate report.txt
with open("report.txt", "w") as report:
    report.write("===== SERVER LOG ANALYSIS REPORT =====\n")
    report.write(f"Total Lines: {total_lines}\n")
    report.write(f"Total Words: {total_words}\n")
    report.write(f"Total Characters: {total_characters}\n")

    report.write("\nSeverity Count:\n")
    for level, count in severity_count.items():
        report.write(f"{level}: {count}\n")

    report.write("\nTop 5 Frequent Words:\n")
    for word, count in top_words:
        report.write(f"{word}: {count}\n")

# Step 6: Append execution time to audit.txt
with open("audit.txt", "a") as audit:
    audit.write(
        "Program executed at: "
        + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        + "\n"
    )

# Step 7: Display report
with open("report.txt", "r") as report:
    print(report.read())

print("Files generated successfully.")