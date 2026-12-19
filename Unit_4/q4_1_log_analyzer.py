# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Request served in 120ms", "Cache refreshed successfully",
             "Backup completed successfully", "Service started"],
    "WARNING": ["High memory usage detected", "Slow database query detected", "Disk space running low"],
    "ERROR": ["Database connection failed", "Request timeout occurred", "Null pointer exception in module"],
}


def generate_log(n=25):
    random.seed(42)
    t = datetime(2026, 12, 19, 9, 0, 0)
    with open(LOG, "w") as f:  # write mode
        for _ in range(n):
            t += timedelta(seconds=random.randint(5, 300))
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} | {level} | {random.choice(MESSAGES[level])}\n")


def analyze():
    lines = words = chars = 0
    levels = Counter()
    freq = Counter()
    with open(LOG, "r") as f:  # read mode
        for line in f:
            lines += 1
            words += len(line.split())
            chars += len(line)
            _, level, message = [p.strip() for p in line.split("|", 2)]
            levels[level] += 1
            freq.update(re.findall(r"[a-z0-9]+", message.lower()))
    return lines, words, chars, levels, freq.most_common(5)


def main():
    generate_log()
    lines, words, chars, levels, top = analyze()

    with open(REPORT, "w") as f:  # write mode
        f.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 32 + "\n")
        f.write(f"Total lines      : {lines}\nTotal words      : {words}\nTotal characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for i, (w, c) in enumerate(top, 1):
            f.write(f"  {i}. {w:<12} {c}\n")

    with open(AUDIT, "a") as f:  # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

    with open(REPORT) as f:
        print(f.read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
