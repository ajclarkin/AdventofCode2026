from turtle import right
def Load(file):
    with open(file) as f:
        return f.read().split()



def CompleteSquare(coord, right_corners, hashes):
    # This checks each possible pairing of valid starting and right_corners and returns
    # how many make squares
    
    r, c = coord

    total = set()
    for corner in right_corners:
       dR = corner[0] - r
       dC = corner[1] - c 



       if (corner[0] + dC, corner[1] - dR) in hashes and (corner[0] + dC -dR, corner[1] - dR -dC) in hashes:
           corner_list = tuple(sorted([coord, corner, (corner[0] + dC, corner[1] - dR), (corner[0] + dC -dR, corner[1] - dR -dC)]))
           total.add(corner_list)

    print(total)
    return len(total)



def HasRightCorner(coord, hashes, gridwidth):
    # Return list of all coordinates with r >= current and c > current
    r, c = coord
    right_corners = {(newrow, newcol) for newcol in range(c, gridwidth) for newrow in range(r, gridwidth) if (newrow, newcol) != coord}
    return set.intersection(right_corners, hashes)



def Solve(grid):
    gridwidth = len(grid[0])
    hashes = {(rownum, colnum) for rownum, row in enumerate(grid) for colnum, char in enumerate(row) if char == '#'}

    total = 0

    # For each #, treat it as a top left corner - which means it needs at least one corner right / down right
    for h in hashes:
        total += CompleteSquare(h, HasRightCorner(h, hashes, gridwidth), hashes)


    return total


# print(Solve(Load('example2_1.txt')))
# print(Solve(Load('example2_2.txt')))
# print(Solve(Load('example2_3.txt')))
# print(Solve(Load('example2_4.txt')))
# print(Solve(Load('example2_5.txt')))
print(Solve(Load('example2_6.txt')))
# print(f"Answer: {Solve(Load('example2_1.txt'))}")
# print(f"Answer: {Solve(Load('input.txt'))}")
