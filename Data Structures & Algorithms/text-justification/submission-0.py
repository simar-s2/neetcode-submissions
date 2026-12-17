class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        # word = strings 
        # maxWidth = int 
        # greedy
        res = []
        length, string = 0, []
        i = 0
        

        while i < len(words):
            if length + len(string) + len(words[i]) <= maxWidth:
                string.append(words[i])
                length += len(words[i])
                i += 1
            else:
                total_space = maxWidth - length
                remainder = total_space % max(1, len(string) - 1)
                space = total_space // max(1, len(string) - 1)

                for j in range(max(1, len(string) - 1)):
                    string[j] += " " * space
                    if remainder:
                        string[j] += " "
                        remainder -= 1
                
                res.append("".join(string))
                string, length = [], 0

        last_line = " ".join(string)
        trail_space = maxWidth - len(last_line)
        res.append(last_line + " " * trail_space)
        return res


            
