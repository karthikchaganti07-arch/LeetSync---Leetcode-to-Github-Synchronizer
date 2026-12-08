from collections import defaultdict
from typing import List

class Solution:
    def circularGameLosers(self, n: int, k: int) -> List[int]:
        second = True
        d = defaultdict(int)
        i = 1
        turn = 1
        while second:
            d[i] += 1
            if d[i] == 2:
                second = False
                break
            i = (i - 1 + k * turn) % n + 1
            turn += 1
        return [i for i in range(1, n+1) if d[i] == 0]