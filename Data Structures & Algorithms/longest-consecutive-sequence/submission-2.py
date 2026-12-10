class Solution:
  def longestConsecutive(self, nums: List[int]) -> int:
    # add to set. remove duplicates
    unique = set(nums)
    max_streak = 0

    for num in unique:
      if (num - 1) not in unique:
        curr_length = 1

        while num + curr_length in unique:
          curr_length += 1

        max_streak = max(curr_length, max_streak)

    return max_streak
