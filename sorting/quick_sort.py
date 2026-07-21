"""
Quick Sort

Time Complexity:
Best: O(n log n), Average: O(n log n), Worst: O(n²)

Space Complexity: O(log n)
Stable: No
In-place: Yes
"""

def quick_sort(arr,start,end):
    if start<end:
        pivot_idx=partition(arr,start,end)
        quick_sort(arr,start,pivot_idx-1)
        quick_sort(arr,pivot_idx+1,end)
    

def partition(arr,start,end):
    i=start-1
    pivot=arr[end]

    for j in range(start,end):
        if arr[j]<=pivot:
            i+=1
            arr[i] ,arr[j]=arr[j] ,arr[i]

    
    arr[i + 1], arr[end] = arr[end], arr[i + 1]

    return i+1


if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]

    print("Original:", arr)
    quick_sort(arr,0,len(arr)-1)
    print("Sorted:", arr)