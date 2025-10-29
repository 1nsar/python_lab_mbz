#Write a function that takes four parts of an Emirates ID and returns it formatted as a single
#string (e.g., 784-XXXX-XXXXXXX-X)

def emirates_id(first, second, third, fourth): 
    final = str(first + "-" + second + "-" + third + "-" + fourth)

    return final 

# print(emirates_id("784", "XXXX", "XXXXXXX", "X"))

