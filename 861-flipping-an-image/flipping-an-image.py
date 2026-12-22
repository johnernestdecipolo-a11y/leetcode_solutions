class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        
        flipped = []
        for snippet in image:
            reverse = []
            for i in range(len(snippet) -1, -1, -1):
                reverse.append(1 - snippet[i])
            flipped.append(reverse)
        return flipped