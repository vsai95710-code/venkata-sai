from collections import Counter

class Solution(object):
    def findSubstring(self, s, words):
        if not s or not words:
            return []
        
        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        n = len(s)
        
        if n < total_len:
            return []
        
        word_count = Counter(words)
        res = []
        
        # Run a sliding window starting from each possible offset within a word length
        for i in range(word_len):
            left = i
            right = i
            current_count = Counter()
            words_used = 0
            
            while right + word_len <= n:
                word = s[right:right + word_len]
                right += word_len
                
                if word in word_count:
                    current_count[word] += 1
                    words_used += 1
                    
                    # Shrink window from the left if we have more occurrences of `word` than needed
                    while current_count[word] > word_count[word]:
                        left_word = s[left:left + word_len]
                        current_count[left_word] -= 1
                        words_used -= 1
                        left += word_len
                        
                    # Valid concatenated substring found
                    if words_used == num_words:
                        res.append(left)
                else:
                    # Reset window completely on an invalid word
                    current_count.clear()
                    words_used = 0
                    left = right
                    
        return res
