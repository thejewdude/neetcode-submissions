class Solution:
  def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    grouped = defaultdict(list)

    for s in strs:
      s_sorted  = "".join(sorted(s))
      grouped[s_sorted].append(s)

    return [group for group in grouped.values()]
