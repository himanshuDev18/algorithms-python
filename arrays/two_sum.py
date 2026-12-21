def twoSum(nums, target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i] + nums[j] == target:
                return [i,j]


def twoSumOpt(nums,target):
    seen={}
    for i, num in enumerate(nums):
        complement=target-num
        if complement in seen:
            return [seen[complement], i]

        seen[num] = i



if __name__ == "__main__":
    nums=[1,2,3,5,1]
    target=4
    print(twoSum(nums,target))
    print(twoSumOpt(nums,target))
