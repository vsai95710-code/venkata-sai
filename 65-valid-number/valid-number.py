class Solution(object):
    def isNumber(self, s):
        seen_digit = False
        seen_dot = False
        seen_exponent = False

        for i, char in enumerate(s):
            if char.isdigit():
                seen_digit = True
            elif char in ['+', '-']:
                # Sign is only allowed at index 0 or right after 'e'/'E'
                if i > 0 and s[i - 1] not in ['e', 'E']:
                    return False
            elif char == '.':
                # Dot is not allowed after another dot or after an exponent
                if seen_dot or seen_exponent:
                    return False
                seen_dot = True
            elif char in ['e', 'E']:
                # Exponent requires a preceding digit and no prior exponent
                if seen_exponent or not seen_digit:
                    return False
                seen_exponent = True
                seen_digit = False  # Reset to ensure digits follow the exponent
            else:
                return False

        return seen_digit
