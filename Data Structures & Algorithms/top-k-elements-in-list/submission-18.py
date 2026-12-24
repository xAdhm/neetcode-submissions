class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counted = Counter(nums)
        groups = [[] for _ in range(len(nums) + 1)]

        for num, freq in counted.items():
            groups[freq].append(num)

        res = []
        for c in range(len(groups) - 1, -1, -1):
            for n in groups[c]:
                res.append(n)

                if len(res) == k:
                    return res

        return res