class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # keep a set of all freq arrays to track seen
        seen = set()
        # keep dict -> key: freq arr of group, val: 
        # list of all strs in this group of anagrams
        groups = {}


        for s in strs:
            # create freq array for each str 
            freq_arr = [0] * 26

            for ch in s:
                freq_arr[ord(ch) - ord('a')] += 1

            key = tuple(freq_arr)

            # check if this freq_arr is in seen
            if key not in groups:
                groups[key] = []

            groups[key].append(s)

        return list(groups.values())       