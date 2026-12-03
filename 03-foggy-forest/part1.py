def Load(file):
    with open(file) as f:
        return f.read().split()


def IsSquare(coord, hashes, sidewidth):
    # Given the top left corner coordinate, check the other corners
    r, c = coord
    if (r, c+sidewidth) in hashes and (r+sidewidth, c) in hashes and (r+sidewidth, c+sidewidth)in hashes:
        return 1
    else:
        return 0


def Solve(grid):
    gridwidth = len(grid[0])
    hashes = {(rownum, colnum) for rownum, row in enumerate(grid) for colnum, char in enumerate(row) if char == '#'}

    total = 0

    # First, what size of side are we checking (this is the + value, eg 1 means the other corner is 1 away)
    for sidewidth in range(1, gridwidth):
        # Identify points that could have corners within this grid size
        # If gridwidth is 5 and sidewidth is 2, then pairs of columns would be 0:2, 1:3, 2:4 and can't have 3:5 or 4:6
        # If gridwidth is 5 and sidewidth is 1 then pairs of columns would be 0:1, 1:2, 2:3, 3:4 and can't have 4:5

        max_offset = gridwidth - sidewidth

        # possible_corners contains the top left corner of a possible square of sidewidth specified
        possible_corners = [(r, c) for r in range(max_offset) for c in range(max_offset) if (r,c) in hashes]
        results = [IsSquare(p, hashes, sidewidth) for p in possible_corners]
        total += sum(results)

    return total



print(f"Answer: {Solve(Load('example4.txt'))}")
print(f"Answer: {Solve(Load('input.txt'))}")
