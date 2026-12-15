class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {} # Space C: O(n), Time C: O(n+m)
        for i in s:
            hashmap[i] = hashmap.get(i,0) + 1
        for j in t:
            hashmap[j] = hashmap.get(j,0) - 1
        return all(count == 0 for count in hashmap.values())

if __name__ == "__main__":
    print(Solution().isAnagram("ten", "net"))