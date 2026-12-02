def Load(filename):
    with open(filename) as f:
        return f.read()

def Solve(input):
    lookup = {
        'r': '0',
        'o': '1',
        'y': '2',
        'g': '3',
        'b': '4',
        'v': '5',
    }
    for k,v in lookup.items():
        input = input.replace(k, v)

    curpos = 0
    distance = 0

    for i in input:
        i = int(i)
        nextpos = i + 6 if i <= curpos else i
        distance += nextpos - curpos
        curpos = nextpos % 6

    return distance

# Here are some small examples and expected results.
assert Solve('obbvb') == 16
assert Solve('vbgyor') == 30
assert Solve('vvvvvv') == 35

print(f"Answer: {Solve(Load('input.txt'))}")
