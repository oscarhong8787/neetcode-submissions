class Solution:
    def isPalindrome(self, s: str) -> bool:
        #use i to compare j
        #skip non-alphanumeric characters and ignore case

        i=0
        j=len(s)-1
        while i<j:
            #check if it's alphanumeric characters
            if ord(s[i])<48 or ord(s[i])>57 and ord(s[i])<65 or ord(s[i])>90 and ord(s[i])<97 or ord(s[i])>122:
                i+=1
                continue
            if ord(s[j])<48 or ord(s[j])>57 and ord(s[j])<65 or ord(s[j])>90 and ord(s[j])<97 or ord(s[j])>122:
                j-=1
                continue

            left = ord(s[i])
            right = ord(s[j])
            #uppercase -> lowercase
            if left>64 and left<91:
                    left+=32
            if right>64 and right<91:
                    right+=32
                
            if left != right: return False
            else:
                i+=1
                j-=1
        
        return True