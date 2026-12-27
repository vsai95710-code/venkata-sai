from collections import Counter

class Solution(object):
    def minWindow(self, s, t):
        if not s or not t or len(s) < len(t):
            return ""
            
        need = Counter(t)
        window = {}
        
        required = len(need)
        formed = 0
        
        left = 0
        min_len = float('inf')
        res_start, res_end = 0, 0
        
        for right, char in enumerate(s):
            window[char] = window.get(char, 0) + 1
            
            if char in need and window[char] == need[char]:
                formed += 1
                
            while formed == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    res_start, res_end = left, right
                    
                left_char = s[left]
                window[left_char] -= 1
                if left_char in need and window[left_char] < need[left_char]:
                    formed -= 1
                left += 1
                
        return "" if min_len == float('inf') else s[res_start:res_end + 1]
