class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_s = defaultdict(int)
        seen_t = defaultdict(int)

        for c in s:
            seen_s[c] += 1
        for c in t:
            seen_t[c] += 1
        
        return seen_s == seen_t
        