import time 
import random

list1 = []
for _ in range(100000): 
    list1.append(random.randint(1, 1000)) 

list2 = [] 
for i in range(100000):
    list2.append(random.randint(1, 1000)) 

def concatenated_sort(list1, list2): 
    allElements = list1 + list2 
    start = time.perf_counter() 
    sorted_list = sorted(allElements)
    end = time.perf_counter
    final_time = end - start 
    return final_time


list3 = []
for _ in range(100000): 
    list3.append(random.randint(1, 1000)) 

list4 = [] 
for i in range(100000):
    list4.append(random.randint(1, 1000)) 


def merge_sort(list3, list4): 
    sorted_1 = sorted(list3)
    sorted_2 = sorted(list4)
    i = j = 0 
    final_merged = [] 
    comparisons = 0 

    start = time.perf_counter() 
    while i < len(sorted_1) and j < len(sorted_2): 
        comparisons += 1 
        if sorted_1[i] <= sorted_2[j]: 
            final_merged.append[sorted_1[i]]
        else: 
            final_merged.append[sorted_2[j]]
        end = time.perf_counter() 
    total_time = end - start 
    return total_time 



# trying more than 1000000
import time 
import random

list7 = []
for _ in range(1000000): 
    list7.append(random.randint(1, 1000)) 

list8 = [] 
for i in range(1000000):
    list8.append(random.randint(1, 1000)) 

def concatenated_sort(list7, list8): 
    allElements2 = list7 + list8
    start = time.perf_counter() 
    sorted_list2 = sorted(allElements2)
    end = time.perf_counter
    final_time2= end - start 
    return final_time2


list9 = []
for _ in range(1000000): 
    list9.append(random.randint(1, 1000)) 

list10 = [] 
for i in range(1000000):
    list10.append(random.randint(1, 1000)) 


def merge_sort(list9, list10): 
    sorted_3 = sorted(list9)
    sorted_4 = sorted(list10)
    k = b = 0 
    final_merged2 = [] 
    comparisons2 = 0 

    start = time.perf_counter() 
    while k < len(sorted_3) and b < len(sorted_4): 
        comparisons2 += 1 
        if sorted_3[k] <= sorted_4[b]: 
            final_merged2.append[sorted_3[k]]
        else: 
            final_merged2.append[sorted_4[b]]
        end = time.perf_counter() 
    total_time2 = end - start 
    return total_time2



