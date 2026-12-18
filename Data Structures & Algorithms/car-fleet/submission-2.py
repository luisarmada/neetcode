class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        # can calculate how many time steps cars need

        pairs = sorted(zip(position, speed), reverse = True)

        time = [(target - x[0])/x[1] for x in pairs]
        
        fleets = 1
        fastest = time[0]

        for t in time:

            if t > fastest:
                fleets += 1
                fastest = t
            
        return fleets