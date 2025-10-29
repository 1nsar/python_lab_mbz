enrollments = {"AI1030": {"2025-0001","2025-0003"},
"CS1010": {"2025-0002"}}

enrollments["CS1010"].add("2025-0005")
print(enrollments)

intersection_structure = enrollments["AI1030"].intersection(enrollments["CS1010"])
print(intersection_structure)

all_students = sorted({student for students in enrollments.values() for student in students})
print(all_students)