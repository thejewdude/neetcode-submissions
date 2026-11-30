class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s: string, t: string): boolean {
        if (s.length !== t.length) return false;

        const countS: Record<string, number> = {};
        const countT: Record<string, number> = {};

        for (let i = 0; i < s.length; i++) {
            countS[s.at(i)] = (countS[s.at(i)] ?? 0) + 1;
            countT[t.at(i)] = (countT[t.at(i)] ?? 0) + 1;
        }

        for (const [key, value] of Object.entries(countS)) {
            if (value !== countT[key]) return false;
        }

        return true;
    }
}
