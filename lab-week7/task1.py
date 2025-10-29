#Create a module student.py that contains the definition of a Student class with the following

class Student:
    def __init__(self, student_id, name, age):
        self.id = student_id
        self.name = name
        self.age = age
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            raise ValueError("Grade must be between 0 and 100")

    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"Student[ID={self.id}, Name={self.name}]"