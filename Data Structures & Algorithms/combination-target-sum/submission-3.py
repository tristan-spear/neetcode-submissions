class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        solutions: List[List[int]] = []

        def dfs(chosen: List[int], startIdx, total: int):

            if total == target:
                solutions.append(chosen.copy())
                

            elif total > target or startIdx >= len(nums):
                return

            else:
                chosen.append(nums[startIdx])
                dfs(chosen, startIdx, total + nums[startIdx])
                chosen.pop()
                dfs(chosen, startIdx + 1, total)

        dfs([], 0, 0)
        return solutions