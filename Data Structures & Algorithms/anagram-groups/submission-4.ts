class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs: string[]): string[][] {
        const count: Record<string, string[]> = {};

        for (let str of strs) {
            const alphabet: number[] = Array(26).fill(0);

            // for each string compute is key based on the alphabet array
            for (let c of str) {
                alphabet[c.charCodeAt(0) - "a".charCodeAt(0)] += 1;
            }
            const key = alphabet.join("#");

            if (!count[key]) count[key] = [];

            count[key].push(str);
        }

        return Object.values(count);
    }
}
