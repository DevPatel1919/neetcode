class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l = i + 1
            h = len(nums) - 1

            while l < h:
                summ = nums[i] + nums[l] + nums[h]
                if summ == 0:
                    result.append([nums[i], nums[l], nums[h]])
                    l += 1
                    h -= 1
                    while l < h and nums[l] == nums[l-1]:
                        l += 1
                    while l < h and nums[h] == nums[h+1]:
                        h -= 1
                else:
                    if summ < 0:
                        l += 1
                    if summ > 0:
                        h -= 1
        return result
                    
                        
            
