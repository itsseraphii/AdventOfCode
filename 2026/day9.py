from utils.aoc_utils import AOCDay

class Day9(AOCDay):
    def common(self):
        # print(self.inputData)
        self.maxX = len(self.inputData[0])
        self.maxY = len(self.inputData)
        
        # Manual deducedData
        self.deducedData = list()
        for y in range(0, self.maxY):
            self.deducedData.append(list())
            
            for x in range(0, self.maxX):
                if x == 0:
                    self.deducedData[y] = list()
                self.deducedData[y].append(self.inputData[y][x])

        # print(self.rawData)

        self.connectToTop = set(['.', '|', 'F', '7'])
        self.connectToBot = set(['.', '|', 'L', 'J'])
        self.connectToLeft = set(['.', '-', 'L', 'F'])
        self.connectToRight = set(['.', '-', '7', 'J'])

        self.setJ = set(['L', 'A'])
        self.set7 = set(['L', 'B'])
        self.setDash = set(['L', 'R'])
        self.setColumn = set(['A', 'B'])
        self.setL = set(['R', 'A'])
        self.setF = set(['R', 'B'])

        self.scoreDict = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
        self.setScore = set(self.scoreDict.keys())

        return 0
    
    def canConnectAbove(self, x, y):
        return self.checkAbove(x, y) in self.connectToTop
    
    def canConnectBelow(self, x, y):
        return self.checkBelow(x,y) in self.connectToBot
    
    def canConnectRight(self, x, y):
        return self.checkRight(x, y) in self.connectToRight
    
    def canConnectLeft(self, x, y):
        return self.checkLeft(x,y) in self.connectToLeft
    
    def willConnectAbove(self, x, y):
        return self.checkAbove(x, y) in self.connectToTop.difference('.')
    
    def willConnectBelow(self, x, y):
        return self.checkBelow(x,y) in self.connectToBot.difference('.')
    
    def willConnectRight(self, x, y):
        return self.checkRight(x, y) in self.connectToRight.difference('.')
    
    def willConnectLeft(self, x, y):
        return self.checkLeft(x,y) in self.connectToLeft.difference('.')
    
    def checkAbove(self, x, y):
        if y < 1:
            return '#'
        else:
            return self.deducedData[y-1][x]
        
    def checkBelow(self, x, y):
        if y >= self.maxY - 1:
            return '#'
        else:
            return self.deducedData[y+1][x]
        
    def checkLeft(self, x, y):
        if x < 1:
            return '#'
        else:
            return self.deducedData[y][x-1]
        
    def checkRight(self, x, y):
        if x >= self.maxX - 1:
            return '#'
        else:
            return self.deducedData[y][x+1]
        
    def establishConnection(self, x, y, ignoreDirection = ' '):
        
        
        return 0
    
    def deduceConnection(self, x, y):
        if self.deducedData[y][x] != '.': # Guess only uncertain tiles
            return 0
        
        possibleConnection = list()
        forcedConnection = list()
        if self.canConnectAbove(x,y):
            if self.willConnectAbove(x,y):
                forcedConnection.append('A')
            else:
                possibleConnection.append('A')
        
        if self.canConnectBelow(x,y):
            if self.willConnectBelow(x,y):
                forcedConnection.append('B')
            else:
                possibleConnection.append('B')

        if self.canConnectRight(x,y):
            if self.willConnectRight(x,y):
                forcedConnection.append('R')
            else:
                possibleConnection.append('R')

        if self.canConnectLeft(x,y):
            if self.willConnectLeft(x,y):
                forcedConnection.append('L')
            else:
                possibleConnection.append('L')

        allConnections = forcedConnection + possibleConnection

        if len(allConnections) == 2 or len(forcedConnection) == 2:
            direction = set()
            if len(forcedConnection) == 2:
                direction = set(forcedConnection)
            else:
                direction = set(allConnections)

            match direction:
                case self.setJ:
                    self.deducedData[y][x] = 'J'
                case self.set7:
                    self.deducedData[y][x] = '7'
                case self.setL:
                    self.deducedData[y][x] = 'L'
                case self.setF:
                    self.deducedData[y][x] = 'F'
                case self.setDash:
                    self.deducedData[y][x] = '-'
                case self.setColumn:
                    self.deducedData[y][x] = '|'
            return 1

        return 0
            
        
    def displayDeducedGrid(self):
        for y in range(0, self.maxY):
                for x in range(0, self.maxX):
                    print(self.deducedData[y][x], end='')
                print()

    def printScore(self, x, y):
        if self.deducedData[y][x] not in self.setScore:
            return 0
        
        # Find position score
        posScore = x * 1000 + 1 + y
        #print(self.deducedData[y][x], ' with position score ', posScore)
        total = self.scoreDict[self.deducedData[y][x]] * posScore
        #print('total ', total)
        return self.scoreDict[self.deducedData[y][x]] * posScore
    
    def calculateScore(self):
        score = 0
        for y in range(0, self.maxY):
                for x in range(0, self.maxX):
                    score += self.printScore(x,y)

        return score

    def part1(self):
        loops = 0
        wasUpdated = 1
        while wasUpdated > 0:
            loops += 1
            wasUpdated = 0
            for y in range(0, self.maxY):
                for x in range(0, self.maxX):
                    wasUpdated += self.deduceConnection(x, y)

            #self.displayDeducedGrid()
            #print()

        print('Took ', loops, ' loops')
        self.displayDeducedGrid()

        return self.calculateScore()

    def part2(self):
        return 0
