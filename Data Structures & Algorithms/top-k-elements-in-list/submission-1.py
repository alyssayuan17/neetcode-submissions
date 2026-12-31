class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we want a way to keep track of how many counts
        # of each num there are
        # - start with a dict -> key = num, val = count
        # - transfer it into a bucket arr
        # - use a bucket -> index = count, val = list of 
        #   all nums with that count, empty if none 
        # - allow for easy access -> loop from back and 
        #   take first k nums 

        counts = {}

        for num in nums:
            if num in counts:
                # if in dict already -> incr count
                counts[num] += 1
            else:
                counts[num] = 1
        
        # transfer into a bucket arr -> list of lists
        # buckets[count] gives the index in bucket
        # -> append num to the list at that index
        buckets = [[] for _ in range(len(nums) + 1)]
        # in the worse case, one num makes the entire nums
        for num, count in counts.items():
            buckets[count].append(num)
        
        to_return = []
        # reverse loop through buckets, take first k 
        for count in range(len(buckets) - 1, 0, -1):
            # in each list in buckets, keep taking
            # until we hit k
            for num in buckets[count]:
                to_return.append(num)
                if len(to_return) == k:
                    return to_return
