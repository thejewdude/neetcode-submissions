class Solution {
    public int[] twoSum(int[] nums, int target) {
        var prevMap = new HashMap<Integer, Integer>();

        for (var i = 0; i < nums.length; i++) {
            var current = nums[i];
            var complement = target - current;

            if (prevMap.containsKey(complement)) {
                return i < prevMap.get(complement) ? new int[] {i, prevMap.get(complement)}
                                                   : new int[] {prevMap.get(complement), i};
            }

            prevMap.put(current, i);
        }

        return new int[] {};
    }
}
