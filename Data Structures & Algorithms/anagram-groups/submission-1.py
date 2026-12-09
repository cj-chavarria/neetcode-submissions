class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramDict =  defaultdict(list)

        for s in strs:
            sorted_s = "".join(sorted(s))

            anagramDict[sorted_s].append(s)
        
        return list(anagramDict.values())