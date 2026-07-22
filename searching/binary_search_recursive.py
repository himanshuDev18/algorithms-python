"""
Binary Search (Recursive)

Time Complexity:
Best: O(1)
Average: O(log n)
Worst: O(log n)

Space Complexity: O(log n)

Note:
The input array must be sorted.
"""

def recursive_binary_search(arr,target,left,right):

    if left > right:
        return -1

    mid = left + (right - left) // 2

    if arr[mid] == target:
        return mid

    elif target > arr[mid]:
        return recursive_binary_search(arr, target, mid + 1, right)

    else:
        return recursive_binary_search(arr, target, left, mid - 1)




if __name__=="__main__":
    arr = [10,20,30,40,50,60]
    tar=50

    idx=recursive_binary_search(arr,tar,0,len(arr)-1)

    if idx!=-1:
        print("Target Found At Index",idx)
    else:
        print("Not Found")
    

