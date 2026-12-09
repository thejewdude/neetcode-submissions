class Solution:
  def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    counts = list(Counter(nums).items())
    return [group[0] for group in sorted(counts, reverse=True, key=lambda x: x[1])][:k]
