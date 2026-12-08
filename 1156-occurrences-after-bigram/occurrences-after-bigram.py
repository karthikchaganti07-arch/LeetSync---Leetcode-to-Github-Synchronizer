class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> list[str]:
        r=[]
        words=text.split()
        for i in range(len(words)-2):
            if words[i]==first and words[i+1]==second:
                r.append(words[i+2])
        return r