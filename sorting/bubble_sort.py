"""
Bubble Sort Algorithm

Time Complexity:
- Best: O(n)
- Average: O(n²)
- Worst: O(n²)

Space Complexity: O(1)
Stable: Yes
In-place: Yes

"""


def bubble_sort(arr):

    size=len(arr)

    for i in range(size-1):

        swaped=False 
        for j in  range(size-i-1):

            if arr[j]>arr[j+1]:

                arr[j] , arr[j+1]= arr[j+1] , arr[j]

                swaped=True

        if not swaped:
            break


if __name__=="__main__":
        arr = [64, 34, 25, 12, 22, 11, 90]
        print("Original:", arr)
        bubble_sort(arr)
        print("Sorted:", arr)

     



