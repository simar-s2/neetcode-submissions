class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s: return ""

        # 1. Dictionary to keep a count of all the unique characters in t.
        need = {}
        for char in t:
            need[char] = 1 + need.get(char, 0)

        # 2. have_cnt tracks how many unique characters in t have their 
        # frequency requirements met in the current window.
        have = {}
        have_cnt = 0
        need_cnt = len(need)
        
        # res stores [length, left_index, right_index], initialized with infinity
        res, res_len = [-1, -1], float("inf")
        l = 0

        # 3. Expand the window using the right pointer
        for r in range(len(s)):
            char = s[r]
            have[char] = 1 + have.get(char, 0)

            # If the current character is needed and its count matches the requirement
            if char in need and have[char] == need[char]:
                have_cnt += 1

            # 4. Shrink the window from the left as long as it's "valid"
            while have_cnt == need_cnt:
                # Update our result if this window is smaller than any previous one
                if (r - l + 1) < res_len:
                    res = [l, r]
                    res_len = r - l + 1

                # Pop from the left of the window
                left_char = s[l]
                have[left_char] -= 1
                
                # If we remove a character that was needed and it drops below the requirement
                if left_char in need and have[left_char] < need[left_char]:
                    have_cnt -= 1
                
                l += 1
        
        l, r = res
        return s[l : r + 1] if res_len != float("inf") else ""

            


            




            

            