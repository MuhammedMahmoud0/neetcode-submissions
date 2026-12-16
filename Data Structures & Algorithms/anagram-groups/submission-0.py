class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}
        n = []

        for idx, val in enumerate(strs) :
            sorted_str = "".join(sorted(val))
            # print(sorted_str)
            if (sorted_str in m):
                n[m[sorted_str]].append(val)
                continue
            m[sorted_str] = len(n)
            n.append([val])
            # print(n)
        return n