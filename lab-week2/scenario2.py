student_score = int(input("Input a student score: "))

if student_score >= 90: 
    print("Grade: A")
elif student_score >= 75 and student_score <= 89: 
    print("Grade: B") 
elif student_score >= 50 and student_score <= 74: 
    print("Grade: C")
else: 
    print("Grade: F")


