class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        result = []

        for i in range(len(nums) - k+1):
            maximum = max(nums[i:i+k])
            result.append(maximum)
        
        return result