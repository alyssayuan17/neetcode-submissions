class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        def count_chars(text) -> dict[str, int]:
            counts = {}
            for char in text:
                counts[char] = counts.get(char, 0) + 1
            return counts
        
        return count_chars(s) == count_chars(t)
        