class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def total_contribution(is_max: bool) -> int:
            stack: list[int] = []
            total = 0
            sentinel = float("inf") if is_max else float("-inf")

            for i in range(n + 1):
                cur = nums[i] if i < n else sentinel
                while stack and (
                    nums[stack[-1]] <= cur if is_max else nums[stack[-1]] >= cur
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)

            return total

        return total_contribution(True) - total_contribution(False)