class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        Bucket sorting.....
        freq = [[],[],[],[],[]]

        """
        

        counts = {}
        freq = [ [] for i in range(len(nums) + 1) ]
        # print(freq)/
        for i in range(len(nums)):
            if nums[i] in counts:
                counts[nums[i]] += 1
            else:
                counts[nums[i]] = 1

        for n,c in counts.items():
            freq[c].append(n)
        print(counts)
    
        res = []
        for i in range(len(freq)- 1, -1 ,-1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res


       



