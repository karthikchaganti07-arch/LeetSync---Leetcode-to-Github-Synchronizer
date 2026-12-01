class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        r="abcdefghijklmnopqrstuvwxyz"
        for i in r:
            if i not in sentence:
                return False
        return True