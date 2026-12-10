class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = defaultdict(list)       # key -> list of words
        for word in strs:
            key = "".join(sorted(word))  # "tea" -> "aet"
            groups[key].append(word)
        return list(groups.values())


        