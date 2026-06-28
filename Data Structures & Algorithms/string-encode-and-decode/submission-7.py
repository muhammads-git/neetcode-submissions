class Solution:

    def encode(self, strs: List[str]) -> str:
        newStr = ''
        for s in strs:
            newStr += str(len(s)) + '#' + s
        return newStr


    def decode(self, s: str) -> List[str]:

        if not s:
            return []

        res = []
        i = 0

        while i < len(s):
            j = i 
            while s[j] != '#':
                j += 1
            sizes = int(s[i:j])

            i = j + 1
            j = i + sizes

            res.append(s[i : j ])
            i = j
        return res
