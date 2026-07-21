"""
Selection Sort

Time Complexity:
Best: O(n²), Average: O(n²), Worst: O(n²)

Space Complexity: O(1)
Stable: No
In-place: Yes
"""

def selection_sort(arr):

    size=len(arr)

    for i in range(size-1):

        min_idx=i
        for j in range(i+1,size):
            if arr[j]<arr[min_idx]:
                min_idx=j

        if min_idx != i:  
            arr[i] , arr[min_idx] = arr[min_idx] , arr[i]


if __name__=="__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print("Original:", arr)
    selection_sort(arr)
    print("Sorted:", arr)

