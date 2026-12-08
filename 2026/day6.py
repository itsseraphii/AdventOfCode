from utils.aoc_utils import AOCDay

class Day6(AOCDay):
    def common(self):
        # links is a set of (low, high) the already seen connections
        self.links = set()
        self.reverseLinks = set()
        self.ids = set()
        # connections is a dictionnary with id as key and count as value
        self.connections = {}

        for instruction in self.inputData:
            self.readInstruction(instruction)
        
        for link in list(self.links):
            self.reverseLinks.add((link[1], link[0]))

        self.allLinks = self.links.union(self.reverseLinks)

        # We want the number that takes the most 'steps' to get to a corner
        self.stepsToCorner = {}

        # Classify the id
        self.corners = set()
        self.border = set()
        inside = set()
        steps = set() # Set of 'built' steps
        for item in self.connections.items():
            if item[1] == 2:    # 2 connections, corner
                self.stepsToCorner[item[0]] = 0
                steps.add(item[0])
                self.corners.add(item[0])
            elif item[1] == 3:  # 3 connections, border
                self.border.add(item[0])
            else:               # 4 connections, inside the square
                inside.add(item[0])

        # build outer border
        while len(self.border.difference(steps)) != 0: # Keep going as long as not all borders are in steps
            unlinkedPoints = self.border.difference(steps)
            linkedPoints = list(steps)
            for unlinkedPoint in list(unlinkedPoints): # for each point, check for a connection with an already established step
                for linkedPoint in linkedPoints:
                    if (unlinkedPoint, linkedPoint) in self.allLinks:
                        steps.add(unlinkedPoint)
                        self.stepsToCorner[unlinkedPoint] = self.stepsToCorner[linkedPoint] + 1

        while len(inside.difference(steps)) != 0: # Loop to build inside of square
            unlinkedPoints = inside.difference(steps)
            linkedPoints = list(steps)
            for unlinkedPoint in list(unlinkedPoints): # for each point, check for a connection with an already established step
                for linkedPoint in linkedPoints:
                    if (unlinkedPoint, linkedPoint) in self.allLinks:
                        steps.add(unlinkedPoint)
                        self.stepsToCorner[unlinkedPoint] = self.stepsToCorner[linkedPoint] + 1

        return 0
    
    def addConnection(self, id):
        if self.connections.get(id) is None:
            self.connections[id] = 1
        else:
            self.connections[id] += 1 

    def readInstruction(self, instruction):
        origin = instruction.split('-')[0]
        destinations = instruction.split('-')[1]

        for des in destinations.split(','):
            desVal = int(des)
            oriVal = int(origin)

            # Find the link tuple (low, high)
            if desVal > oriVal:
                link = (oriVal, desVal)
            elif desVal < oriVal:
                link = (desVal, oriVal)
            else:
                # 2x the same value link to itself ignored
                continue

            if link not in self.links:
                self.ids.add(oriVal)
                self.ids.add(desVal)
                self.links.add(link)
                self.addConnection(link[0])
                self.addConnection(link[1])


    def part1(self):
        # Find highest step count
        highestVal = -1
        highestId = -1
        for items in self.stepsToCorner.items():
            if items[1] > highestVal:
                highestVal = items[1]
                highestId = items[0]

        return highestId
    
    def findBorderPathToId(self, start, finish, stepsTaken = 1, lastVisited = -1):
        if stepsTaken > (3 * self.gridSize):
            return -1
        
        iterlist = list(self.border.union(self.corners))
        iterlist.remove(start)
        output = -1

        if lastVisited == -1: # First iteration, we have two possible connections
            for val in iterlist:
                if (start, val) in self.allLinks:
                    iterlist.remove(val)
                    if val == finish:
                        output = stepsTaken + 1
                    else:
                        output = self.findBorderPathToId(val, finish, stepsTaken+1, start)

                    if output != -1:
                        break
        else:
            iterlist.remove(lastVisited)

        if output != -1 and output < self.gridSize + 1:
            return output

        for val in iterlist:
            if (start, val) in self.allLinks:
                if val == finish:
                    return stepsTaken
                else:
                    return self.findBorderPathToId(val, finish, stepsTaken+1, start)

        return -1
    
    def findPathToId(self, start, finish, stepsTaken = 1, lastVisited = -1):
        if stepsTaken > (4 * self.gridSize):
            return -1
        
        iterlist = list(self.border.union(self.corners))
        iterlist.remove(start)
        output = -1

        if lastVisited == -1: # First iteration, we have two possible connections
            for val in iterlist:
                if (start, val) in self.allLinks:
                    iterlist.remove(val)
                    if val == finish:
                        output = stepsTaken + 1
                    else:
                        output = self.findBorderPathToId(val, finish, stepsTaken+1, start)

                    if output != -1:
                        break
        else:
            iterlist.remove(lastVisited)

        if output != -1 and output < self.gridSize + 1:
            return output

        for val in iterlist:
            if (start, val) in self.allLinks:
                if val == finish:
                    return stepsTaken
                else:
                    return self.findBorderPathToId(val, finish, stepsTaken+1, start)

        return -1


    def part2(self):
        # Extract the length of a side of the grid
        self.gridSize = len(self.border.union(self.corners))/4
        cornerList = list(self.corners)
        cornerA = cornerList[0]
        cornerD = -1

        for i in range(1,3):
            result = self.findBorderPathToId(cornerA, cornerList[i])
            if result > self.gridSize:
                cornerD = cornerList[i]
                break

        if cornerD == -1:
            cornerD = cornerList[3]

        cornerList.remove(cornerA)
        cornerList.remove(cornerD)
        cornerB = cornerList[0]
        cornerC = cornerList[1]

        # Now that we have 4 corners, we can start attributing coordinates
        print(cornerA, cornerB, cornerC, cornerD)

        return 0
