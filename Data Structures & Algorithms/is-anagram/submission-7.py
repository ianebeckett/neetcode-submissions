class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       count = {} 
       for ch in s:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1
       for ch in t:
        if ch in count:
            count[ch] -= 1
            if count[ch] == 0:
                count.pop(ch)
        else:
            return False

       return len(count) == 0