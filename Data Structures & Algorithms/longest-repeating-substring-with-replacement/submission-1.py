from collections import defaultdict;

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_len = 0
        i = 0
        count = defaultdict(int)
        for j in range(len(s)):
            count[s[j]] += 1
            while i < len(s) and j - i + 1 - max(count.values()) > k:
                count[s[i]] -= 1
                i += 1
            max_len = max(max_len, j - i + 1)
        return max_len