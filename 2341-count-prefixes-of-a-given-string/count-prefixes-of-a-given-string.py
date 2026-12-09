class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        c=0
        for i in words:
            n=len(i)
            if i==s[:n]:
                c+=1
        return c