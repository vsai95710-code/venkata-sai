class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        # Traverse from the last digit to the first
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            # Current digit is 9, so it becomes 0 and we carry 1 to the left
            digits[i] = 0

        # If all digits were 9 (e.g., [9, 9] -> [0, 0]), prepend 1
        return [1] + digits
