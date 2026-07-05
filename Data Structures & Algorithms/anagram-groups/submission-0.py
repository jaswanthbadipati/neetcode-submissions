from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        r=defaultdict(list)#mapping char count to list of anagrams
        for s in strs:
            c =[0]*26 # 26 alphabets
            for i in s:
                c[ord(i) - ord("a")] += 1
            r[tuple(c)].append(s)
        return list(r.values())