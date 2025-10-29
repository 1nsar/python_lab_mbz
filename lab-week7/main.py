# Task 4

from student_package import Student, StudentManager

def print_all_averages(manager: StudentManager):
    if not manager.students:
        print("No students to average")
        return

    print("\nAverages per student:")
    total = 0
    count = 0
    for s in manager.students.values():
        avg = s.average_grade()
        print(f" - {s}: average = {avg:.2f}")
        total += avg
        count += 1

    cohort_avg = total / count if count else 0
    print(f"\nCohort average across {count} students: {cohort_avg:.2f}\n")


if __name__ == "__main__":
    manager = StudentManager()

    s1 = Student(1, "Alice", 20)
    s2 = Student(2, "Bob", 21)
    s3 = Student(3, "Charlie", 19)

    manager.add_student(s1)
    manager.add_student(s2)
    manager.add_student(s3)

    print("All students:")
    manager.print_all_students()

    s1.add_grade(95)
    s1.add_grade(88)

    s2.add_grade(76)
    s2.add_grade(84)

    s3.add_grade(100)
    s3.add_grade(92)

    selected_id = 2
    selected_student = manager.get_student(selected_id)

    if selected_student is None:
        print(f"\nNo student found with ID {selected_id}.")
    else:
        print(f"\nSelected: {selected_student}")
        print(f"Average grade of {selected_student.name}: {selected_student.average_grade():.2f}")

    print_all_averages(manager)