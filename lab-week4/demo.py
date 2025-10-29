#Create a function that takes first name and last name, capitalizes both, and returns a properly
#formatted full name

def format(first, last): 
    first_name = first.capitalize()
    last_name = last.capitalize()

    full_name = first_name + " " + last_name 
    return full_name

# print(format("insar", "tungushbayev"))