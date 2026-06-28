class Solution:
    def hasDuplicate(self,nums: List[int])-> bool:
        # lets try 
        # solving by hashmap
        seen = set()
        for n in nums:
            if n in seen:
                return True
            seen.add(n)
        return False
        