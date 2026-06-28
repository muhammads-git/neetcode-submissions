class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ### lets do itt 2/3 times.. 
        # like writing essay
        res = 0


        l = 0
        r = 0
        charSet = set()
        while r != len(s):
            if s[r] not in charSet:
                charSet.add(s[r])
                r += 1
                res = max(res,len(charSet))
            else:
                charSet.remove(s[l])
                l += 1
        return res

