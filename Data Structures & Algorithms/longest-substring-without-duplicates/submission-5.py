class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l = 0
        r = 0
        longest = 0

        while r < len(s):
            if s[r] not in seen:
                seen.add(s[r])
                longest = max(longest, len(seen))
                r += 1
            else:
                while s[r] in seen:
                    seen.remove(s[l])
                    l += 1
        return longest