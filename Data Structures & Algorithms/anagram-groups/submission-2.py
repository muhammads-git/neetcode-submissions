class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # {
        #     "key": ["values"],
        #     "key": ["values"]
        # }

        # find anagram
        # group them into sublist

        group = {}
        for item in strs:
            key = ''.join(sorted(item)) # back to string [''] back ""
            if key in group:
                group[key].append(item)
            else:
                group[key] =[item]
        return list(group.values())