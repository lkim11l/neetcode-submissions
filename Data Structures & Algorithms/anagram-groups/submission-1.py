class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for words in strs:
            key = "".join(sorted(words))
        
            if key not in hashmap:
                hashmap[key] = []
        
            hashmap[key].append(words)
        return list(hashmap.values())