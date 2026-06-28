class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        freq = [[] for i in range(len(nums) + 1)]
        for n in nums:
            if n in counts:
                counts[n] += 1
            else:
                counts[n] = 1
        
        # frequennt

        for n, c in counts.items():
            freq[c].append(n)
        
        res = []
        # reverse loop
        for i in range(len(freq) -1,-1,-1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
    

            
       



