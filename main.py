def read_maze():
    in_str = input("Input file name: ")
    l = []
    with open(in_str) as f:
        while char := f.read(1):
            l.append(char)

    numbers = []
    k = 0
    while len(numbers) < 2:
        num = ''
        while l[k].isdigit():
            num += l[k]
            k += 1
        if num:
            numbers.append(int(num))
        k += 1
    x, y = numbers

    cells = [c for c in l[k:] if c != '\n']

    matrix = []
    k = 0
    for i in range(y):
        matrix.append([])
        for j in range(x):
            if cells[k] == "#":
                matrix[i].append(0)
            elif cells[k] == ".":
                matrix[i].append(1)
            elif cells[k] == "s":
                matrix[i].append(-1)
            elif cells[k] == "g":
                matrix[i].append(2)
            else:
                raise ValueError(f"Unknown character {cells[k]!r} at row {i}, column {j}")
            k += 1
    for i in range(y):
        for j in range(x):
            print(matrix[i][j], end=' ')
        print()
    return matrix, x, y


class Node:
    def __init__(self, position, parent, move, rolling_cost, maze):
        self.position = position
        self.parent = parent
        self.move = move
        self.rolling_cost = rolling_cost
        self.maze = maze

    def explore(self, frontier, already_explored, maze_x, maze_y):
        if self.maze[self.position[0]][self.position[1]] == 2:
            return self
        else:
            already_explored.append(self)
            a = True
            b = True
            c = True
            d = True
            if self.position[0] == maze_y - 1:
                a = False
            if self.position[0] == 0:
                b = False
            if self.position[1] == 0:
                c = False
            if self.position[1] == maze_x - 1:
                d = False
            if a and self.maze[self.position[0] + 1][self.position[1]] != 0:
                check = True
                for i in frontier + already_explored:
                    if i.position[0] == self.position[0] + 1 and i.position[1] == self.position[1]:
                        check = False
                        break
                if check:
                    add = Node([self.position[0] + 1, self.position[1]], self, 'down', self.rolling_cost + 1, self.maze)
                    frontier.append(add)
            if b and self.maze[self.position[0] - 1][self.position[1]] != 0:
                check = True
                for i in frontier + already_explored:
                    if i.position[0] == self.position[0] - 1 and i.position[1] == self.position[1]:
                        check = False
                        break
                if check:
                    add = Node([self.position[0] - 1, self.position[1]], self, 'up', self.rolling_cost + 1, self.maze)
                    frontier.append(add)
            if c and self.maze[self.position[0]][self.position[1] - 1] != 0:
                check = True
                for i in frontier + already_explored:
                    if i.position[0] == self.position[0] and i.position[1] == self.position[1] - 1:
                        check = False
                        break
                if check:
                    add = Node([self.position[0], self.position[1] - 1], self, 'left', self.rolling_cost + 1, self.maze)
                    frontier.append(add)
            if d and self.maze[self.position[0]][self.position[1] + 1] != 0:
                check = True
                for i in frontier + already_explored:
                    if i.position[0] == self.position[0] and i.position[1] == self.position[1] + 1:
                        check = False
                        break
                if check:
                    add = Node([self.position[0], self.position[1] + 1], self, 'right', self.rolling_cost + 1, self.maze)
                    frontier.append(add)
            return False

def begin_backtrack(node):
    parent_list = []
    action_list = []
    coords_list = []
    while(node.parent):
        parent_list.append(node.parent)
        action_list.append(node.move)
        coords_list.append((node.position[0],node.position[1]))
        node = node.parent
    coords_list.append((node.position[0], node.position[1]))
    parent_list.reverse()
    action_list.reverse()
    coords_list.reverse()
    master_list = [parent_list, action_list, coords_list]
    return master_list


def solve_maze():
    x = 0
    y = 0
    maze, x, y = read_maze()
    startx = 0
    starty = 0
    endx = 0
    endy = 0
    alr_exp = []
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == -1:
                startx = j
                starty = i
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == 2:
                endx = j
                endy = i
    main_frontier = []
    StartNode = Node([starty, startx],None,'none',0,maze)
    main_frontier.append(StartNode)
    while(main_frontier!=[]):
        minim = 999999999999999
        mark = ''
        for i in main_frontier:
            if (i.rolling_cost+(abs(i.position[0]-endy)+abs(i.position[1]-endx)))<minim:
                minim = i.rolling_cost + abs(i.position[0] - endy) + abs(i.position[1] - endx)
                mark = i
        if(mark.explore(main_frontier, alr_exp, x, y)==False):
            main_frontier.remove(mark)
        else:
            pass
            solution = begin_backtrack(mark)
            out = open("solution.txt","w")
            master_string = 'Moves that need to be taken to solve this maze:'
            for i in solution[1]:
                master_string+=' '+i
            master_string+='\n'+'Coordinates of the solution path to this maze:'+'\n'
            for i in solution[2]:
                master_string+=str(i[0])+' '
                master_string+=str(i[1])+'\n'
            out.write(master_string)
            out.close()
            break

solve_maze()
#TODO ADD README
