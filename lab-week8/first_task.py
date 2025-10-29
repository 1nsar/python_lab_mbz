# Removing Duplicates
import time 
import random 

newlist= [] 
for n in range(100000): 
    newlist.append(random.randint(1, 1000))

def calculate(uniqueList, dataList):
    start = time.perf_counter() 
    for i in dataList: 
        if i not in uniqueList: 
            uniqueList.append(i)
    end = time.perf_counter() 
    seconds_taken = end - start 
    return seconds_taken


zerolist= [] 
check = calculate(zerolist, newlist)
print(check)


start = time.perf_counter() 
setlist= set(newlist)
end = time.perf_counter()
set_time = end - start  
print(set_time)


start = time.perf_counter() 
dicttionarylist = dict.fromkeys(newlist)
end = time.perf_counter()
dictionary_time = end - start 
print(dictionary_time)

# Output results 
# 0.22153120799999998 and ordinary list is the slowest 
# 0.0011556249999999935 so set is the fastest 
# 0.0014792499999999875 dictionary is the second 