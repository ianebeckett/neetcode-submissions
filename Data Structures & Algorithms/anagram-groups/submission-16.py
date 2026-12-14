class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = {}
        for s in strs:
            group = [0] * 26
            for c in s:
                group[ord(c) - ord('a')] += 1
            key = tuple(group)
            if key not in anagram:
                anagram[key] = []
            anagram[key].append(s)
        return list(anagram.values())