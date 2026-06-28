class Solution:

    def encode(self, strs: List[str]) -> str:
        newStr = ''
        for s in strs:
            newStr += str(len(s))
            newStr += '#'
            newStr += s
        return newStr

    def decode(self, s: str) -> List[str]:
        " decode..."
        res = []
        i = 0
        if not s:
            return []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            size = int(s[i:j])
            i = j + 1
            j = i + size
            res.append(s[i:j])
            i = j

        return res
