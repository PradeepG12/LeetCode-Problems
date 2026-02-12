from typing import List


def groupAnagrams(strs: List[str]) -> List[List[str]]:
    for char in strs:
        res = "".join(sorted(char))
        print(res)
groupAnagrams(["eat","tea","tan","ate","nat","bat"])