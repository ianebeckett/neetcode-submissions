class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # s - cat
        # t - cats
        # if s > t then count will not be empty
        # if s < t then some ch in s will not be in count
        count = {}
        for ch in s:
            if ch in count:
                count[ch] += 1 
            else:
                count[ch] = 1
        for ch in t:
            if ch not in count:
                return False
            count[ch] -= 1
            if count[ch] == 0:
                count.pop(ch)
        # 's' leftover from 'cats'
        return len(count) == 0