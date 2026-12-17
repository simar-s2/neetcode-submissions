class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = [0] * 26

        for c in s:
            freq[ord(c) - ord('a')] += 1
        
        if max(freq) > (len(s) + 1) / 2:
            return ""

        res = ""
        while len(s) > len(res):
            max_idx = freq.index(max(freq))
            char = chr(max_idx + ord('a'))
            res += char
            freq[max_idx] -= 1
            if freq[max_idx] == 0:
                continue
            
            tmp = freq[max_idx]
            freq[max_idx] = float('-inf')
            next_max_idx = freq.index(max(freq))
            char = chr(next_max_idx + ord('a'))
            res += char
            freq[next_max_idx] -= 1
            freq[max_idx] = tmp

        return res

