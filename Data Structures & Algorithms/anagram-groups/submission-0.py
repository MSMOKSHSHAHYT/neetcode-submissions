class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for word in strs:
            freq = [0] * 26
            for letter in word:
                freq[ord(letter) - ord('a')] += 1
            f = tuple(freq)
            seen.setdefault(f, []).append(word)
        return list(seen.values())