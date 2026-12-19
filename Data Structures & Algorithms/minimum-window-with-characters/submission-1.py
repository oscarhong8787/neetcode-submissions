class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": return ""
        #frequency map
        countT={}
        for c in t:
            countT[c] = 1 + countT.get(c, 0)
        #record the frequency of current window
        window={}
        have=0
        #distinct number of chars
        need=len(countT)
        res=[-1, -1]
        resLen = float("infinity")
        
        l=0
        for r in range(len(s)):
            #get the char and add it to the window map
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            #if char is the target one and the number is exact what we want
            if c in countT and window[c] == countT[c]:
                have+=1
            #while the window is valid
            while have==need:
                #update the length if it's smaller than the original one
                if r-l+1 < resLen:
                    res = [l, r]
                    resLen = r-l+1
                #adjust the frequency
                window[s[l]]-=1
                #adjust have if needed
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have-=1
                #move the l pointer
                l+=1
        
        l, r = res
        return s[l:r+1] if resLen != float("infinity") else ""
        