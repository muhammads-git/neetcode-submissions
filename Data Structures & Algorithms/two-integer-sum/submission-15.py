class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Map = {}
        for index, n in enumerate(nums):
            diff = target - n
            if diff in Map:
                return [Map[diff],index]
            else:
                Map[n] = index
        return []