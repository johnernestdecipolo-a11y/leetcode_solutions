class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        first = strs[0]

        for index, char in enumerate(first):
            for string in strs[1:]:
                if index == len(string) or string[index] != char:
                    return first[:index]

        return first