class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # we have a count map of the chars occuring in s1
        # loop over s2 and if we see anything from the count map we start to expand window
        # if we get invalid window we shorten it again
        # if we get all of the chars in the map occuring we return true and exit
        # invalid window would mean any char with value above what we have in string s1
        # instead of checking the whole maps if window <= count for s1 and window == s1 
        # then we have the answer without comparing the whole maps
        # s1="abc"
        # s2="lecaabee"
        # count = [a:1,b:1,c:1]
        # cur_count = [l, ]

        count = defaultdict(int)
        l = 0

        # count all chars in s1
        for i in range(len(s1)):
            count[s1[i]] += 1

        l = 0
        cur_count = defaultdict(int)
        for r in range(len(s2)):
            cur_count[s2[r]] += 1
             
            while cur_count[s2[r]] > count[s2[r]]:
                cur_count[s2[l]] -= 1
                l += 1

            if cur_count[s2[r]] <= count[s2[r]] and (r - l + 1) == len(s1):
                return True

        return False


                
        
        