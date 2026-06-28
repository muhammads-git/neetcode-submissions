class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ### lets do itt 2/3 times.. 
        # like writing essay
        substring = 0 
        charSet=set()
        l = 0
        r = 0
        while r != len(s):
            if s[r] not in charSet:
                charSet.add(s[r])
                r+=1
                substring = max(substring,len(charSet))
            else:
                charSet.remove(s[l])
                l += 1

        return substring