#!/usr/bin/env python3

import timeit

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


def main():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 
              'anna@live.com', 'philipp@gmail.com'] * 5

    looping_time = timeit.timeit(lambda: looping_through(emails), number=90)
    comprehension_time = timeit.timeit(lambda: list_comprehension(emails), number=90)
    map_time = timeit.timeit(lambda: using_map(emails), number = 90)
    
    min_time = min(looping_time, comprehension_time, map_time)
    if min_time == map_time:
        print("it is better to use a map")
    elif min_time == comprehension_time:
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a loop")

    times = sorted([loop_time, comprehension_time, map_time])
    print(f"{times[0]} vs {times[1]} vs {times[2]}")
    

if __name__ == '__main__':
    main()


