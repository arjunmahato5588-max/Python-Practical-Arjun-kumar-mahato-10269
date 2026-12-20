# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 4
# Question: 4.1

from datetime import datetime
from collections import Counter

sample_logs = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:01:00 INFO User login completed",
    "2026-12-20 09:02:00 WARNING High memory usage",
    "2026-12-20 09:03:00 ERROR Database connection failed",
    "2026-12-20 09:04:00 INFO Request received",
    "2026-12-20 09:05:00 INFO Request completed",
    "2026-12-20 09:06:00 WARNING Slow response detected",
    "2026-12-20 09:07:00 INFO User logout completed",
    "2026-12-20 09:08:00 ERROR File not found",
    "2026-12-20 09:09:00 INFO Backup started",
    "2026-12-20 09:10:00 INFO Backup completed",
    "2026-12-20 09:11:00 WARNING Disk space low",
    "2026-12-20 09:12:00 INFO New user registered",
    "2026-12-20 09:13:00 INFO Request received",
    "2026-12-20 09:14:00 ERROR Network unavailable",
    "2026-12-20 09:15:00 INFO Server health checked",
    "2026-12-20 09:16:00 WARNING CPU usage high",
    "2026-12-20 09:17:00 INFO Request completed",
    "2026-12-20 09:18:00 INFO Session closed",
    "2026-12-20 09:19:00 ERROR Authentication failed"
]

with open("server.log", "w") as file:
    file.write("\n".join(sample_logs) + "\n")

with open("server.log", "r") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []
for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1
    all_words.extend(word.strip(".,:") for word in line.lower().split())

top_words = Counter(all_words).most_common(5)
total_words = len(all_words)
total_chars = sum(len(line) for line in lines)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "Total lines: " + str(len(lines)),
    "Total words: " + str(total_words),
    "Total characters: " + str(total_chars),
    "INFO: " + str(severity["INFO"]),
    "WARNING: " + str(severity["WARNING"]),
    "ERROR: " + str(severity["ERROR"]),
    "Top 5 frequent words: " + str(top_words)
]

with open("report.txt", "w") as file:
    file.write("\n".join(report))

with open("audit.txt", "a") as file:
    file.write("Report generated: " + datetime.now().isoformat() + "\n")

print("\n".join(report))
print("Files created: server.log, report.txt, audit.txt")
