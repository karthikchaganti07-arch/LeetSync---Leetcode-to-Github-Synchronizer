class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        valid = {(old, new) for old, new in mappings}
        for i in range(len(s) - len(sub) + 1):
            for j in range(len(sub)):
                if s[i + j] != sub[j] and (sub[j], s[i + j]) not in valid:
                    break
            else:
                return True
        return False