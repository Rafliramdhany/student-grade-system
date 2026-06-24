from __future__ import annotations


def get_score(prompt: str = "Enter student score (0-100): ") -> int:
    while True:
        raw = input(prompt).strip()
        try:
            score = int(raw)
        except ValueError:
            print("Invalid input. Score must be an integer between 0 and 100.")
            continue

        if 0 <= score <= 100:
            return score

        print("Score out of range. Please enter a number from 0 to 100.")


def calculate_grade(score: int) -> str:
    if 90 <= score <= 100:
        return "A"
    elif 80 <= score <= 89:
        return "B"
    elif 70 <= score <= 79:
        return "C"
    elif 60 <= score <= 69:
        return "D"
    else:
        return "F"


def sort_students_desc(students: list[dict]) -> list[dict]:
    return sorted(students, key=lambda s: s["score"], reverse=True)


def add_student(students: list[dict]) -> None:
    name = input("Enter student name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    score = get_score()
    students.append({"name": name, "score": score})
    print(f"Added: {name} - Score: {score} (Grade: {calculate_grade(score)})")


def display_students(students: list[dict]) -> None:
    print("\n===== Student List =====")
    if not students:
        print("No students added yet.")
        return

    sorted_students = sort_students_desc(students)
    for i, student in enumerate(sorted_students, start=1):
        print(f"{i}. {student['name']} - Score: {student['score']}")


def get_top_student(students: list[dict]) -> dict | None:
    if not students:
        return None

    # Reuse sorting to define "top" clearly.
    top = sort_students_desc(students)[0]
    return top


def main() -> None:
    students: list[dict] = []

    while True:
        print("\n===== MENU =====")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Show Top Student")
        print("4. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            top = get_top_student(students)
            if top is None:
                print("No students added yet.")
            else:
                top_score = top["score"]
                print(
                    f"Top Student: {top['name']} - Score: {top_score} - Grade: {calculate_grade(top_score)}"
                )
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()

