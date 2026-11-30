class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums: number[], target: number): number[] {
        const prevMap = new Map<number, number>();

        for (let i = 0; i < nums.length; i++) {
            const current = nums[i];
            const completent = target - current;

            if (prevMap.has(completent)) {
                return current < completent
                    ? [i, prevMap.get(completent)]
                    : [prevMap.get(completent), i];
            }

            prevMap.set(current, i);
        }
    }
}
