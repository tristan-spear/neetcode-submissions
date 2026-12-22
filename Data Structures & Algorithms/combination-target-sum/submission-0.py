class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        solution: List[List[int]] = []

        def dfs(chosen: List[int], start: int, sum: int) -> None:

            if sum == target:
                solution.append(chosen.copy())
                #chosen.pop()
                return
                # return chosen

            if sum > target or start >= len(nums): 
                return

            chosen.append(nums[start])
            dfs(chosen, start, sum + nums[start])
            chosen.pop()
            dfs(chosen, start + 1, sum)
     
        dfs([], 0, 0)
        return solution