class Frame:
    def __init__(self, width, height):
        self.data = []
        self.width = width
        self.height = height

    def addPair(self, color:int, frequency:int, delta: bool=False):
        self.data.append([color, frequency, delta])

    def getColor(self, x, y):
        pass
        # TODO: make work

    def getData(self):
        return [[list(pair) for pair in zip(*(row[:2] for row in self.data))]] # [[a, b, c], [a, b, c], ] -> [[[a, a], [b, b]], ]