class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        suffix_prod=[1]*len(nums)
        output=[1]*len(nums)
        for i in range(len(nums)-1):
            output[i+1]=output[i]*nums[i]
        for i in range(len(nums)-1,-1,-1):
            suffix_prod[i-1]=suffix_prod[i]*nums[i]
            output[i]*=suffix_prod[i]
        return output