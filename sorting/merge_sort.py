"""
Merge Sort

Time Complexity:
Best: O(n log n), Average: O(n log n), Worst: O(n log n)

Space Complexity: O(n)
Stable: Yes
In-place: No
"""

def merge_sort(arr):

    low=0
    high=len(arr)-1

    divide_and_conquer(arr,low,high)
  

    
def divide_and_conquer(arr,low,high):
    if low<high:
        mid=low+(high-low)//2

        divide_and_conquer(arr,low,mid)
        divide_and_conquer(arr,mid+1,high)
        merge(arr,low,mid,high)


def merge(arr,low,mid,high):
    l1=low
    l2=mid+1

    temp=[]

    while l1<=mid and l2<=high:
        if arr[l1]<=arr[l2]:
            temp.append(arr[l1])
            l1+=1
        else:
            temp.append(arr[l2])
            l2+=1

       
    while l1<=mid:
        temp.append(arr[l1])
        l1+=1
     

    while l2<=high:
        temp.append(arr[l2])
        l2+=1
    

    for i in range(len(temp)):
        arr[low+i]=temp[i]


    
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]

    print("Original:", arr)
    merge_sort(arr)
    print("Sorted:", arr)