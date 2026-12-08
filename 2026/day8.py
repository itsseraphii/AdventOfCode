from utils.aoc_utils import AOCDay

class Day8(AOCDay):
    def common(self):
        self.seed = self.inputData[0].split(' ')[1]
        self.passwordStart = int(self.inputData[1].split(' ')[2])
        self.passwordLength = int(self.inputData[2].split(' ')[2])

        return 0
    
    def wordPassAlgorithm(self, seed, start, length, filename = ""):
        if filename != "":
            file = open(filename, "w")
        else:
            file = None
        
        algo = list(seed)
        n = 0
        while len(algo) < (start + length):
            toCopy = algo[n:n+n+1]
            n += 1
            algo = algo + toCopy[::-1]
            if file:
                file.write(''.join(algo))
                file.write('\n')

        print('Steps needed :', n)

        if file:
            file.close()
            print('File saved.')

        return ''.join(algo[start-1:start+length-1])

    def reverseWordPassAlgorithm(self, seed, start, length):

        return 0


    def part1(self):
        return self.wordPassAlgorithm(self.seed, self.passwordStart, self.passwordLength)
    
    def part2(self):
        return self.wordPassAlgorithm('abc', 1, pow(3,9), 'day8pt2.txt')