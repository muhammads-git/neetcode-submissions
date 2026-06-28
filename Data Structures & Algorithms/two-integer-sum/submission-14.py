class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # brute force solution
        # sorted sol
        # hashMap solution
        prevMap = {} # dict 
        # {
        #     0 ; 2,
        #     1 ; 3,
        #     3 ; 5
        # }

        for index, n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff],index]
            prevMap[n] = index
