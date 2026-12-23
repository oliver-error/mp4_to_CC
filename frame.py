from typing import Literal
Color = Literal[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
class Frame:
    def __init__(self):
        self.data = []

    def addPair(self, color:Color, frequency:int):
        self.data.append([color, frequency])

    def getData(self):
        return [[list(pair) for pair in zip(*(row[:2] for row in self.data))]] # [[a, b, c], [a, b, c], ] -> [[[a, a], [b, b]], ]