class Solution(object):
    def letterCombinations(self, digits):
        if not digits:
            return []
        
        phone_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        
        res = []
        
        def backtrack(index, path):
            # Base case: current combination has the same length as digits
            if index == len(digits):
                res.append("".join(path))
                return
            
            # Explore all letters corresponding to the current digit
            possible_letters = phone_map[digits[index]]
            for letter in possible_letters:
                path.append(letter)
                backtrack(index + 1, path)
                path.pop()  # Backtrack to try the next letter
                
        backtrack(0, [])
        return res
