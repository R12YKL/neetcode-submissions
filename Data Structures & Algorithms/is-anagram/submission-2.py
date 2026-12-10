class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        x = len(s)
        y = len(t)

        if (x != y):
            return False
        
        arr_s = list(s)
        arr_t = list(t)

        arr_s.sort()
        arr_t.sort()

        return arr_s == arr_t