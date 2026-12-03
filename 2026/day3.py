from utils.aoc_utils import AOCDay

class Day3(AOCDay):
    def common(self):
        # Build set of tree coords (h, v)
        self.treeCoords = set()
        self.treeOrder = list()
        for y in range(0, len(self.inputData)):
            for x in range(0, len(self.inputData[0])):
                if self.inputData[y][x] == '#':
                    self.treeCoords.add((x, y))
                    self.treeOrder.append((x,y))

        self.straightSquareCount = 0

        return 0

    def checkStraightSquare(self, origin, distance):
        og_x = origin[0]
        og_y = origin[1]

        return ((og_x, og_y+distance) in self.treeCoords and
             (og_x+distance, og_y) in self.treeCoords and
             (og_x+distance, og_y+distance) in self.treeCoords)

    def getQ4DiagCandidates(self, origin):
        # Get all trees in quadrant 4 relative to the original tree
        candidates = set()
        for y in range(len(self.inputData), origin[1], -1):
            for x in range(len(self.inputData[0]), origin[0], -1):
                if (x,y) in self.treeCoords:
                    candidates.add((x,y))
        
        return candidates
                

    def checkQ4DiagSquare(self, origin, candidate):
        # We have top point in the diagonal square, as well as top right
        delta_Y = candidate[1] - origin[1]
        delta_X = candidate[0] - origin[0]

        return ((origin[0]+delta_Y, origin[1]-delta_X) in self.treeCoords and
                (candidate[0]+delta_Y, candidate[1]-delta_X) in self.treeCoords)
        

    def part1(self):
        for i in range(0, len(self.treeOrder)):
            currentTree = self.treeOrder[i]
            for j in range(i+1, len(self.treeOrder)):
                # Check if tree is on same y level
                if self.treeOrder[i][1] == self.treeOrder[j][1]:
                    self.straightSquareCount += self.checkStraightSquare(currentTree, self.treeOrder[j][0]-self.treeOrder[i][0])
                else:
                    break

        return self.straightSquareCount

    def part2(self):
        diagSquareCount = 0

        for i in range(0, len(self.treeOrder)):
            currentTree = self.treeOrder[i]
            candidates = self.getQ4DiagCandidates(currentTree)

            for candidate in candidates:
                diagSquareCount += self.checkQ4DiagSquare(currentTree, candidate)

        return diagSquareCount + self.straightSquareCount
