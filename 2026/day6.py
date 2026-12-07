from utils.aoc_utils import AOCDay

class Day6(AOCDay):
    def common(self):
        # links is a set of (low, high) the already seen connections
        self.links = set()
        #self.reverseLinks = set()
        self.ids = set()
        # connections is a dictionnary with id as key and count as value
        self.connections = {}

        for instruction in self.inputData:
            self.readInstruction(instruction)
        
        #for link in list(self.links):
        #    self.reverseLinks.add((link[1], link[0]))

        #print('Links', self.links)
        #print('Reverse', self.reverseLinks)
        #print('Ids', self.ids)
        #print(self.connections)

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
        # We want the number that takes the most 'steps' to get to a corner
        self.stepsToCorner = {}

        # Classify the id
        corners = set()
        border = set()
        inside = set()
        steps = set() # Set of 'built' steps
        for item in self.connections.items():
            if item[1] == 2:    # 2 connections, corner
                self.stepsToCorner[item[0]] = 0
                steps.add(item[0])
                corners.add(item[0])
            elif item[1] == 3:  # 3 connections, border
                border.add(item[0])
            else:               # 4 connections, inside the square
                inside.add(item[0])

        # build outer border
        while len(border.difference(steps)) != 0: # Keep going as long as not all borders are in steps
            unlinkedPoints = border.difference(steps)
            linkedPoints = list(steps)
            for unlinkedPoint in list(unlinkedPoints): # for each point, check for a connection with an already established step
                for linkedPoint in linkedPoints:
                    if linkedPoint > unlinkedPoint and (unlinkedPoint, linkedPoint) in self.links:
                        steps.add(unlinkedPoint)
                        self.stepsToCorner[unlinkedPoint] = self.stepsToCorner[linkedPoint] + 1
                    elif unlinkedPoint > linkedPoint and (linkedPoint, unlinkedPoint) in self.links:
                        steps.add(unlinkedPoint)
                        self.stepsToCorner[unlinkedPoint] = self.stepsToCorner[linkedPoint] + 1

        while len(inside.difference(steps)) != 0: # Loop to build inside of square
            unlinkedPoints = inside.difference(steps)
            linkedPoints = list(steps)
            for unlinkedPoint in list(unlinkedPoints): # for each point, check for a connection with an already established step
                for linkedPoint in linkedPoints:
                    if linkedPoint > unlinkedPoint and (unlinkedPoint, linkedPoint) in self.links:
                        steps.add(unlinkedPoint)
                        self.stepsToCorner[unlinkedPoint] = self.stepsToCorner[linkedPoint] + 1
                    elif unlinkedPoint > linkedPoint and (linkedPoint, unlinkedPoint) in self.links:
                        steps.add(unlinkedPoint)
                        self.stepsToCorner[unlinkedPoint] = self.stepsToCorner[linkedPoint] + 1
        
        # Find highest step count
        highestVal = -1
        highestId = -1
        for items in self.stepsToCorner.items():
            if items[1] > highestVal:
                highestVal = items[1]
                highestId = items[0]

        return highestId


    def part2(self):
        return 0
