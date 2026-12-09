class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        k_elem = [[] for _ in range(len(nums)+1)]

        res = []

        for num in nums:
            freq[num] += 1
        
        for num, freq in freq.items():
            k_elem[freq].append(num)
        
        for i in range(len(k_elem)-1, -1, -1):
            if k_elem[i]:
                res.extend(k_elem[i])
            if len(res) >= k:
                break

        
        return res
        

