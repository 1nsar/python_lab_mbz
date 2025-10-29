# the program asks the user for an inout 
#

numbers = []
while True:
    user_input = input("Enter a number (or 'done' to finish): ")
    if user_input.lower() == "done":
        break # this line of code 
    if user_input.isdigit():
        numbers.append(int(user_input))
    else:
        print("Invalid input.")

total = 0
for n in numbers:
    total += n

average = total / len(numbers)

#this line of code is important to set the initial number of the list to compare it with aother numbers when tracing through the loop 
highest = numbers[0]
lowest = numbers[0]

#this line of code is written to loop through the list to find the lowest and highest numbers
for n in numbers:
    if n > highest:
        highest = n
    if n < lowest:
        lowest = n

print("Numbers entered:", numbers)
print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)

# this part of code starts to sort the list of numbers 
sorted_numbers = numbers[:] #this line of code is important as it create a shallow copy of list 
for i in range(len(sorted_numbers)):
    for j in range(i + 1, len(sorted_numbers)):
        if sorted_numbers[j] < sorted_numbers[i]:
            sorted_numbers[i], sorted_numbers[j] = sorted_numbers[j], sorted_numbers[i]

print("Sorted list:", sorted_numbers)

