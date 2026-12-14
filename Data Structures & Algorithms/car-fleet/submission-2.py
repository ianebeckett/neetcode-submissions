class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_speed = sorted(zip(position, speed), reverse=True)
        fleets = 0
        fleet_time = -1
        for i, pos_speed_i in enumerate(pos_speed):
            pos, speed = pos_speed_i
            finished_at = (target - pos) / speed
            if finished_at > fleet_time:
                fleets += 1
                fleet_time = finished_at
        return fleets