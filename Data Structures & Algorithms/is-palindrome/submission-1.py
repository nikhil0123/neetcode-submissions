class Solution:
    def isPalindrome(self, s: str) -> bool:
        merged="".join(filter(str.isalnum,s)).lower()
        i=0
        j=len(merged)-1
        while(i<j):
            if merged[i]!=merged[j]:
                return False
            i+=1
            j-=1
        return True
        