#First task 
list = [2, 4, 6]
first = list[0]
last = list[2]

list[1] = 5
print(first)
print(last)
print(list)


#Second task
u = [1, 2, 3]
v = [4, 5, 6]
a = u[0] + v[0]
b = u[1] + v[1]
c = u[2] + v[2]

new_list = [a, b, c]
print(new_list)

sum = 0 
for i in range(len(u)):  
    sum = sum + (u[i] * v[i])

print(sum)


#Third task 
x, y = (3, 4)
print(x)
print(y)
distance = (x**2 + y**2) ** 0.5

print(distance)
# no, we can change the y coordinate as well
#  x, y are immutable as they are tuples 


#Fourth task
A = [[1, 2],[3, 4]]

print(A[1][0])

sum = 0 
for num in range(len(A)):
    sum = sum + A[num][num]

print(sum)
v = [1, 1]

total_A = [A[0][0] * v[0] + A[0][1] * v[1], + A[1][0] * v[0] + A[1][1] * v[1]]
print(total_A)

a = sum * v[0]
b = sum * v[1]

total = [a, b]
print(total)

