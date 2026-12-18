class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        # can calculate how many time steps cars need

        pairs = sorted(zip(position, speed), reverse = True)
        
        fleets = 0
        fastest = 0

        for p, s in pairs:
            t = (target - p) / s

            if t > fastest:
                fleets += 1
                fastest = t
            
        return fleets