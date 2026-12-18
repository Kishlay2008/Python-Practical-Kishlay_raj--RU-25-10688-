# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 4, Q : 4.1

from collections import Counter
from datetime import datetime

# 1. Create server.log using write mode
with open("server.log", "w") as file:
    for i in range(20):
        level = ["INFO", "WARNING", "ERROR"][i % 3]
        message = input(f"Enter message {i+1}: ")

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} {level} {message}\n")

print("\nLog file created successfully!")

# 2. Read and Parse File
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()

total_lines = len(lines)
total_words = len(words)
total_characters = len(content)

# 3. Count Severity Levels
info = warning = error = 0

for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

# 4. Top Five Frequent Words
word_list = []

for word in words:
    word = word.lower().strip(".,:!?")
    if word not in ["info", "warning", "error"]:
        word_list.append(word)

top_words = Counter(word_list).most_common(5)

# 5. Write Report
with open("report.txt", "w") as file:
    file.write("===== SERVER LOG REPORT =====\n")
    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_characters}\n")

    file.write("\nSeverity Count:\n")
    file.write(f"INFO: {info}\n")
    file.write(f"WARNING: {warning}\n")
    file.write(f"ERROR: {error}\n")

    file.write("\nTop Five Words:\n")
    for word, count in top_words:
        file.write(f"{word}: {count}\n")

print("Report generated successfully!")

# 6. Append Audit Log
with open("audit.txt", "a") as file:
    file.write(
        "Execution Time: " +
        datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n"
    )

print("Audit log updated!")
print("All tasks completed successfully.")
