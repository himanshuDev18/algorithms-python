"""
Insertion Sort

Time Complexity:
Best: O(n), Average: O(n²), Worst: O(n²)

Space Complexity: O(1)
Stable: Yes
In-place: Yes
"""

def insertion_sort(arr):
    size=len(arr)

    for i in range(1,size):

        temp=arr[i]
        j=i-1
        while j>=0 and arr[j]>temp:
            arr[j+1]=arr[j]
            j-=1

        arr[j+1]=temp

        
                
if __name__=="__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print("Original:", arr)
    insertion_sort(arr)
    print("Sorted:", arr)




