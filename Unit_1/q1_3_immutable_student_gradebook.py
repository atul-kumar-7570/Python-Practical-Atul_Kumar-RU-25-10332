# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics


def read_int(prompt, low, high):
    while True:
        try:
            v = int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if low <= v <= high:
            return v
        print(f"  Value must be between {low} and {high}.")


def letter_grade(pct):
    if pct >= 90:
        return "A"
    elif pct >= 75:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


def main():
    n = read_int("Number of students: ", 1, 500)
    students = ()  # nested tuple: (roll_no, name, (m1, m2, m3, m4))
    for i in range(1, n + 1):
        print(f"\n--- Student {i} ---")
        roll = input("Roll no: ").strip()
        name = input("Name: ").strip()
        marks = tuple(read_int(f"Marks in subject {s} (0-100): ", 0, 100) for s in range(1, 5))
        students += ((roll, name, marks),)

    results = ()
    for roll, name, (m1, m2, m3, m4) in students:  # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        grade = letter_grade(pct)
        passed_all = min(m1, m2, m3, m4) >= 40
        results += ((roll, name, total, pct, grade, passed_all),)

    print("\n" + "=" * 68)
    print(f"{'Roll':<8}{'Name':<18}{'Total':>7}{'Percent':>10}{'Grade':>7}{'All Pass':>10}")
    print("-" * 68)
    for roll, name, total, pct, grade, ok in results:
        print(f"{roll:<8}{name:<18}{total:>7}{pct:>9.2f}%{grade:>7}{'Yes' if ok else 'No':>10}")
    print("=" * 68)

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nClass topper  : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for idx, col in enumerate(zip(*[s[2] for s in students]), start=1):
        print(f"  Subject {idx}: {sum(col) / len(col):.2f}")

    print(f"\nStudents passing all subjects: {sum(1 for r in results if r[5])} of {n}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked names (by percentage):")
    for rank, nm in enumerate(ranked, start=1):
        print(f"  {rank:>2}. {nm}")
    print("\nRanked tuple:", ranked)


if __name__ == "__main__":
    main()
