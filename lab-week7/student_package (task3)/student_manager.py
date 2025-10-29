from .student import Student

class StudentManager:
    def __init__(self):
        self.students = {} 

    def add_student(self, student: Student):
        if student.id in self.students:
            raise ValueError(f"Student with ID {student.id} already exists")
        self.students[student.id] = student

    def remove_student(self, student_id: int):
        if student_id in self.students:
            del self.students[student_id]
        else:
            raise ValueError(f"No student found with ID {student_id}")

    def get_student(self, student_id: int) -> Student:
        return self.students.get(student_id, None)

    def print_all_students(self):
        if not self.students:
            print("No students available.")
        else:
            for student in self.students.values():
                print(student)  