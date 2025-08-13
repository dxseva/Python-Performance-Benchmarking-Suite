#!/usr/bin/env python3

import timeit
import sys

emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 
          'anna@live.com', 'philipp@gmail.com'] * 5

def looping_through(e):
    new_emails = []
    for email in e:
        if email.endswith('@gmail.com'):
            new_emails.append(email)
    return new_emails

def list_comprehension(e):
    return [email for email in e if email.endswith('@gmail.com')]

def using_map(e):
    return list(filter(None, map(lambda email: email if email.endswith('@gmail.com') else None, e)))

def using_filter(e):
    return list(filter(lambda email: email.endswith('@gmail.com'), e))

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 benchmark.py <function_name> <number_of_calls>")
        sys.exit(1)

    func_name = sys.argv[1]
    try:
        number = int(sys.argv[2])
    except ValueError:
        print("The number of calls must be an integer.")
        sys.exit(1)

    functions = {
        "loop": lambda: looping_through(emails),
        "list_comprehension": lambda: list_comprehension(emails),
        "map": lambda: using_map(emails),
        "filter": lambda: using_filter(emails)
    }

    if func_name not in functions:
        print("Unknown function. Use: loop, list_comprehension, map, filter")
        sys.exit(1)

    duration = timeit.timeit(functions[func_name], number=number)
    print(duration)

if __name__ == '__main__':
    main()


