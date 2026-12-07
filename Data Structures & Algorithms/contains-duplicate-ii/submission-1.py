class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        """Sliding window problerm
        1. approach 1 we could sort the array and take each pair since 
        they could be write next to each other. Sorting wony wr we need to know the indices. Sliding window + set. The problem is asking us to there is a. we expad the right pointer and this wll always be bigger than i. as we move the right pointer we add to a map the value and its index. If w encounter the value again we check if rigt - left is <= k. if it is we have found a match and we are done"""

        seen = defaultdict(int)
        for j,right in enumerate(nums):
            if right in seen:
                if j - seen[right] <= k:
                    return True
            seen[right] = j
            
        
        return False

        

        