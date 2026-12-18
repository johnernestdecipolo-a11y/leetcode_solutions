class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        first_row = set("qwertyuiop")
        second_row = set("asdfghjkl")
        third_row = set("zxcvbnm")
        
        result = []

        for word in words: 
            w = set(word.lower())
            if w <= first_row or w <= second_row or w <= third_row:
                result.append(word)

        return result