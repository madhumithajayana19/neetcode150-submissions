class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        exclusive_prefix_products=[1]*n
        output=[1]*n
        suffix=1
        for i in range(1,n):
            exclusive_prefix_products[i]=exclusive_prefix_products[i-1]*nums[i-1]
        for i in range(n-1, -1, -1):
            output[i]=exclusive_prefix_products[i]*suffix
            suffix*=nums[i]
        return output