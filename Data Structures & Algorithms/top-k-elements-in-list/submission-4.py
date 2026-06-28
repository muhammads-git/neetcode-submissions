class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # freq counting
        count = {}
        for n in nums:
            count[n] = 1 + count.get(n,0)

        # sort by freq
        sortedNum = sorted(count.keys(), key=lambda x:count[x], reverse=True)
        return sortedNum[:k]