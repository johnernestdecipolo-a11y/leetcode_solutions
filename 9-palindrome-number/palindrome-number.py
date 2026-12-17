class Solution:
    def isPalindrome(self, x: int) -> bool:
        reverse = ""
        s = str(x)
        for i in range(len(s) -1, -1, -1):
            reverse += s[i]
        if reverse == s:
            return True
        else:
            return False