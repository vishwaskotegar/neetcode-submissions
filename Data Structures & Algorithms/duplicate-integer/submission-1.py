class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash = {}

        for value in nums: 
            if value in hash:
                return True
            else: 
                hash[value] = 1
        return False