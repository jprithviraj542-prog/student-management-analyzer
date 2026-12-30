import csv
import os

def get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"

folder = os.path.dirname(os.path.abspath(__file__))
filepath = os.path.join(folder, "students.csv")
output_path = os.path.join(folder, "results.csv")

all_students = []


def load_students(path=filepath):
    """Reads the CSV. A row with a missing or wrong number is skipped and reported."""
    students = []
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        for line, student in enumerate(csv.DictReader(file), 2):
            try:
                marks = [int(student[subject]) for subject in ("python", "sql", "math")]
                attendance = int(student["attendance"])
            except (KeyError, TypeError, ValueError):
                print(f"Line {line} skipped: a mark or attendance is missing or not a number")
                continue
            average = round(sum(marks) / 3, 2)
            students.append({
                "name": student["name"],
                "average": average,
                "grade": get_grade(average),
                "attendance": attendance
            })
    return students


def names_with(average):
    """Names of everyone with this average (two students can tie)."""
    return ", ".join(s["name"] for s in all_students if s["average"] == average)


def save_results(path=output_path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "average", "grade", "attendance"])
        writer.writeheader()
        writer.writerows(all_students)


def show_all():
    for s in all_students:
        print(s["name"], "Average:", s["average"], "Grade:", s["grade"])

def search_student():
    name = input("Enter student name: ").strip().lower()
    found = False
    for s in all_students:
        if s["name"].lower() == name:
            print(s["name"], "Average:", s["average"], "Grade:", s["grade"])
            found = True
    if not found:
        print("Student not found")

def top_three():
    top = sorted(all_students, key=lambda s: s["average"], reverse=True)[:3]
    for i, s in enumerate(top, 1):
        print(i, s["name"], "Average:", s["average"], "Grade:", s["grade"])

def low_attendance():
    print("\nStudents with attendance below 75%:")
    found = False
    for s in all_students:
        if s["attendance"] < 75:
            print(s["name"], "Attendance:", s["attendance"])
            found = True
    if not found:
        print("All students have good attendance!")


def main():
    all_students.extend(load_students())
    if not all_students:
        print("No students found in students.csv")
        return

    show_all()
    averages = [s["average"] for s in all_students]
    print("\n--- Result ---")
    print("Topper:", names_with(max(averages)), "Average:", max(averages))
    print("Weakest:", names_with(min(averages)), "Average:", min(averages))

    save_results()
    print("Results saved to results.csv")

    while True:
        print("\n--- MENU ---")
        print("1. View all students")
        print("2. Search by name")
        print("3. Top 3 students")
        print("4. Low attendance students")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            show_all()
        elif choice == "2":
            search_student()
        elif choice == "3":
            top_three()
        elif choice == "4":
            low_attendance()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nBye!")
