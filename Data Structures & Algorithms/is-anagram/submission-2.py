class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count=collections.Counter(s)
        for c in t:
            if count[c]==0:
                return False
            count[c]-=1
        for x in count:
            if count[x]>0:
                return False
        return True