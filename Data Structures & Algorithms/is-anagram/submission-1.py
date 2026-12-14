class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       # read s into freq map
       # subtract from freq when key char found in t
       # if 1, pop
       # check map empty
       frequency = {}
       for ch in s:
        if ch in frequency:
            frequency[ch] += 1
        else:
            frequency[ch] = 1
       for ch in t:
        if ch in frequency:
            frequency[ch] -= 1
            if frequency[ch] == 0:
                frequency.pop(ch)
        else: 
            return False
       return len(frequency) == 0