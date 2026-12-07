from utils.aoc_utils import AOCDay

class Day5(AOCDay):
    def common(self):
        # print(self.inputData)
        # print(self.rawData)
        self.buttons = self.inputData[0].split(' ')
        self.numberBtns = list()

        for btn in self.buttons:
            if len(btn) == 3:
                self.numberBtns.append(btn)
            elif len(btn) == 6 and btn[1] == '0': # Arrow case 0->x
                self.numberBtns.append(btn)
        
        return 0
    
    def mathOperation(self, op, display, button):
        btnValue = int(button[2:len(button)-1])
        displayValue = int(display)

        if op == '*':
            return str(btnValue*displayValue)
        elif op == '/': # Floor, as used in example
            return str(displayValue//btnValue)
        
        return 'Err'

    def parser(self, currentDisplay, button):
        returnValue = ''
        
        if button[2] == ']': #append case
            if currentDisplay == "0":
                returnValue = button[1]
            else:
                returnValue = str(currentDisplay + button[1])
        elif button[1] == '*': # multiply case
            returnValue = self.mathOperation('*', currentDisplay, button)
        elif button[1] == '/': # division case
            returnValue = self.mathOperation('/', currentDisplay, button)
        elif button.find('->') != -1:
            newDisplay = list(currentDisplay)
            for i in range(0,len(currentDisplay)):
                if currentDisplay[i] == button[1]:
                    newDisplay[i] = button[4]
            
            returnValue = "".join(newDisplay)
        elif button[1] == 'o': # Octal case
            returnValue = oct(int(currentDisplay))[2:]
        elif button[1] == 'b': # Backspace
            if len(currentDisplay) == 1:
                returnValue = "0"
            else:
                returnValue = currentDisplay[:-1]
        else:
            print('Shouldnt be there')

        if len(returnValue) > 4:
            return currentDisplay
        else:
            return returnValue

    def part1(self):
        distinctNumbers = set()
        for start in self.numberBtns:
            firstDisplay = self.parser("0", start)
            distinctNumbers.add(int(firstDisplay))

            for i in range(0, len(self.buttons)):
                # Save button alone
                secondDisplay = self.parser(firstDisplay, self.buttons[i])
                distinctNumbers.add(int(secondDisplay))

                for j in range(0, len(self.buttons)):
                    thirdDisplay = self.parser(secondDisplay, self.buttons[j])
                    distinctNumbers.add(int(thirdDisplay))

        return sum(list(distinctNumbers))

    def part2(self):
        # n button presses, stop when screen would go over 4 digits
        distinctNumbers = set()
        for start in self.numberBtns:
            firstDisplay = self.parser("0", start)
            distinctNumbers.add(int(firstDisplay))


        return 0
