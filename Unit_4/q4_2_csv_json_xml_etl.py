# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

import csv
import json
import os
import statistics
import xml.etree.ElementTree as ET
from html import escape

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda name: os.path.join(BASE, name)

ROWS = [
    (1, "Aarav Mehta", "CSE", 88, "Pass"), (2, "Diya Patel", "ECE", 72, "Pass"),
    (3, "Kabir Singh", "CSE", 35, "Fail"), (4, "Ishita Rao", "Mechanical", 64, "Pass"),
    (5, "Rohan Das", "ECE", 91, "Pass"), (6, "Sneha Nair", "Civil", 58, "Pass"),
    (7, "Vikram Joshi", "Mechanical", 39, "Fail"), (8, "Anjali Gupta", "CSE", 76, "Pass"),
    (9, "Manav Shah", "Civil", 82, "Pass"), (10, "Priya Kumari", "ECE", 47, "Pass"),
    (11, "Arjun Reddy", "CSE", 95, "Pass"), (12, "Tanya Bose", "Civil", 29, "Fail"),
]
THRESHOLD = 60


def create_csv():
    with open(P("students.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(ROWS)


def read_csv():
    with open(P("students.csv"), newline="") as f:
        return [{"ID": int(r["ID"]), "Name": r["Name"], "Branch": r["Branch"],
                 "Score": float(r["Score"]), "Status": r["Status"]} for r in csv.DictReader(f)]


def summarize(records):
    scores = [r["Score"] for r in records]
    summary = {"count": len(scores), "mean": round(statistics.mean(scores), 2),
               "min": min(scores), "max": max(scores), "per_branch": {}}
    for r in records:
        summary["per_branch"][r["Branch"]] = summary["per_branch"].get(r["Branch"], 0) + 1
    return summary


def export_json(records, summary):
    with open(P("students_clean.json"), "w") as f:
        json.dump({"summary": summary, "threshold": THRESHOLD, "records": records}, f, indent=4)


def export_xml(records):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in records:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    ET.indent(root)
    ET.ElementTree(root).write(P("students_clean.xml"), encoding="utf-8", xml_declaration=True)


def export_html(records, summary):
    rows = "".join(
        f"<tr><td>{r['ID']}</td><td>{escape(r['Name'])}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>\n" for r in records)
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; }}
table {{ border-collapse: collapse; width: 70%; }}
th, td {{ border: 1px solid #999; padding: 8px 12px; text-align: left; }}
th {{ background: #2c5282; color: white; }}
tr:nth-child(even) {{ background: #edf2f7; }}
</style></head><body>
<h2>Students scoring {THRESHOLD}+ marks</h2>
<p>Count: {summary['count']} | Mean: {summary['mean']} | Min: {summary['min']:.0f} | Max: {summary['max']:.0f}</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}</table></body></html>"""
    with open(P("students_report.html"), "w", encoding="utf-8") as f:
        f.write(html)


def main():
    create_csv()
    records = read_csv()
    print("Overall summary:", summarize(records))
    for b in sorted({r["Branch"] for r in records}):
        sc = [r["Score"] for r in records if r["Branch"] == b]
        print(f"  {b:<11} count={len(sc)} mean={statistics.mean(sc):.2f} min={min(sc):.0f} max={max(sc):.0f}")
    filtered = [r for r in records if r["Score"] >= THRESHOLD]
    fsum = summarize(filtered)
    print(f"\nRecords with score >= {THRESHOLD}: {len(filtered)}")
    export_json(filtered, fsum)
    export_xml(filtered)
    export_html(filtered, fsum)
    print("Created: students.csv, students_clean.json, students_clean.xml, students_report.html")


if __name__ == "__main__":
    main()
