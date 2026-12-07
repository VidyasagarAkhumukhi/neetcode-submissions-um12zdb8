class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()

        if k < len(nums):
            return nums[k + 1] 
        else:
            return nums[k]