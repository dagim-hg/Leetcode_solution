class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        n = len(heights)
        for i in range(n):
            large = heights[i]
            max_index = i
            for j in range(i+1, n):
                if large < heights[j]:
                    large = heights[j]
                    max_index = j
            heights[i], heights[max_index] = large, heights[i]

            names[i], names[max_index] = names[max_index], names[i]
        return names