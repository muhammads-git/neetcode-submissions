class Solution:
    def twoSum(self,nums: List[int], target: int):
        # sorted 
        seen = {}
        for i, digit in enumerate(nums):
            comp = target - digit
            if comp in seen:
                return [seen[comp], i]
            else:
                seen[digit] = i