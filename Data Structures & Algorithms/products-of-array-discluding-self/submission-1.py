class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        output = []
        prefix = []
        suffix = []
        for i in range(len(nums)):
            if i != 0:
                product *= nums[i - 1]
            prefix.append(product)
        product = 1
        for i in range(len(nums) - 1, -1, -1):
            if i != len(nums) - 1:
                product *= nums[i + 1]
            suffix.append(product)
        suffix.reverse()
        for i in range(len(nums)):
            output.append(prefix[i] * suffix[i])
        return output