# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save to files without needing a display
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]
rng = np.random.default_rng(7)

names = [f"Student_{i:02d}" for i in range(1, 26)]
df = pd.DataFrame(rng.integers(25, 100, size=(25, 5)), columns=SUBJECTS)
df.insert(0, "Name", names)

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[SUBJECTS].mean()
print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", averages.round(2))
df.to_csv(os.path.join(BASE, "student_performance.csv"), index=False)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#3b82f6", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6"]
bars = ax.bar(SUBJECTS, averages, color=colors, edgecolor="black", label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject"); ax.set_ylabel("Average Marks"); ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6); ax.legend()
fig.tight_layout(); fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300); plt.close(fig)

# (b) Pie chart
order = [g for g in "ABCDF" if g in set(df["Grade"])]
counts = df["Grade"].value_counts().reindex(order)
explode = [0.12 if c == counts.max() else 0 for c in counts]  # explode top slice
fig, ax = plt.subplots(figsize=(7, 7))
wedges, _, _ = ax.pie(counts, labels=[f"Grade {g}" for g in order], autopct="%1.1f%%", explode=explode,
                      startangle=90, shadow=True, colors=plt.cm.Set2.colors[:len(order)])
ax.set_title("Grade Distribution", fontsize=14, fontweight="bold")
ax.legend(wedges, [f"{g}: {c} students" for g, c in counts.items()], title="Grades", loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300); plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#14b8a6", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage"); ax.set_ylabel("Number of Students")
ax.grid(alpha=0.5, linestyle=":"); ax.legend()
fig.tight_layout(); fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300); plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png, student_performance.csv")
