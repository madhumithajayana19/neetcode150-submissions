class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # suffix_prod=[1]*len(nums)
        suffix_prod=1
        output=[1]*len(nums)
        for i in range(len(nums)-1):
            output[i+1]=output[i]*nums[i]
        for i in range(len(nums)-1,0,-1):
            suffix_prod*=nums[i]
            output[i-1]*=suffix_prod
        return output