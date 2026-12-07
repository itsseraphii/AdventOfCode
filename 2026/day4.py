from utils.aoc_utils import AOCDay
import math

class Day4(AOCDay):
    def common(self):
        self.symbolDict = {'?': 0, 'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
        self.lineCount = 0
        return 0


    # Finds the "theoretical" minimum about of instructions needed for a label
    def minInstructionParser(self, label):
        symbolPopulation = set()
        symbolPositions = list()
        for i in range(0, len(label)):
            if label[i] in self.symbolDict:
                symbolPopulation.add(label[i])
                symbolPositions.append(i)

        # Uncomplicated instructions -> all ? or single instruction
        if (len(symbolPopulation) <= 2 and '?' in symbolPopulation) or (len(symbolPopulation) < 2 and '?' not in symbolPopulation):
            return 1 # Same symbol is spammed
        
        symbolPopulation.discard('?')
        minCodeLength = len(symbolPopulation)
        maxCodeLength = max(symbolPositions)+1

        currentCodeLength = minCodeLength
        codeFound = False
        while not codeFound and currentCodeLength < maxCodeLength:
            code = list('x' * currentCodeLength)
            for i in range(0, len(label)):
                if label[i] != '?':
                    code[i%currentCodeLength] = label[i]

            # Check if current code give the good answer
            codeFound = True
            printerOutput = code * len(label)
            for i in range(0, len(label)):
                if label[i] != '?' and printerOutput[i] != label[i]:
                    codeFound = False
                    break

            if not codeFound:
                currentCodeLength += 1

        # Eliminate easy codes first
        return currentCodeLength

    def part1(self):
        total = 0
        for label in self.inputData:
            val = self.minInstructionParser(label)
            total += val
        return total

    def part2(self):
        # Rebuild as one massive string
        barcode = self.inputData[0]
        for i in range(1, len(self.inputData)):
            barcode += self.inputData[i]

        return self.minInstructionParser(barcode)
