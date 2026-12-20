class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hm: dict[int, int] = {n: i for i,n in enumerate(nums)}
        diff: int

        for i,n in enumerate(nums):
            
            diff = target - n
            if diff in hm and hm[diff] != i:
                return [i, hm[diff]]

        return [-1, -1]