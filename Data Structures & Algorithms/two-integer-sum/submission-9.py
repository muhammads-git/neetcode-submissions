class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # hashmap solution
        hash_map = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hash_map:
                return [hash_map[diff],i]
            hash_map[n] = i # save difference in dict with index
        return []
        # sorting
        # create a copy of a list
        # new_list = nums.copy()
        # for i in range(len(new_list)):
        #     for j in range(i+1,len(new_list)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
        #         elif nums[i]+nums[j] > target:
        #             i += 1
        #         elif nums[i]+nums[j] < target:
        #             j -= 1
        # return []


        # brute force solution

        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
        # return []