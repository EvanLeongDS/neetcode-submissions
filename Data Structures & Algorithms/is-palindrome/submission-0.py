class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_s = ""

        for c in s:
            if c.isalnum():        # keep only letters and numbers
                cleaned_s += c.lower()
        cleaned_s == cleaned_s[::-1]
        print(cleaned_s)
        
        l = 0
        r = len(cleaned_s) - 1
        while l < r:
            if cleaned_s[l] != cleaned_s[r]:
                return False
            l += 1
            r -= 1
        return True