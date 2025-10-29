exam_score = int(input("Input the exam score: "))
project_bonus = int(input("Input the project bonus: "))
total_score = exam_score + project_bonus

attendance = int(input("Input the attendance: ")) 

special_recommendation = input("Input True if you're eligible for a special recommendation: ") 

if total_score >= 90 and attendance > 80:
    print("Eligible for a scholarship")
elif special_recommendation == "True": 
    print("Eligible for a scholarship")
else: 
    print("Not eligible for a scholarship")



