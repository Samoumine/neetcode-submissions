class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        l = sorted(nums)
        for i in range(len(nums)-1):
            if l[i] == l[i+1]:
                return True
            
        return False