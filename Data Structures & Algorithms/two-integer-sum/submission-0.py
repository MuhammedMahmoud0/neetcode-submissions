class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i,v in enumerate(nums):
            value = target - v
            if value in hashmap.keys():
                return [hashmap[value], i]
            hashmap[v]=i
        return []

if __name__ == "__main__":
    print(Solution().twoSum([5,2,1,5],10))