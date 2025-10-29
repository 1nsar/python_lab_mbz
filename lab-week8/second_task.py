
import time 
import random 

newlist= [] 
for n in range(10000000): 
    newlist.append(random.randint(1, 10000))

def search(newlist, low, high):
    comparisons = 0
    matches = 0
    for x in newlist:
        comparisons += 1
        if x < low:
            continue
        comparisons += 1
        if x > high:
            continue
        matches += 1
    return matches, comparisons

for i in range(5):
    a = random.randint(1, 10_000)
    b = random.randint(1, 10_000)
    low, high = (a, b) if a <= b else (b, a)

    start = time.time()
    matches, comparisons = search(newlist, low, high)
    end = time.time() - start 

    print(matches, comparisons) 


# sort in ascneedining order 

start1 = time.time()
sortedlist = sorted(newlist)
time_taken = time.time() - start1
print(time_taken)

# Conclusion is that a search is much faster in a sorted list 




