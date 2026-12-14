class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #dictionary mp for storing the location of firstly appeared letter
        #mp: (letter: location)
        mp = {}
        l=0
        longest = 0
        for r in range(len(s)):
            if s[r] in mp.keys():
                l = max(mp[s[r]]+1, l)
            mp[s[r]]=r
            longest = max(longest, r-l+1)
        return longest