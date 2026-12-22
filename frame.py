class Frame:
    def __init__(self, width, height):
        self.data = []
        self.width = width
        self.height = height

    def addPair(self, color:int, frequency:int):
        self.data.append([color, frequency])

    def getData(self):
        return [[list(pair) for pair in zip(*(row[:2] for row in self.data))]] # [[a, b, c], [a, b, c], ] -> [[[a, a], [b, b]], ]