class Solution(object):
    def fullJustify(self, words, maxWidth):
        res = []
        curr_line = []
        num_of_letters = 0
        
        for word in words:
            if num_of_letters + len(word) + len(curr_line) > maxWidth:
                total_spaces = maxWidth - num_of_letters
                gaps = len(curr_line) - 1
                
                if gaps == 0:
                    res.append(curr_line[0] + ' ' * total_spaces)
                else:
                    spaces_per_gap = total_spaces // gaps
                    extra_spaces = total_spaces % gaps
                    
                    line_str = []
                    for i in range(gaps):
                        line_str.append(curr_line[i])
                        spaces = spaces_per_gap + (1 if i < extra_spaces else 0)
                        line_str.append(' ' * spaces)
                    line_str.append(curr_line[-1])
                    res.append("".join(line_str))
                
                curr_line = []
                num_of_letters = 0
            
            curr_line.append(word)
            num_of_letters += len(word)
            
        last_line = " ".join(curr_line)
        res.append(last_line + ' ' * (maxWidth - len(last_line)))
        
        return res
