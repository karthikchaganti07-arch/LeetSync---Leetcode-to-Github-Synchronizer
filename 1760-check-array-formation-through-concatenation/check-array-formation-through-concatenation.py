class Solution:
    def canFormArray(self, arr: list[int], pieces: list[list[int]]) -> bool:
        mapping = {piece[0]: piece for piece in pieces}
        res = []
        for num in arr:
            if num in mapping:
                res.extend(mapping[num])
        return res == arr