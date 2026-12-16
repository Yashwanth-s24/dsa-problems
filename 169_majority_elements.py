class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = {}

        for num in nums :
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        
        n = len(nums)

        for num, frequency in count.items():
            if frequency > n/2:
                return num