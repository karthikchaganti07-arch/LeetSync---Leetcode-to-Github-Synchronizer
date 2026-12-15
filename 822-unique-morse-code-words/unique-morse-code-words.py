class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        l=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        s=set()
        for i in words:
            r=""
            for j in i:
                r+=l[(ord(j)-97)]
            s.add(r)
        return len(s)