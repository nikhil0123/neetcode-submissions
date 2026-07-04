class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        mapp={")":"(","}":"{","]":"["}
        for char in s:
            if char in mapp.values():
                stack.append(char)
            elif char in mapp:
                if not stack or stack[-1]!=mapp[char]:
                    return False
                else:
                    stack.pop()
            else:
                continue
        return not stack
            

        