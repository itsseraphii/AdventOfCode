from utils.aoc_utils import AOCDay

class Day1(AOCDay):
    def common(self):
        self.N = 3
        self.idDict = {}
        # Key : Count dict
        for val in self.inputData:
            if val in self.idDict:
                self.idDict[val] += 1
            else:
                self.idDict[val] = 1

        # Sort keys by counts (decreasing)        
        self.sortedId= {}
        for key in sorted(self.idDict, key=self.idDict.get, reverse=True):
            self.sortedId[key] = self.idDict[key]

        return 0

    def part1(self):
        # Extract top n keys
        topKeys = list(self.sortedId.keys())[0:self.N]
        part1 = 1
        for i in range(self.N):
            part1 = part1 * int(topKeys[i])

        return part1

    def part2(self):
        # Extract bottom n keys
        keyCount = len(self.sortedId)
        bottomKeys = list(self.sortedId.keys())[keyCount-self.N:keyCount]
        print(bottomKeys)
        
        part2 = 1
        for i in range(self.N):
            part2 = part2 * int(bottomKeys[i])

        return part2
