class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s: string, t: string): boolean {
        if (s.length !== t.length) return false;

        const sMap = new Map<string, number>();
        const tMap = new Map<string, number>();

        for (let i = 0; i < s.length; i++) {
            const sChar = s.at(i);
            if (sMap.has(sChar)) {
                sMap.set(sChar, sMap.get(sChar) + 1);
            } else {
                sMap.set(sChar, 1);
            }

            const tChar = t.at(i);
            if (tMap.has(tChar)) {
                tMap.set(tChar, tMap.get(tChar) + 1);
            } else {
                tMap.set(tChar, 1);
            }
        }

        for (const [key, value] of sMap) {
            if (value !== tMap.get(key)) return false;
        }

        return true;
    }
}
