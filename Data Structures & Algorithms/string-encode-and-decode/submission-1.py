class Solution:

    def encode(self, strs: List[str]) -> str:
        #encodedstr = len + # + word
        encodedstr = ""
        for word in strs:
            encodedstr += str(len(word)) + "#" + word
        #example input ["Hello", "World"]
        #example output "5#Hello5#World"
        return encodedstr

    def decode(self, s: str) -> List[str]:
        listofwords = []
        i=0
        while i < len(s):
            j=i
            while s[j] != "#":
                j+=1
            size = s[i:j]
            i = j+1
            j = i+int(size)
            listofwords.append(s[i:j])
            i=j

        return listofwords