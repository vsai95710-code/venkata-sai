class Solution(object):
    def merge(self, intervals):
        # Sort intervals based on their start values
        intervals.sort(key=lambda x: x[0])
        
        merged = [intervals[0]]
        
        for current in intervals[1:]:
            last_end = merged[-1][1]
            
            # Overlap exists if current start <= previous end
            if current[0] <= last_end:
                merged[-1][1] = max(last_end, current[1])
            else:
                merged.append(current)
                
        return merged
