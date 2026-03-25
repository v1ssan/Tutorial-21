"""
Multiprocessing for CPU-bound tasks
(Continuation for previous exercise)

Instructions:
1 This is the SAME workload as the previous exercise, but using multiprocessing.
2 Run the script and compare execution time with the previous exercise.
3 Try increasing the number of processes

"""

from multiprocessing import Process
import time

def compute(n):
    total = 0
    for i in range(10_000_000):
        total += i * n
    print(f'Done with {n}')

if __name__ == '__main__':
    start = time.time()

    processes = []
    for i in range(4):
        p = Process(target=compute, args=(i,))
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

    end = time.time()
    print(f'Total time: {end - start:.2f} seconds')