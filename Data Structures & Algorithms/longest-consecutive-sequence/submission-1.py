class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        best = 0
        for num in s:
            if num - 1 in s:
                continue
            x = num
            count = 0
            while x in s:
                x += 1
                count += 1
                if count > best:
                    best = count
        return best

