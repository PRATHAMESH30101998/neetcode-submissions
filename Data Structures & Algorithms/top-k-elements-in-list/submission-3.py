class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []
        seen = {}
        for i in nums:
            if i in seen:
                seen[i] += 1
            else:
                seen[i] = 1
        values = list(seen.items())
        values.sort(key=lambda x: x[1], reverse=True)
        result = []

        for i in range(0,k):
            result.append(values[i][0])
        return result