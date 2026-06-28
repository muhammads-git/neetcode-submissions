class Solution:
    def isPalindrome(self, s: str) -> bool:
        # brute force
        newStr = ''
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]

        # for i in range(len(s) -1,-1,-1):
            

        