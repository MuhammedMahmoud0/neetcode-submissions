class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        freq = []

        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        for _ in range(k):
            max_num = max(counts, key=counts.get)
            freq.append(max_num)
            counts.pop(max_num)
        
        return freq

if __name__ == "__main__":

    lst = [1,1,1,2,2,5,5,5,5,4,4,4,9,9,9,9,9,9] # output should be [9,5]
    print(Solution().topKFrequent(lst, 2))