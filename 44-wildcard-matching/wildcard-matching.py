class Solution(object):
    def isMatch(self, s, p):
        s_idx, p_idx = 0, 0
        star_idx = -1
        match_idx = 0
        
        while s_idx < len(s):
            # 1. Exact character match or '?' wildcard: advance both pointers
            if p_idx < len(p) and (p[p_idx] == '?' or p[p_idx] == s[s_idx]):
                s_idx += 1
                p_idx += 1
            # 2. '*' wildcard: record its position and try matching empty sequence first
            elif p_idx < len(p) and p[p_idx] == '*':
                star_idx = p_idx
                match_idx = s_idx
                p_idx += 1
            # 3. Mismatch, but we saw a previous '*': backtrack and let '*' absorb one more char
            elif star_idx != -1:
                p_idx = star_idx + 1
                match_idx += 1
                s_idx = match_idx
            # 4. Mismatch with no '*' to fall back on
            else:
                return False
                
        # Consume any trailing '*' in pattern p
        while p_idx < len(p) and p[p_idx] == '*':
            p_idx += 1
            
        return p_idx == len(p)
