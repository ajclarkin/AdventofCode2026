def Load(file):
    with open(file) as f:
        return f.read().split()



def CompleteSquare(coord, right_corners, hashes):
    # This checks each possible pairing of valid starting and right_corners and returns
    # how many make squares

    r, c = coord

    complete_squares = []
    for corner in right_corners:
       dR = corner[0] - r
       dC = corner[1] - c 


       # If we are able to make a square then save the 4 corners in order in a tuple.
       # Ordered tuple because it can then be added to a set to deduplicate.
       if (corner[0] + dC, corner[1] - dR) in hashes and (corner[0] + dC -dR, corner[1] - dR -dC) in hashes:
           corner_list = tuple(sorted([coord, corner, (corner[0] + dC, corner[1] - dR), (corner[0] + dC -dR, corner[1] - dR -dC)]))
           complete_squares.append(corner_list)

    return complete_squares



def HasRightCorner(coord, hashes, gridwidth):
    # Return list of all coordinates with r >= current and c > current
    r, c = coord
    right_corners = {(newrow, newcol) for newcol in range(c, gridwidth) for newrow in range(r, gridwidth) if (newrow, newcol) != coord}
    return set.intersection(right_corners, hashes)



def Solve(grid):
    gridwidth = len(grid[0])
    hashes = {(rownum, colnum) for rownum, row in enumerate(grid) for colnum, char in enumerate(row) if char == '#'}

    all_squares = set()

    # For each #, treat it as a top left corner - which means it needs at least one corner right / down right
    for h in hashes:
        all_squares.update(CompleteSquare(h, HasRightCorner(h, hashes, gridwidth), hashes))

    return len(all_squares)


print(f"Answer: {Solve(Load('input.txt'))}")
