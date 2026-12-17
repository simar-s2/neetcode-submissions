class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        """
Input: tickets = [["HOU","JFK"],["SEA","JFK"],["JFK","SEA"],["JFK","HOU"]]
        adj = [
            jfk: hou, sea
            hou: jfk
            sea: jfk ]
Build out adj list - Sort it - DFS over it - build out list
        """
        edges = defaultdict(list)
        for source, dest in sorted(tickets)[::-1]:
            edges[source].append(dest)
        
        res = []
        def dfs(source):
            while edges[source]:
                dest = edges[source].pop()
                dfs(dest)
            res.append(source)
            
        dfs("JFK")
        return res[::-1]
            
            
            
            

            
            

        
        


        