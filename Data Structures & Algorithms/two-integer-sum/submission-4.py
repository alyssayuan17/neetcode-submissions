class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # keep hashmap to store all val-index pairs 
        # we've seen 
        # if not in hashmap -> add curr and move to next 
        seen = {}
        for i, num in enumerate(nums):
            needed = target - num

            if needed in seen:
                return [seen[needed], i]
            
            seen[num] = i

        