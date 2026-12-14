class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
       # create map anagram : list(anagrams) 
       anagram_group = {}
       for s in strs:
        key = "".join(sorted(s))
        if key in anagram_group:
            anagram_group[key].append(s)
        else:
            anagram_group[key] = [s]

       return list(anagram_group.values())