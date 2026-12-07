class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = {}

        for value in nums:
            hash[value] = hash.get(value,0) + 1
        
        sortedHash = dict(sorted(hash.items(), key=lambda item:item[1]))

        output = []
        for i in range(k):
            output.append(sortedHash.popitem()[0])

        return output

        