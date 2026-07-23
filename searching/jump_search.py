"""
Jump Search

Time Complexity:
Best: O(1)
Average: O(√n)
Worst: O(√n)

Space Complexity: O(1)

Note:
The input array must be sorted.
"""

import math

def jump_search(arr,target):
    n=len(arr)
    step=int(math.sqrt(n))
    prev=0

    while target > arr[min(step,n)-1]:
        prev=step
        step+=int(math.sqrt(n))

        if prev>=n:
            return -1

    while prev < min(step, n):
        if arr[prev] == target:
            return prev
        prev += 1

    return -1


if __name__ == "__main__":
    arr = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    tar = 70

    idx = jump_search(arr, tar)

    if idx != -1:
        print("Target Found At Index", idx)
    else:
        print("Not Found")

