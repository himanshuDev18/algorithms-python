"""
Binary Search (Iterative)

Time Complexity:
Best: O(1)
Average: O(log n)
Worst: O(log n)

Space Complexity: O(1)

Note:
The input array must be sorted.
"""



def binary_search(arr,target):
    left=0
    right=len(arr)-1

    while left<=right:
        mid = left + (right - left) // 2

        if arr[mid]==target:
            return mid

        elif target>arr[mid]:
            left=mid+1

        else:
            right=mid-1 

    return -1

if __name__=="__main__":
    arr = [10,20,30,40,50,60]
    tar=50

    idx=binary_search(arr,tar)

    if idx!=-1:
        print("Target Found At Index",idx)
    else:
        print("Not Found")
    

