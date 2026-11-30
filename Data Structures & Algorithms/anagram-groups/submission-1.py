class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap={}
        res=[]
        i=0
        for s in strs:
            temp="".join(sorted(s))
            if temp in hmap:
                res[hmap[temp]].append(s)
            else:
                hmap[temp]=i
                res.append([s])
                i+=1
        return res