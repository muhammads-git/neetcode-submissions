class Solution:
    def twoSum(self,nums: List[int], target: int):
        # sorted 
        sortedNums = sorted(nums)
        for i in range(len(sortedNums)):
            for j in range(i+1,len(sortedNums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
                # elif nums[i] + nums[j] < target:
                #     j += 1
                # elif nums[i] + nums[j] > target:
                #     i += 1 
        
            