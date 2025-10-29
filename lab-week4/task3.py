# Part 1. Choose a simple task (e.g., calculate average, convert units, validate input).
# Write a function that works correctly, but uses unclear or misleading variable and param-
# eter names. Example: use a, b, c, or misleading names like temp or data for unrelated
# concepts.
# • Do not use comments or docstrings to explain it.

def calculcate_average(a, b, temp):
    average = (a+b+temp) // 3
    return average 


print(calculcate_average(5, 9, 12))