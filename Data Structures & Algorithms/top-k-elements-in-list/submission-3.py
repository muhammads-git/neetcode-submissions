class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #33
        # step 1 
        # count frequency
        counter = {}
        for n in nums:
            if n in counter:
                counter[n] += 1
            else:
                counter[n] = 1
        # sort by frequency
        sorted_by_freq = sorted(counter.keys(), key=lambda x:counter[x], reverse=True)
        return sorted_by_freq[:k]