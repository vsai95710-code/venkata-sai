class Solution(object):
    def multiply(self, num1, num2):
        if num1 == "0" or num2 == "0":
            return "0"
        
        m, n = len(num1), len(num2)
        res = [0] * (m + n)
        
        # Multiply each digit from right to left
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                mul = (ord(num1[i]) - ord('0')) * (ord(num2[j]) - ord('0'))
                p1, p2 = i + j, i + j + 1
                
                # Add product to existing value at p2 and handle carry into p1
                total = mul + res[p2]
                res[p2] = total % 10
                res[p1] += total // 10
                
        # Skip any leading zero and convert digits back to string
        start = 1 if res[0] == 0 else 0
        return "".join(str(digit) for digit in res[start:])
