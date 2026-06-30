class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        for i,num in enumerate(nums):
            h[num] = i
        
        for j,num in enumerate(nums):
            temp = target-num
            id = h.get(temp)
            if id is not None:
                if j == id: continue
                if j<id: return [j,id]
                else: return [id,j]
