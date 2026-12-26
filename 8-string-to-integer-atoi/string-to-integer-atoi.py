class Solution(object):
    def myAtoi(self, s):
        MAX_INT = 2147483647   # 2^31 - 1
        MIN_INT = -2147483648  # -2^31
        
        n = len(s)
        i = 0
        
        # 1. Ignore leading whitespace
        while i < n and s[i] == ' ':
            i += 1
            
        # 2. Check optional sign
        sign = 1
        if i < n and (s[i] == '+' or s[i] == '-'):
            if s[i] == '-':
                sign = -1
            i += 1
            
        # 3. Convert digits and handle overflow
        res = 0
        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')
            
            # Check for 32-bit overflow before updating res
            if res > MAX_INT // 10 or (res == MAX_INT // 10 and digit > 7):
                return MAX_INT if sign == 1 else MIN_INT
                
            res = res * 10 + digit
            i += 1
            
        return sign * res
