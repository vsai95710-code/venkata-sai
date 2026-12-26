class Solution(object):
    def longestValidParentheses(self, s):
        stack = [-1]
        max_len = 0
        
        for i, char in enumerate(s):
            if char == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    # Current ')' has no matching '('; update boundary index
                    stack.append(i)
                else:
                    # Valid substring spans from after the last unmatched index to i
                    max_len = max(max_len, i - stack[-1])
                    
        return max_len
