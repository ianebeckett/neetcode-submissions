class Solution:
    ALPHABET_SIZE = 26
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for s in strs:
            group = [0] * self.ALPHABET_SIZE
            count = Counter(s)
            for ch, freq in count.items():
                group[ord(ch) - ord('a')] = freq
            key = tuple(group)
            if key not in anagrams:
                anagrams[key] = [s]
            else:
                anagrams[key].append(s)
        return list(anagrams.values())