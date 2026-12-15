class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        c=0
        for i in coordinates:
            if i.isalpha():
                c+=ord(i)
            else:
                c+=int(i)
        return True if c%2!=0 else False