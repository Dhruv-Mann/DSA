from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Time: O(n) - counting characters in both strings
        # Space: O(1) - Counter stores at most 26 unique characters (English letters)
        # Count character frequencies in both strings
        # Anagram if both have identical character counts
        return Counter(s) == Counter(t)


# Alternate solution - (manually counting)
# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(s) != len(t):
#             return False
#         # freq array, all initialized to 0
#         counts = [0] * 26
#         for char_s, char_t in zip(s, t): # take one letter from each string
#             # convert char into the respective number
#             counts[ord(char_s) - ord('a')] += 1
#             counts[ord(char_t) - ord('a')] -= 1
#         return all(count == 0 for count in counts)
# TIME - O(n)
# Space- O(1)