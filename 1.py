"""
Threading and CPU-bound tasks

Instructions:
1 This script computes a heavy calculation (CPU Bound!)
2 Run it and note the time. (you can also save them in different files, up to you.)
3 Try increasing the number of threads.
4 Compare performance with a single-threaded version. (Only one thread)

"""

import threading
import time

def compute(n):
    total = 0
    for i in range(10_000_000):
        total += i * n
    print(f'Done with {n}')

start = time.time()

threads = []
for i in range(4):
    t = threading.Thread(target=compute, args=(i,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end = time.time()
print(f'Total time: {end - start:.2f} seconds')