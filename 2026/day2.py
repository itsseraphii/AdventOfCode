from utils.aoc_utils import AOCDay

class Day2(AOCDay):
    def common(self):
        self.wayDict = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
        return 0

    # Returns the distance between origin and destination
    def robotLogic(self, dest, origin):
        if self.wayDict[origin] == self.wayDict[dest]:
            return 6
        elif self.wayDict[origin] < self.wayDict[dest]:
            return self.wayDict[dest] - self.wayDict[origin]
        elif self.wayDict[origin] > self.wayDict[dest]:
            return (self.wayDict[dest]+6)-self.wayDict[origin]

    def part1(self):
        lastWay = 'r'
        totalDistance = 0
        for command in self.inputData[0]:
            totalDistance += self.robotLogic(command, lastWay)
            lastWay = command

        return totalDistance

    def part2(self):
        # Count each instruction and just multiply by length for distance
        countDict = {}
        colorDist = []
        for color in self.wayDict.keys():
            countDict[color] = self.inputData[0].count(color)

            if color == 'r':
                countDict['r'] += 1

            # Compute distance for same color (remove 1 consumed by transition)  
            if countDict[color] > 1:
                colorDist.append((countDict[color]-1)*6)

        # Create longest program for transitions (excluding 'r')
        program = []
        for color in list(self.wayDict.keys())[5:0:-1]:
            if countDict[color] > 0:
                program.append(color)

        # Run program
        transitionDistance = 0
        lastWay = 'r'
        for command in program:
            transitionDistance += self.robotLogic(command, lastWay)
            lastWay = command

        return transitionDistance + sum(colorDist)
