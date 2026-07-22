"""
Linear Search

Time Complexity:
Best: O(1)
Average: O(n)
Worst: O(n)

Space Complexity: O(1)
"""

def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            return i

    return -1


if __name__=="__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    tar=22

    idx=linear_search(arr,tar)

    if idx!=-1:
        print("Target Found At Index",idx)
    else:
        print("Not Found")
    


