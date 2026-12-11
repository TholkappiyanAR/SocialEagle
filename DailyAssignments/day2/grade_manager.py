
# ==========================================
# STUDENT GRADE MANAGER
# File Name: grade_manager.py
# ==========================================

# Store student records
students = []


# Function 1: Calculate student grade
def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "E"


# Function 2: Add a student
def add_student():

    name = input("Enter student name: ").strip()

    if not name:
        print("Error: Student name cannot be empty!")
        return

    try:
        mark = float(input("Enter student mark (0-100): "))

        if mark < 0 or mark > 100:
            print("Error: Mark must be between 0 and 100!")
            return

        grade = get_grade(mark)

        student = {
            "name": name,
            "mark": mark,
            "grade": grade
        }

        students.append(student)

        print(f"Student {name} added successfully!")

    except ValueError:
        print("Error: Please enter a valid number!")


# Function 3: Show student results
def show_results():

    if not students:
        print("\nNo student records available!")
        return

    print("\n" + "=" * 45)
    print(f"{'NAME':<20}{'MARK':<12}{'GRADE':<10}")
    print("-" * 45)

    for student in students:

        print(
            f"{student['name']:<20}"
            f"{student['mark']:<12.2f}"
            f"{student['grade']:<10}"
        )

    print("-" * 45)

    # Calculate class statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Class Average : {average:.2f}")
    print(f"Highest Mark  : {highest:.2f}")
    print(f"Lowest Mark   : {lowest:.2f}")

    print("=" * 45)


# Function 4: Main menu
def main():

    while True:

        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":

            add_student()

        elif choice == "2":

            show_results()

        elif choice == "3":

            print("\nThank you for using Student Grade Manager!")
            break

        else:

            print("Invalid choice! Please enter 1, 2, or 3.")


# Start the program
if __name__ == "__main__":
    main()
