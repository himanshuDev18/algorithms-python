def topKFrequent(nums, k):
    freq = {}

    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    sorted_elements = sorted(
        freq,
        key=lambda x: freq[x],
        reverse=True
    )

    return sorted_elements[:k]


nums = [1, 2, 3, 2, 3, 2, 4, 5, 3]
k = 3

print(topKFrequent(nums, k))



