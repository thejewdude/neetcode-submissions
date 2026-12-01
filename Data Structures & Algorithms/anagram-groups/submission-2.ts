class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs: string[]): string[][] {
        const count: Record<string, string[]> = {};

        // loop over array
        for (let str of strs) {
            const alphabet: number[] = Array(26).fill(0);
            // // is there a better way to fill this?
            // for (let i = 0; i < 26; i++) {
            //     alphabet.push(0);
            // }

            // for each string compute is key based on the alphabet array
            for (let i = 0; i < str.length; i++) {
                // does this actually give me the number?
                // console.log({ char: str[i], code: str.charCodeAt(i) });
                alphabet[str.charCodeAt(i) - 97] = (alphabet[str.charCodeAt(i) - 97] ?? 0) + 1;
            }

            const key = alphabet.join("#");

            // dont love that concat is another iteration
            count[key] = count[key]?.concat(str) ?? [str];
        }

        return Object.values(count);
    }
}
