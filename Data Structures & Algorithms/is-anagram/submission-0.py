class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Make s and t into hash tables of their characters
        s_dict = {}
        t_dict = {}
        for char in s:
            if char in s_dict:
                s_dict[char] += 1
            else:
                s_dict[char] = 1
        for char in t:
            if char in t_dict:
                t_dict[char] += 1
            else:
                t_dict[char] = 1
        # compare s and t
        if s_dict == t_dict:
            return True
        else:
            return False