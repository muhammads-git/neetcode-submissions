class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        wholeGroup = []
        seen_indexes = []
        currentGroup = []

        for i in range(len(strs)):
            if i in seen_indexes:
                continue
            # act
            currentGroup = [strs[i]] # sublist
            seen_indexes.append(i) # add this index to seen list [0]

            # loop through each after that 
            for j in range(i+1,len(strs)):
                if sorted(strs[i]) == sorted(strs[j]):
                    currentGroup.append(strs[j])
                    seen_indexes.append(j)
            wholeGroup.append(currentGroup)
        return wholeGroup