class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count = {}
        l = 0
        test = {}

        for i in s1:
            count[i] = count.get(i, 0) + 1

        for r in range(len(s2)):
            test[s2[r]] = test.get(s2[r], 0) + 1

            if r - l + 1 > len(s1):
                test[s2[l]] -= 1

                if test[s2[l]] == 0:
                    del test[s2[l]]
                
                l += 1
            if test == count:
                return True
        return False



        