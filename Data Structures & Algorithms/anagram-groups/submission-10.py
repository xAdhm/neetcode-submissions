class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            order = "".join(sorted(s))
            groups[order].append(s)

        return list(groups.values())