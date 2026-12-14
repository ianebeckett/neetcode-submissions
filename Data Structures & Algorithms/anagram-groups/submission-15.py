class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
       group = defaultdict(list[str])
       for s in strs:

        key = [0] * 26 
        for ch in s:
            key[ord(ch) - ord('a')] += 1
        
        group[tuple(key)].append(s)

       return list(group.values())