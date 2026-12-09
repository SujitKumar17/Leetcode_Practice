class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        allowed = defaultdict(set)
        for old_c, new_c in mappings:
            allowed[old_c].add(new_c)
            
        n, m = len(s), len(sub)
        
        # Check every starting position in s for a substring of length m
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                s_char = s[i + j]
                sub_char = sub[j]
                if s_char != sub_char and s_char not in allowed[sub_char]:
                    match = False
                    break
            if match:
                return True
                
        return False