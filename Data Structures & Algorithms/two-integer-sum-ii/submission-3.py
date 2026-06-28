class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        for i in range(len(numbers)):
            for j in range(i + 1, len(numbers)):
                
                if numbers[i] + numbers[j] == target:
                    return [i + 1 , j + 1]
                
        return []

        # hashmap
        # setNum = set(numbers)
        # for i in range(len(numbers)):
        #     complement = target - numbers[i]
        #     if complement in setNum:
        #         return [numbers[i], complement]
        # return []
        