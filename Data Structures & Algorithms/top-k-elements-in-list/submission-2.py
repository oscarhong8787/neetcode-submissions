class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nummap = {}
        for num in nums:
            if num not in nummap:
                nummap[num] = 1
            else:
                nummap[num] += 1
        #nummap = (num, frequency)

        bucket = [[] for _ in range(len(nums) + 1)]
        #bucket = (frequency, num)
        for num, freq in nummap.items():
            bucket[freq].append(num)

        result = []
        for freq in range(len(nums), 0, -1):
            for num in bucket[freq]:
                result.append(num)
                if len(result) == k:
                    return result