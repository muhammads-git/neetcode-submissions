class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        Smap = {}
        tmap = {}

        for i in range(len(s)):
            if s[i] in Smap:
                Smap[s[i]] += 1
            else:
                Smap[s[i]] = 1
        print(Smap)

        for i in range(len(t)):
            if t[i] in tmap:
                tmap[t[i]] += 1
            else:
                tmap[t[i]] = 1
        print(tmap)
        if Smap == tmap:
            return True
        else:
            return False


