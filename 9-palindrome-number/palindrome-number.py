class Solution(object):
    def isPalindrome(self, x):
        # Negative numbers and numbers ending in 0 (except 0 itself) aren't palindromes
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
            
        reverted_half = 0
        while x > reverted_half:
            reverted_half = reverted_half * 10 + (x % 10)
            x //= 10
            
        # Check exact match (even length) or ignore middle digit (odd length)
        return x == reverted_half or x == reverted_half // 10
