class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for j in range(len(nums)):
            i = target - nums[j]
            if target - nums[j] in seen:
                return [seen.get(i),j]
            seen[nums[j]] = j
            