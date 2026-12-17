class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        triplet = [-1, -1, -1]

        for t in triplets:
            if any(t[j] > target[j] for j in range(3)):
                continue
            for j in range(3):
                triplet[j] = max(triplet[j], t[j])

        return triplet == target
            

        