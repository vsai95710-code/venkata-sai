class Solution(object):
    def reverse(self, x):
        MAX_INT = 2147483647  # 2^31 - 1
        
        sign = -1 if x < 0 else 1
        x = abs(x)
        res = 0
        
        while x != 0:
            digit = x % 10
            x //= 10
            
            # Check for 32-bit overflow before updating res
            if res > MAX_INT // 10 or (res == MAX_INT // 10 and digit > 7):
                return 0
                
            res = res * 10 + digit
            
        return sign * res
