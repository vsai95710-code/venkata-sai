class Solution(object):
    def divide(self, dividend, divisor):
        MAX_INT = 2147483647   # 2^31 - 1
        MIN_INT = -2147483648  # -2^31
        
        # Handle the single 32-bit overflow case
        if dividend == MIN_INT and divisor == -1:
            return MAX_INT
        
        # Determine if the final quotient should be negative
        negative = (dividend < 0) ^ (divisor < 0)
        
        # Work with positive magnitudes
        a, b = abs(dividend), abs(divisor)
        quotient = 0
        
        # Subtract the largest doubled divisor from the remaining dividend
        while a >= b:
            temp_divisor = b
            multiple = 1
            while a >= (temp_divisor << 1):
                temp_divisor <<= 1
                multiple <<= 1
            a -= temp_divisor
            quotient += multiple
            
        return -quotient if negative else quotient
