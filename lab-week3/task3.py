student_info = {
"2025-0001": {"name": "Ali", "major": "AI", "gpa": 3.7},
"2025-0002": {"name": "Sara", "major": "CS", "gpa": 3.2},
}

student_info["2025-003"] = {"name": "Insar", "major": "AI", "gpa": 4.99}
student_info["2025-0001"]["gpa"] = 4.5 

print(student_info)

print(student_info.get("2025-0004", "N/A"))

honors = [info["name"]
          for info in student_info.values()
          if info.get("gpa", 0) >= 3.5]

print(honors) 