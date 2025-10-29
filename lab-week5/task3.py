
class Student: 
    def __init__(self, name, student_id):
        self.name = name 
        self.student_id = student_id 
        self.courses = {}

    def enroll(self, course): 
        course = input("Input a course name")
        if course not in self.courses: 
            self.courses.append(course)
            print("You are enrolled in the course")
        else:
            print("You are already enrolled")    


    def drop(self, course): 
        course = input("Input a course name")
        if course in self.courses: 
            self.courses.remove(course)
            print("You now dropped the course")   
        else:
            print("Not enrolled in the course")
             

    def gpa(self): 
        if not self.courses: 
            print("There's no class or GPA appended")
            return None 
        else: 
            total = sum(self.courses.values())
            gpa = total / len(self.courses)
            return gpa 


# Part 1. Design a Student Management System
# • Create a Student class with attributes for name, student id, and courses (list)
# • Add methods to enroll in a course and drop a course
# • Implement a method to calculate GPA based on course grades