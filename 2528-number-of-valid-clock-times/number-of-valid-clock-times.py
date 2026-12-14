class Solution:
    def countTime(self, time: str) -> int:
        r=1
        if time[3]=='?':
            r*=6
        if time[4]=='?':
            r*=10
        if time[0]=='?' and time[1]=='?':
            return r*24
        if time[0]=='?':
            return r*3 if time[1]<'4' else r*2
        if time[1]=='?':
            return r*4 if time[0]=='2' else r*10
        return r