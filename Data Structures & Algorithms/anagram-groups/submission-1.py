class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        results = {}
        for word in strs:
            sorted_string = ''.join(sorted(word))
            results.setdefault(sorted_string, []).append(word)
        return list(results.values())
        
        

