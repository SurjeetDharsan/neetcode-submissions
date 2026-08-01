class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_val = [ord(ch) for ch in s]
        t_val = [ord(ch) for ch in t]
        return sorted(s_val) == sorted(t_val)