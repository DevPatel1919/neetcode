class Solution:
    def isValid(self, s: str) -> bool:
        link = {")": "(", "]": "[", "}": "{"}
        valid = []
        for i in s:
            if i in link:
                if valid and valid[-1] == link[i]:
                    valid.pop()
                else:
                    return False
            else:
                valid.append(i)
        if valid:
            return False
        return True

        