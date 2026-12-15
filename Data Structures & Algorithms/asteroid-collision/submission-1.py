class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        
        res = []

        for a in asteroids:

            if a < 0:
                destroyed = False
                thisa = abs(a)
                while not destroyed and len(res) > 0 and res[-1] > 0:
                    colla = abs(res[-1])
                    if thisa > colla:
                        res.pop()
                    elif thisa == colla:
                        res.pop()
                        destroyed = True
                    else:
                        destroyed = True
                if not destroyed:
                    res.append(a)
            else:
                res.append(a)
        
        return res
        