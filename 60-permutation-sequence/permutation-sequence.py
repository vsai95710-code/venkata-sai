class Solution(object):
    def getPermutation(self, n, k):
        numbers = [str(i) for i in range(1, n + 1)]
        k -= 1
        result = []

        fact = 1
        for i in range(1, n):
            fact *= i

        for i in range(n - 1, -1, -1):
            index = k // fact
            result.append(numbers.pop(index))
            k %= fact
            if i > 0:
                fact //= i

        return "".join(result)
