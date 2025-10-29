class Student:
    def __init__(self, name, sid):
        self.name = name
        self.sid = sid
        self.courses = {}

    def add(self, course):
        self.courses[course] = None
        print("Added")

    def drop(self, course):
        self.courses.pop(course, None)
        print("Dropped")

    def grade(self, course, g):
        if course in self.courses:
            self.courses[course] = g
            print("Added grade")

    def gpa(self):
      grades = {"A":4,"B":3,"C":2,"D":1,"F":0}
      total = 0
      count = 0
      for g in self.courses.values():
          if g in grades:
              total += grades[g]
              count += 1
      if count == 0:
          return 0
      return round(total / count, 2)

    def __str__(self):
      return f"{self.name} ({self.sid}) GPA: {self.gpa()}"

    def __eq__(self, other):
      return self.sid == other.sid

    def __lt__(self, other):
      return self.gpa() < other.gpa()


s1 = Student("Alice", "S1")
s1.add("Math")
s1.grade("Math", "A")

s2 = Student("Bob", "S2")
s2.add("Math")
s2.grade("Math", "B")

s3 = Student("Sara", "S3")
s3.add("Math")
s3.grade("Math", "C")

print(s1.courses)
print(s1.gpa())

students = [s1, s2, s3]
for s in students:
  print(s)
for s in sorted(students):
  print(s)

# Part 2. Enhance with Magic Methods
# • Add str method to display student information nicely
# • Implement eq to compare students by their ID
# • Add lt to enable sorting students by GPA
# • Test sorting a list of students using the built-in sorted() function