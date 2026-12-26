class Solution(object):
    def isValid(self, s):
        stack = []
        close_to_open = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        
        for char in s:
            # If it's a closing bracket
            if char in close_to_open:
                # Check if stack is non-empty and top matches the corresponding opening bracket
                if stack and stack[-1] == close_to_open[char]:
                    stack.pop()
                else:
                    return False
            else:
                # Push opening brackets onto the stack
                stack.append(char)
                
        # Valid only if all opening brackets have been closed
        return not stack
