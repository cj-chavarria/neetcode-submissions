class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        prefix, suffix = 1, 1
        pref_arr = []
        suff_arr = []

        for i in range(len(nums)):
            pref_arr.append(prefix)
            prefix *=  nums[i]

        for i in range(len(nums)-1, -1, -1):
            suff_arr.append(suffix)
            suffix *= nums[i]
        
        for i in range(len(nums)):
            prod = pref_arr[i] * suff_arr[-i - 1]
            res.append(prod)

        return res
            



        