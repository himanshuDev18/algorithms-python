def productExceptSelf(nums):
    n = len(nums)

    left = [0] * n
    right = [0] * n
    solution = [0] * n

    lproduct = 1

    for i in range(n):
        left[i] = lproduct
        lproduct *= nums[i]

    rproduct = 1

    for i in range(n - 1, -1, -1):
        right[i] = rproduct
        rproduct *= nums[i]

    for i in range(n):
        solution[i] = left[i] * right[i]

    return solution


if __name__ == "__main__":
    nums=[1,2,3,4,5]
    solution=productExceptSelf(nums)
    print(solution)
        
        
            


