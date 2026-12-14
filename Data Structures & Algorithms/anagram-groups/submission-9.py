class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for s in strs:
            freq = [0] * 26
            for ch in s:
                freq[ord(ch) - ord('a')] += 1
            key = tuple(freq)
            if key in groups:
                groups[key].append(s)
            else:
                groups[key] = [s]
        return [groups[key] for key in groups]