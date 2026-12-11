from utils.aoc_utils import AOCDay

class Day10(AOCDay):
    def common(self):
        gridIndex = 0
        self.grids = list()
        self.grids.append(list())
        for line in self.inputData:
            if len(line) == 0:
                self.grids.append(list())
                gridIndex += 1
            else:
                self.grids[gridIndex].append(line)

        # Split the grids into robot-shelter subgrids

        self.problems = list()
        self.problemCount = 0
        for i in range(0, gridIndex+1):
            yGrid = len(self.grids[i])
            robotsLine = self.grids[i][1]
            sheltersLine = self.grids[i][yGrid-2]
            problemLen = sheltersLine.find('S')

            shelterCount = len(sheltersLine.split('S')) - 1
            
            for k in range(0, shelterCount):
                self.problems.append(list())

                for j in range(0, yGrid):
                    self.problems[self.problemCount].append(self.grids[i][j][(problemLen+1)*k:((problemLen+1)*k)+problemLen+2])
                
                self.problemCount += 1

        for i in range(0, self.problemCount):
            print('Problem', i)
            self.printProblem(i)
            print()

        return 0
    
    def printGrid(self, gridIndex):
        for i in range(0, len(self.grids[gridIndex])):
            print(self.grids[gridIndex][i])
        return 0
    
    def printProblem(self, problemIndex):
        for i in range(0, len(self.problems[problemIndex])):
            print(self.problems[problemIndex][i])
        return 0

    def part1(self):
        return 0

    def part2(self):
        return 0
