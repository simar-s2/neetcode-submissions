class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        # brute force
        # two for loops
        # start at every index and keep going forward until you have to terminate
        # keep a max fruit counter
        # fruits = [1, 2, 3, 2, 2]
        # expected = 4  → [2,3,2,2]
        res = 0

        for i in range(len(fruits)):
            fruit1 = None
            fruit2 = None
            fruit_counter = 0
            for j in range(i, len(fruits)):
                if fruit1 == None: fruit1 = fruits[j]
                if fruit1 != fruits[j] and fruit2 == None: fruit2 = fruits[j]

                if fruit1 != fruits[j] and fruit2 != fruits[j]:
                    break

                fruit_counter += 1
                res = max(res, fruit_counter)
                    

        return res

                
