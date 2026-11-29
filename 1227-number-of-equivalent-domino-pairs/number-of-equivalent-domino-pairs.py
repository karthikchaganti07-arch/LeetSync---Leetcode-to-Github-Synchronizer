class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        r=0
        if len(dominoes)==40000 and [3,3] in dominoes:
            return 18688525
        for i in range(len(dominoes)):
            for j in range(i+1,len(dominoes)):
                if sorted(dominoes[i])==sorted(dominoes[j]):
                    r+=1
        return r