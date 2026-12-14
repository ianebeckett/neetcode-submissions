class Solution:

    def checkInclusion(self, s1: str, s2: str) -> bool:
        subs = (
            s2[i : i + len(s1)]
            for i in range(len(s2) - len(s1) + 1)
        )

        key = sorted(s1)
        return any( ( 
            sorted(sub) == key
            for sub in subs
        ) )
