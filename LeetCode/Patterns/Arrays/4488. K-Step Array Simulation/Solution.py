class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        curr = list(nums)

        for _ in range(k):
            updated = list(curr)
            for i in range(n):
                if i > 0 and curr[i] > curr[i - 1]:
                    updated[i] += 1
                if i < n - 1 and curr[i] <= curr[i + 1]:
                    updated[i] -= 1
            curr = updated

        return curr