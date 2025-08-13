#!/usr/bin/env python3

import timeit
import sys
from functools import reduce

def sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total

def sum_reduce(n):
    return reduce(lambda x, y: x + y * y, range(1, n + 1))

def main():
    if len(sys.argv) != 4:
        print("Usage: ./benchmark.py <function_name> <number_of_calls> <n>")
        sys.exit(1)

    func_name = sys.argv[1]
    try:
        number = int(sys.argv[2])
        n = int(sys.argv[3])
    except ValueError:
        print("The number of calls and n must be integers.")
        sys.exit(1)

    functions = {
        "loop": lambda: sum_loop(n),
        "reduce": lambda: sum_reduce(n)
    }

    if func_name not in functions:
        print("Unknown function. Use: loop or reduce")
        sys.exit(1)

    duration = timeit.timeit(functions[func_name], number=number)
    print(duration)

if __name__ == '__main__':
    main()



