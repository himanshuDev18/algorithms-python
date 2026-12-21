def maxSubArray(nums):
    max_score=float('-inf')
    for i in range(len(nums)):
        current_sum=0
        for j in range(i,len(nums)):
            current_sum+=nums[j]
            max_score=max(max_score,current_sum)

    return max_score


def maxSubArrayOpt(nums):
    max_score=nums[0]
    current_score=nums[0]
    for i in range(1,len(nums)):
        current_score = max(nums[i], current_score + nums[i])
        max_score=max(current_score,max_score)

    return max_score


if __name__ == "__main__":
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print(maxSubArray(nums))
    print(maxSubArrayOpt(nums))


        

        
        



    
