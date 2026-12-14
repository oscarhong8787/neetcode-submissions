class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #sort it into a list listing (num, frequency)
        numlist = {}
        for num in nums:
            if num not in numlist.keys():
                numlist[num] = 1
            else:
                numlist[num] += 1
        #and then perform bucket sort (frequency, num)
        bucket = [[] for _ in range(len(nums) + 1)]
        for num, freq in numlist.items():
            bucket[freq].append(num)
        
        result=[]
        for freq in range(len(nums), 0, -1):
            for num in bucket[freq]:
                result.append(num)
                if len(result) == k:
                    return result