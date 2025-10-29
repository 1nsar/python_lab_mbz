signups = ['ai','robotics','ai','sports','ai','robotics','arts']
popular = {'ai','music','entrepreneurship'}

clubs = signups

print(clubs)

word = "music"

if word not in clubs:
    clubs.append(word)
print(clubs)

union_structure = popular.union(clubs)
print(union_structure)

intersection_structure = popular.intersection(clubs)
print(intersection_structure)

# union is useful for creating the whole list of clubs available 
# intersection is useful for giving the most popular existing clubs