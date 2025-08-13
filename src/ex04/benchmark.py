#!/usr/bin/env python3
import timeit
import random
from collections import Counter

random_nums = [random.randint(0, 100) for _ in range(1000000)]

def my_count(numbers):
    counts = {}
    for num in numbers:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1
    return counts

def my_top(counts_dict):
    pairs = list(counts_dict.items())
    for i in range(1, len(pairs)):
        key = pairs[i]
        j = i - 1
        while j >= 0 and key[1] > pairs[j][1]:
            pairs[j + 1] = pairs[j]
            j -= 1
        pairs[j + 1] = key
    return pairs[:10]

def counter_count(numbers):
    return Counter(numbers)

def counter_top(counter_obj):
    return counter_obj.most_common(10)

my_func_time = timeit.timeit(lambda: my_count(random_nums), number=1)
counter_func_time = timeit.timeit(lambda: counter_count(random_nums), number=1)

my_counts = my_count(random_nums)
counter_counts = counter_count(random_nums)

my_top_time = timeit.timeit(lambda: my_top(my_counts), number=1)
counter_top_time = timeit.timeit(lambda: counter_top(counter_counts), number=1)

print(f"my function: {my_func_time}")
print(f"Counter: {counter_func_time}")
print(f"my top: {my_top_time}")
print(f"Counter's top: {counter_top_time}")
