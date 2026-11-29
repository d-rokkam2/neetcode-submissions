class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter = defaultdict(int)

        if len(s) != len(t):
            return False

        for c1, c2 in zip(s, t):
            counter[c1] += 1
            counter[c2] -= 1

        for key in counter:
            if counter[key] != 0:
                return False

        return True
        