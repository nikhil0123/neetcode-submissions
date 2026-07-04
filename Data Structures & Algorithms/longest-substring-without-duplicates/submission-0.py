class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hash_set=set()
        maxx=0
        l=0
        r=0
        for r in range (len(s)):
            while s[r] in hash_set:
                hash_set.remove(s[l])
                l+=1
            hash_set.add(s[r])
            maxx=max(maxx,r-l+1)
        return maxx