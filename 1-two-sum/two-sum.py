class Solution(object):
    
    def twoSum(self, nums, target):
        l = len(nums)
        answer = []
        
        for i in range (0,l):
            
            for j in range(i+1,l):
                 
                    if nums[i]+nums[j]==target:
                        answer.append(i)
                        answer.append(j)
                        
        return answer 


        