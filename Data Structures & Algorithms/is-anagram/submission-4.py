class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # pattern: frequency counting
        if len(s) != len(t):
            return False

        countS, countT = {},{}
        for i in range(len(s)):
            charS = s[i]
            charT = t[i]

            if charS in countS:
                countS[charS] += 1 
            else:
                countS[charS] = 1
            
            if charT in countT:
                countT[charT] += 1
            else:
                countT[charT] = 1

        if countS == countT:
            return True
        else:
            return False
