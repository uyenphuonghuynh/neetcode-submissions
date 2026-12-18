class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(i, ls, total):
            if total == target:
                res.append(ls.copy())
                return
            if i>= len(nums) or total > target:
                return
            ls.append(nums[i])
            dfs(i, ls, total+nums[i])
            ls.pop()
            dfs(i+1, ls, total)
        dfs(0, [], 0)
        return res
