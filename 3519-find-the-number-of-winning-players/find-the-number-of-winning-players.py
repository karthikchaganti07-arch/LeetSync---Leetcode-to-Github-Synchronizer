class Solution:
    def winningPlayerCount(self, n: int, pick: List[List[int]]) -> int:
        s=set()
        for player,color in pick:
            if pick.count([player,color]) > player:
                s.add(player)
        return len(s)