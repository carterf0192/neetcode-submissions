class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for s in strs:
            cur = "".join(sorted(s))
            if cur not in group:
                group[cur] = []
            group[cur].append(s)
        return list(group.values())
