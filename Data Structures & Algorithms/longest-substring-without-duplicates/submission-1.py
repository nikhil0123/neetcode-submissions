class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        right=0
        length=0
        sett=set()
        for right in range(len(s)):
            while s[right] in sett:
                sett.remove(s[left])
                left+=1
            length=max(length,right+1-left)
            sett.add(s[right])
        return length
            