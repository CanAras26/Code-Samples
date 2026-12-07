import sys

#This python code is one of my homework assignments for the CS 333 Algorithm Analysis course. This is a dynamic
#programming algorithm which determines how long water will flow. Lines 1-37 takes and converts the input.
#Lines 39-67 is the dynamic programming algorithm that determines the maximum flow length of water.
#The input is a grid which is a topographical map where each cell shows the height of the surface. Water has to flow
#from large number to a small number. The length of the longest decreasing sequence shows the maximum flow of water.
#Water can start from any of the cells so dynamic programming was required to solve this assignment.
#I provided test inputs to run this code. Each test file is in the same path with the code.
#To run the test files, you should open command prompt for the path of the python file and enter the command:
#python drainage.py test1.txt (id of the test file). If this does not work, try: py drainage.py test1.txt

def drainage():
    if len(sys.argv) < 2:
        print("Usage: python drainage.py <file_name>")
        return

    filename = sys.argv[1]

    try:
        with open(filename, 'r') as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")
        return

    if not lines:
        return

    first_line = lines[0].strip().split()
    r = int(first_line[0])
    c = int(first_line[1])

    grid = []
    for i in range(1, r + 1):
        row = list(map(float, lines[i].strip().split()))
        grid.append(row)

    cells = []
    for i in range(r):
        for j in range(c):
            cells.append((grid[i][j], i, j))

    cells.sort(key=lambda x: x[0])

    dp = []
    for i in range(r):
        row = []
        for j in range(c):
            row.append(1)
        dp.append(row)

    for i in range(len(cells)):
        flows = []
        if (cells[i][1]-1 > -1) and (grid[cells[i][1]][cells[i][2]] >  grid[cells[i][1]-1][cells[i][2]]):
            flows.append(dp[cells[i][1]-1][cells[i][2]] + 1)
        if (cells[i][2]+1 < len(grid[0])) and (grid[cells[i][1]][cells[i][2]] >  grid[cells[i][1]][cells[i][2]+1]):
            flows.append(dp[cells[i][1]][cells[i][2]+1] + 1)
        if (cells[i][1]+1 < len(grid)) and (grid[cells[i][1]][cells[i][2]] >  grid[cells[i][1]+1][cells[i][2]]):
            flows.append(dp[cells[i][1]+1][cells[i][2]] + 1)
        if (cells[i][2]-1 > -1) and (grid[cells[i][1]][cells[i][2]] >  grid[cells[i][1]][cells[i][2]-1]):
            flows.append(dp[cells[i][1]][cells[i][2]-1] + 1)

        if len(flows) > 0:
            dp[cells[i][1]][cells[i][2]] = max(flows)
        else:
            dp[cells[i][1]][cells[i][2]] = 1

    overall_max = max(max(row) for row in dp)
    print(overall_max)

if __name__ == '__main__':
    drainage()
