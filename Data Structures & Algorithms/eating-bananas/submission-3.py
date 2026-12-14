class Solution:
    def is_fast_enough(self, bananas_per_hour, piles, time_limit_in_hours):
        k = bananas_per_hour
        time_required_in_hours = sum(
            (p + k - 1) // k # any remainder of p // k adds 1 hour
            for p in piles
        )
        return time_required_in_hours <= time_limit_in_hours


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
       lo = 1
       hi = 1_000_000_000
       while lo < hi:
        mid = lo + (hi - lo) // 2
        if self.is_fast_enough(mid, piles, h):
            hi = mid
        else:
            lo = mid + 1
       return lo