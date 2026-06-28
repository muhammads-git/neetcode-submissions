class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # pattern: frequency counting
        if len(s) != len(t):
            return False

        countS = {}
        countT = {}

        for e in s:
            if e in countS:
                countS[e] += 1
            else:
                countS[e] = 1
        
        for e in t:
            if e in countT:
                countT[e] += 1
            else:
                countT[e] = 1
        if countS == countT:
            return True
        else:
            return False

