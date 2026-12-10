class Solution:
  def longestConsecutive(self, nums: List[int]) -> int:
    # remove duplicates
    # sort
    # iterate through array
    # check that current is 1 greater than prev
    # track max consec
    # track current consec
    # if current consec > max_consec, replace max_consex
    # if consec stopped, reset curr consec

    # add to set. remove duplicates
    unique = set(nums)
    # track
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
