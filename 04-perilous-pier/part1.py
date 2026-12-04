def Load(file):
    with open(file) as f:
        return f.read().split()


def Solve(puzzle):

    # For each line in puzzle:
    #   Split into pieces of length from 1 to length (because we can print extra characters at the end if required)
    #   Check to see if each position in each piece contains the same non-? character
    #   If so: that's the number of characters we need to print

    for line in puzzle:
        for piece_length in range(len(line) + 1):
            pass
        pass

def SplitTest(line = 'qwertyu'):
    for piece_length in range(len(line) + 1):
        [line[i:i+piece_length] for i in range()]


Solve(Load('example.txt')) 
