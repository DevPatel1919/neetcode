class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        nums = []
        for i in tokens:
            if i not in {'+', '-', '*', '/'}:
                nums.append(int(i))
            else:
                a = nums.pop()
                b = nums.pop()
                if i == "+":
                    val = b + a 
                elif i == "-":
                    val = b - a
                elif i == "*":
                    val = b * a
                elif i == "/":
                    val = int(b / a)
                nums.append(val)
        return nums[0]