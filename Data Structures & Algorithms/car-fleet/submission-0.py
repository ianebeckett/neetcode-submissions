class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_speed = sorted(zip(position, speed), reverse=True)
        stack: list[tuple[int, int]] = []
        for i, pos_speed_i in enumerate(pos_speed):
            pos, speed = pos_speed_i
            finished_at = (target - pos) / speed
            if len(stack) == 0 or finished_at > stack[-1][1]:
                stack.append((i, finished_at))
        return len(stack)