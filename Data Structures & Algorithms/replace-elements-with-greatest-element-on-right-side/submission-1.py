class Solution:
    def replaceElements(self, nums: List[int]) -> List[int]:
        max_i = -1
        for i in range(len(nums)-1, -1, -1):
            curr = nums[i]
            nums[i] = max_i
            if curr > max_i:
                max_i = curr

        
        return nums