# Write a program that takes a list of student scores and filters out those below a given threshold.
# The filtering logic should be defined separately and reused.

def filter_students(list, threshold):
    new_list = []
    for number in list: 
        if number >= threshold: 
            new_list.append(number)
    return new_list  
        
# print(filter_students([5, 6, 7, 8], 6))

