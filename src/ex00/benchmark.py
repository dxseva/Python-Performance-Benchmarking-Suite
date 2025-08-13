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


def main():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 
              'anna@live.com', 'philipp@gmail.com'] * 5

    looping_time = timeit.timeit(lambda: looping_through(emails), number=90)
    comprehension_time = timeit.timeit(lambda: list_comprehension(emails), number=90)
    times = sorted([looping_time, comprehension_time])
    print(f"{times[0]} vs {times[1]}")
    

if __name__ == '__main__':
    main()
