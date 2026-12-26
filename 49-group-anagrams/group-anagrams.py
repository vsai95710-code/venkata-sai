from collections import defaultdict

class Solution(object):
    def groupAnagrams(self, strs):
        anagram_map = defaultdict(list)
        
        for s in strs:
            # Sorting characters produces an identical canonical key for all anagrams
            key = tuple(sorted(s))
            anagram_map[key].append(s)
            
        return list(anagram_map.values())
