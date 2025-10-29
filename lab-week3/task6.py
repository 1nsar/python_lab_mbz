roster = [['Ali','AI'], ['Sara','CS']]
roster_copy = roster[:]

roster_copy[0][0] = "Alya"

print(roster)
print(roster_copy)

# so the shallow copy is used, which means that the data from the roster is not copied but rather the data is saved to the memory; so that's the reason both lists are changed