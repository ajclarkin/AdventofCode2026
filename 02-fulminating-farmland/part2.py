from collections import Counter


def Load(filename):
    with open(filename) as f:
        return f.read()

def CalcDistance(start):
    # For a given position (letter), return a dict of distance to each letter
    lookup = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }
    
    start_val = lookup[start]

    new_lookup = {}
    for k, v in lookup.items():
        new_val =  (v - start_val) % 6
        new_lookup[k] = 6 if new_val == 0 else new_val
    
    return new_lookup


def Solve(input):
    # We get the input as a string and convert to a list of characters, and we count the number of each

    l_input = list(input)
    input_count = Counter(l_input)

    cur_letter = 'r'
    total = 0
    
    while len(input_count) > 0:
        # Process current letter
        distances = CalcDistance(cur_letter)
        sorted_distances = sorted(distances.items(), key=lambda item: item[1], reverse=True)

        
        # Find the next letter we want to go to - the one with the highest distance to travel
        next_letter = ''
        while next_letter == '':
            k, _ = sorted_distances.pop(0)
            if input_count[k] > 0:
                next_letter = k


        # We can either move from prev letter to new letter (in which case we need that distance) or we have
        # just moved to this letter and now we can cycle through all of the same letters remaining.
        # We need to work out the distance accordingly, and then remove that number of moves from the counter.
        
        if next_letter != cur_letter:
            total += distances[next_letter]

            if input_count[next_letter] == 1:
                del input_count[next_letter]
            else:
                input_count[next_letter] += -1
        else:
            total += input_count[next_letter] * distances[next_letter]
            del input_count[next_letter]

        # Reset for the next iteration
        cur_letter = next_letter



    return total


print(f"Answer: {Solve(Load('input.txt'))}")
