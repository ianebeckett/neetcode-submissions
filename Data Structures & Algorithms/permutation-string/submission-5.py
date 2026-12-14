class Solution:

    def checkInclusion(self, s1: str, s2: str) -> bool:
        key = sorted(s1)
        for i in range(len(s2) - len(s1) + 1):
            j = i + len(s1)
            sub = s2[i:j]
            if sorted(sub) == key:
                return True
        return False

#        subs = (
#            s2[i : i + len(s1)]
#            for i in range(len(s2) - len(s1) + 1)
#        )
#
#        key = sorted(s1)
#        return any( ( 
#            sorted(sub) == key
#            for sub in subs
#        ) )
#