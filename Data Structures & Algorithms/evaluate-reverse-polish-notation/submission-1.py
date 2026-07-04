class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        mapp=["+","-","*","/"]
        for num in tokens:
            if num not in mapp:
                stack.append(int(num))
            else:
                right=stack.pop()
                left=stack.pop()
                if num=="+":
                    stack.append(left+right)
                elif num=="-":
                    stack.append(left-right)
                elif num=="*":
                    stack.append(left*right)
                elif num=="/":
                    stack.append(int(left/right))
        return stack[-1]
        