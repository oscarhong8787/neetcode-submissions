class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #turn nums into hashed set
        #find the starting value where value-1 doesn't exist
        #keeping finding the consecutive number and update the length
        hashset = set(nums)
        longest = 0

        for num in hashset:
            if num-1 not in hashset:
                length = 1
                while num+length in hashset:
                    length +=1
                longest = max(longest, length)
        return longest