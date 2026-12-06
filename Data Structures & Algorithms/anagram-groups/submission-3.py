class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic={}
        for s in strs:
            k=''.join(sorted(s))
            if dic.get(k):
                dic[k].append(s)
            else: dic[k]=[s]
        return list(dic.values())
        