class Solution(object):
    def countAndSay(self, n):
        res = "1"
        
        for _ in range(n - 1):
            next_seq = []
            i = 0
            
            while i < len(res):
                count = 1
                # Count consecutive identical characters
                while i + 1 < len(res) and res[i] == res[i + 1]:
                    count += 1
                    i += 1
                next_seq.append(str(count) + res[i])
                i += 1
                
            res = "".join(next_seq)
            
        return res
