class Solution:
  def longestConsecutive(self, nums: List[int]) -> int:
    # add to set. remove duplicates
    unique = set(nums)
    max_streak = 0
    # iterate throught array
    for num in unique:
      if (num - 1) not in unique:
        curr_seq = 1
        i = 1
        while num + i in unique:
          print(num + i)
          curr_seq += 1
          i += 1
        # print(curr_streak)
        max_streak = max(curr_seq, max_streak)
    # check whether curr - 1 exists in array
    return max_streak
