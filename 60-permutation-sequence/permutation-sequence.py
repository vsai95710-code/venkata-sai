class Solution(object):
    def getPermutation(self, n, k):
        numbers = [str(i) for i in range(1, n + 1)]
        
        # Precompute factorials: fact[i] = i!
        fact = [1] * n
        for i in range(1, n):
            fact[i] = fact[i - 1] * i
            
        # Convert k to 0-based index
        k -= 1
        res = []
        
        for i in range(n - 1, -1, -1):
            # Determine which block of (i!) permutations k falls into
            idx = k // fact[i]
            res.append(numbers.pop(idx))
            k %= fact[i]
            
        return "".join(res)
