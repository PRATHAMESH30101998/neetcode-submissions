class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        result = []
        
        for id, val in enumerate(nums):
            diff = target - val
            if diff in seen:
                return[seen[diff],id]
            seen[val] = id
        return []