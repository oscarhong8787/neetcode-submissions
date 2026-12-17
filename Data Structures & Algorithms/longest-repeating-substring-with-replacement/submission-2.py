class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #store all unique chars in a set
        charset = set(s)
        #count, l, size = 0
        size = 0
        #iterate char number times:
        #if it's the char, increase count by 1
        #check if window size - count <= k, if it's not, move l until it is and adjust count
        #update size = max(curr, max)
        for word in charset:
            count = l = 0
            for i in range(len(s)):
                if s[i] == word:
                    count+=1
                while i-l+1-count>k:
                    if s[l]==word:
                        count-=1
                    l+=1
                size = max(size, i-l+1)
        return size