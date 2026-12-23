class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        seen = set(nums)
        longest = 1
        for i in seen:
            if i-1 not in seen:
                length= 1
                next_i = i+1
                while next_i in seen:
                    length += 1
                    next_i += 1
                longest = max(longest, length)
        return longest