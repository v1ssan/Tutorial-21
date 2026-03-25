"""
Shared data and memory differences

Instructions:
1 Run this script using threading.
2 Observe how the global variable changes.
3 Then rewrite it using multiprocessing

After your rewrite?
Does the variable persist across the processes?

"""

import threading

counter = 0

def increment():
    global counter
    for _ in range(100000):
        counter += 1

threads = []
for i in range(4):
    t = threading.Thread(target=increment)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print(f'Final counter value: {counter}')