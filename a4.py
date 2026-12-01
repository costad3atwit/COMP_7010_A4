import heapq
import itertools
import math
import random
from fractions import Fraction
import time


# ========= PART A - Backtracking =========

# A1. Sudoku Solver
def parse(puzzle_string: str):
    grid = []
    if len(puzzle_string) != 81:
        raise ValueError("input must be 81 digits long to fill the board properly")
    for row in range(9):
        grid.append([int(puzzle_string[row*9 + column]) for column in range(9)])
    return grid

def is_legal(grid, row, column, digit):
    """True if digit can go at (row, column) without violating the row/column/3x3 box rules"""
    if digit in grid[row]:
        return False
    if any(grid[check_row][column] == digit for check_row in range(9)):
        return False
    box_row, box_column = 3 * (row // 3), 3 * (column // 3)
    for check_row in range(box_row, box_row + 3):
        for check_column in range(box_column, box_column + 3):
            if grid[check_row][check_column] == digit:
                return False
    return True

def solve(grid, order="row"):
    """
    if grid is complete (contains no 0's)
        report it
        return True #found
    for each option x (1-9)
        if grid + x is legal
            placements += 1
            if solve(grid+x, placements):
                return grid,placements #Stop
    return False #backtrack
    """
    grid = [grid_row[:] for grid_row in grid] #copy the grid
    placements = 0

    def givens_legal():
        # Reject puzzles whose given clues already conflict like P4
        for row in range(9):
            for column in range(9):
                digit = grid[row][column]
                if digit != 0:
                    grid[row][column] = 0
                    legal = is_legal(grid, row, column, digit)
                    grid[row][column] = digit
                    if not legal:
                        return False
        return True

    def next_cell():
        """Pick the next empty cell to fill, or None if the grid is complete."""
        if order == "row":
            for row in range(9):
                for column in range(9):
                    if grid[row][column] == 0:
                        return (row, column)
            return None
        elif order == "fewest":
            best_cell, best_option_count = None, 10
            for row in range(9):
                for column in range(9):
                    if grid[row][column] == 0:
                        option_count = sum(1 for digit in range(1, 10) if is_legal(grid, row, column, digit))
                        if option_count < best_option_count:
                            best_cell, best_option_count = (row, column), option_count
                            if option_count == 0:
                                return best_cell
            return best_cell
        else:
            raise ValueError(f"unknown order: {order}")

    def backtrack():
        nonlocal placements
        cell = next_cell()
        if cell is None:  # complete: no 0's left
            return True
        row, column = cell
        for digit in range(1, 10):
            if is_legal(grid, row, column, digit):
                grid[row][column] = digit
                placements += 1
                if backtrack():
                    return True
                grid[row][column] = 0  # undo
        return False  # backtrack

    if not givens_legal() or not backtrack():
        return (None, placements)
    return (grid, placements)

P1 = ("014000356003000048050063100"
      "000002004305010090192047060"
      "407030005900006400500784200")
P2 = ("091800000023050010500000000"
      "080003200070080006000001007"
      "800260105009305600010700090")
P3 = ("000080040000200900160700000"
      "080090500020000000000006009"
      "907010002052000084006040000")
P4 = ("714000356003000048050063100"
      "000002004305010090192047060"
      "407030005900006400500784200")

def test_a1():
    print("\nTest A1: Sudoku")
    def format_grid(grid):
        # AI DISCLAIMER. I used claude to write this formatting method so it's easier to visually confirm results
        if grid is None:
            return "No solution"
        lines = []
        for row_index, row in enumerate(grid):
            if row_index in (3, 6):
                lines.append("------+-------+------")
            blocks = [" ".join(map(str, row[start:start + 3])) for start in (0, 3, 6)]
            lines.append(" | ".join(blocks))
        return "\n".join(lines)
    
    #parse each example string from the pdf, run it in solve()
    start = time.perf_counter()
    P1_solved_row = solve(parse(P1),"row")
    P1_time_row = time.perf_counter() - start

    start = time.perf_counter()
    P1_solved_fewest = solve(parse(P1),"fewest")
    P1_time_fewest = time.perf_counter() - start
    print(f"P1 Solved Grid: \n{format_grid(P1_solved_row[0])}\nRow Order Placements: {P1_solved_row[1]}\nFewest Order Placements: {P1_solved_fewest[1]}")
    print(f"P1 Row Order Runtime: {P1_time_row}\nP1 Fewest Order Runtime: {P1_time_fewest}\n")

    start = time.perf_counter()
    P2_solved_row = solve(parse(P2),"row")
    P2_time_row = time.perf_counter() - start

    start = time.perf_counter()
    P2_solved_fewest = solve(parse(P2),"fewest")
    P2_time_fewest = time.perf_counter() - start
    print(f"P2 Solved Grid: \n{format_grid(P2_solved_row[0])}\nRow Order Placements: {P2_solved_row[1]}\nFewest Order Placements: {P2_solved_fewest[1]}")
    print(f"P2 Row Order Runtime: {P2_time_row}\nP2 Fewest Order Runtime: {P2_time_fewest}\n")

    start = time.perf_counter()
    P3_solved_row = solve(parse(P3),"row")
    P3_time_row = time.perf_counter() - start

    start = time.perf_counter()
    P3_solved_fewest = solve(parse(P3),"fewest")
    P3_time_fewest = time.perf_counter() - start
    print(f"P3 Solved Grid: \n{format_grid(P3_solved_row[0])}\nRow Order Placements: {P3_solved_row[1]}\nFewest Order Placements: {P3_solved_fewest[1]}")
    print(f"P3 Row Order Runtime: {P3_time_row}\nP3 Fewest Order Runtime: {P3_time_fewest}\n")

    start = time.perf_counter()
    P4_solved_row = solve(parse(P4),"row")
    P4_time_row = time.perf_counter() - start

    start = time.perf_counter()
    P4_solved_fewest = solve(parse(P4),"fewest")
    P4_time_fewest = time.perf_counter() - start
    print(f"P4 Solved Grid: \n{format_grid(P4_solved_row[0])}\nRow Order Placements: {P4_solved_row[1]}\nFewest Order Placements: {P4_solved_fewest[1]}")
    print(f"P4 Row Order Runtime: {P4_time_row}\nP4 Fewest Order Runtime: {P4_time_fewest}\n")

    #assert that results match expected from the pdf
    # print the solved grids for the report
    # print running time, order, and placements for 
    # each solve() call for a table in the report

#write explanation for the report on why "fewest" needs less placements

# A2. Certificate Check

def check_sudoku(puzzle, solution):
    """True only if solution is a valid, complete sudoku that agrees with every given of puzzle.
    puzzle may be the 81 character string or a parsed grid."""
    if isinstance(puzzle, str):
        puzzle = parse(puzzle)

    # solution is a 9x9 grid of digits 1-9
    if not isinstance(solution, list) or len(solution) != 9:
        return False
    for row in solution:
        if not isinstance(row, list) or len(row) != 9:
            return False
        if any(digit not in range(1, 10) for digit in row):
            return False

    # every row, column, and 3x3 block contains 1-9 exactly once
    all_digits = set(range(1, 10))
    for index in range(9):
        row_digits = solution[index]
        column_digits = [solution[row][index] for row in range(9)]
        box_row, box_column = 3 * (index // 3), 3 * (index % 3)
        block_digits = [solution[row][column]
                        for row in range(box_row, box_row + 3)
                        for column in range(box_column, box_column + 3)]
        for group in (row_digits, column_digits, block_digits):
            if set(group) != all_digits:
                return False

    # solution agrees with every given of puzzle
    for row in range(9):
        for column in range(9):
            given = puzzle[row][column]
            if given != 0 and solution[row][column] != given:
                return False

    return True

def test_a2():
    assert check_sudoku(P1,solve(parse(P1),order="row")[0])
    assert check_sudoku(P1,solve(parse(P1),order="fewest")[0])
    assert check_sudoku(P2,solve(parse(P2),order="row")[0])
    assert check_sudoku(P2,solve(parse(P2),order="fewest")[0])
    assert check_sudoku(P3,solve(parse(P3),order="row")[0])
    assert check_sudoku(P3,solve(parse(P3),order="fewest")[0])
    assert not check_sudoku(P4,solve(parse(P4),order="row")[0])
    assert not check_sudoku(P4,solve(parse(P4),order="fewest")[0])


# A3. N-Queens

def count_queens(n):
    """Count all n-queens solutions by backtracking: one queen per row, columns tried left to right.
    Returns (solutions, squares_tested) where squares_tested counts every safety test."""
    squares_tested = 0
    solutions = 0
    used_columns = set()
    used_diagonals = set()       # row - column is constant along a "\" diagonal
    used_anti_diagonals = set()  # row + column is constant along a "/" diagonal

    def is_safe(row, column):
        return (column not in used_columns
                and row - column not in used_diagonals
                and row + column not in used_anti_diagonals)

    def place_queen(row):
        nonlocal squares_tested, solutions
        if row == n:  # a queen in every row
            solutions += 1
            return
        for column in range(n):
            squares_tested += 1
            if is_safe(row, column):
                used_columns.add(column)
                used_diagonals.add(row - column)
                used_anti_diagonals.add(row + column)
                place_queen(row + 1)
                used_columns.remove(column)  # undo
                used_diagonals.remove(row - column)
                used_anti_diagonals.remove(row + column)

    place_queen(0)
    return (solutions, squares_tested)

def test_a3():
    print("\nTest A3: N-Queens")
    for n in range (4,13):
        start = time.perf_counter()
        solutions, squares_tested = count_queens(n)
        runtime = time.perf_counter() - start
        print(f"n = {n}\nSolutions: {solutions}\nSquares Tested: {squares_tested}\nn!: {math.factorial(n)}")
        print(f"n = {n} Runtime: {runtime}\n")
    assert count_queens(8) ==(92,15720)

# ========= PART B - Branch and bound =========

# B1. 0/1 knapsack
def knapsack_bb(items, W, bound="simple"):
    """
    sort items by value per kg
    waiting = [root]
    while waiting is not empty
        take the box with the largest ub (ties: deeper, then made first)
        if ub <= best: skip it #best may have improved since it was made
        for child in (with next item, without next item)
            boxes += 1
            if child is too heavy: dead
            if child value > best: child is the new best
            if child ub > best and child has items left: add to waiting
    """
    if bound not in ("simple", "fractional"):
        raise ValueError(f"unknown bound: {bound}")
    item_count = len(items)

    # sort by value per kg, highest first: (-ratio, index) pairs sort by ratio, ties by original order.
    # Fraction keeps the ratios exact so ties really are ties.
    ratios = sorted((-Fraction(value, weight), index) for index, (weight, value) in enumerate(items))
    order = [index for _, index in ratios]
    weights = [items[index][0] for index in order]
    values = [items[index][1] for index in order]

    def upper_bound(level, weight_so_far, value_so_far):
        """level is the index (in sorted order) of the next item to decide"""
        if level == item_count:
            return value_so_far
        free_space = W - weight_so_far
        if bound == "simple":
            # fill all free space at the value per kg of the next item
            return value_so_far + Fraction(free_space * values[level], weights[level])
        # fractional: whole items while they fit, then a fraction of the first that doesn't
        ub = Fraction(value_so_far)
        for next_item in range(level, item_count):
            if weights[next_item] <= free_space:
                free_space -= weights[next_item]
                ub += values[next_item]
            else:
                ub += Fraction(free_space * values[next_item], weights[next_item])
                break
        return ub

    # a box is (level, weight_so_far, value_so_far, decisions) where decisions are the
    # 1/0 choices for sorted items 0..level-1
    best_value, best_decisions = 0, []
    boxes = 1  #root
    made_count = 0
    waiting = []
    # heapq is a min-heap so the negation is necessary
    heapq.heappush(waiting, (-upper_bound(0, 0, 0), 0, made_count, (0, 0, 0, [])))

    while waiting:
        negative_ub, _, _, (level, weight_so_far, value_so_far, decisions) = heapq.heappop(waiting)
        if -negative_ub <= best_value or level == item_count:
            continue  # pruned because the current best improved
                      # since it was made or it's a leaf with nothing to open

        # Each box has two children, made in this order: with the next item, then without it.
        for taken in (1, 0):
            boxes += 1
            child_weight = weight_so_far + taken * weights[level]
            child_value = value_so_far + taken * values[level]
            if child_weight > W:
                continue  # too heavy so dead
            child_decisions = decisions + [taken]
            if child_value > best_value:
                best_value, best_decisions = child_value, child_decisions
            child_ub = upper_bound(level + 1, child_weight, child_value)
            if child_ub > best_value:
                made_count += 1
                heapq.heappush(waiting, (-child_ub, -(level + 1), made_count,
                                         (level + 1, child_weight, child_value, child_decisions)))

    # translate the sorted-order decisions back to the original item order
    take = [0] * item_count
    for sorted_index, taken in enumerate(best_decisions):
        take[order[sorted_index]] = taken
    return (best_value, take, boxes)

def knapsack_dp(items, W):
    """
    Copied from a1 with minor tweaks to fit this assignment
    """
    weights = [weight for weight, _ in items]
    profits = [value for _, value in items]
    if len(items) == 0:
        return 0, []
    tab = {}
    for i in range(len(weights)): #iterate over items
        for w in range(W+1): #iterate over bag weights
            if (i == 0 and weights[i] > w) or w == 0:
                #base case
                tab[(i,w)] = 0
            elif i == 0 and weights[i] <= w: #first row when the item can actually fit
                tab[(i,w)] = profits[i]
            elif weights[i] > w:
                #doesn't fit in bag
                tab[(i,w)] = tab[(i-1,w)]
            else:
                tab[(i,w)] = max(tab[(i-1,w)], profits[i] + tab[(i-1,w-weights[i])])
    take = [0] * len(weights)
    i, w = len(weights)-1, W
    while i >= 0:
        #if tab[(i,w)]==tab[(i-1,w)] this item wasn't included, move up
        #else this was included, mark it and move back by item weight
        if i == 0:
            if tab[(i,w)] != 0:
                take[i] = 1
        elif tab[(i,w)] != tab[(i-1,w)]:
            take[i] = 1
            w = w-weights[i]
        i = i-1
    return tab[(len(weights)-1,W)], take

def knapsack_brute(items, W):
    """Try every subset: for each item, branch on taking it or not. 2^n leaves.
    weight and value are carried down as running totals, so each subset costs O(1)."""
    best_value = 0

    def try_subsets(index, weight_so_far, value_so_far):
        nonlocal best_value
        if index == len(items):  # every item decided: this is one subset
            if weight_so_far <= W and value_so_far > best_value:
                best_value = value_so_far
            return
        weight, value = items[index]
        try_subsets(index + 1, weight_so_far + weight, value_so_far + value)  # take it
        try_subsets(index + 1, weight_so_far, value_so_far)                   # skip it

    try_subsets(0, 0, 0)
    return best_value

def test_b1():
    print("\nTest B1: 0/1 Knapsack")
    # tests from class
    assert knapsack_bb([(4, 40), (7, 42), (5, 25), (3, 12)], 10) == (65, [1, 0, 1, 0], 9)
    assert knapsack_bb([(2, 40), (4, 60), (3, 30)], 6) == (100, [1, 1, 0], 5)

    def make_instance(n, kind, rng):
        items = []
        for _ in range(n):
            weight = rng.randint(1, 30)
            value = rng.randint(1, 100) if kind == "random" else weight + 10
            items.append((weight, value))
        return items

    # experiment
    rng = random.Random(7010)
    test_n = [10, 20, 30, 40]
    kinds = ["random", "correlated"]
    bounds = ["simple", "fractional"]
    average_boxes = {}  # (n, kind, bound) -> average boxes over 10 instances
    for n in test_n:
        for kind in kinds:
            box_totals = {bound: 0 for bound in bounds}
            for _ in range(10):
                items = make_instance(n, kind, rng)
                W = sum(weight for weight, _ in items) // 2
                dp_value, dp_take = knapsack_dp(items, W)
                assert sum(t * weight for t, (weight, _) in zip(dp_take, items)) <= W
                assert sum(t * value for t, (_, value) in zip(dp_take, items)) == dp_value
                if n <= 20:
                    assert knapsack_brute(items, W) == dp_value
                for bound in bounds:
                    bb_value, bb_take, boxes = knapsack_bb(items, W, bound)
                    assert bb_value == dp_value
                    assert sum(t * weight for t, (weight, _) in zip(bb_take, items)) <= W
                    assert sum(t * value for t, (_, value) in zip(bb_take, items)) == bb_value
                    box_totals[bound] += boxes
            for bound in bounds:
                average_boxes[(n, kind, bound)] = box_totals[bound] / 10

    for n in test_n:
        for kind in kinds:
            print(f"n = {n}, kind = {kind}")
            print(f"Simple Bound Average Boxes: {average_boxes[(n, kind, 'simple')]}")
            print(f"Fractional Bound Average Boxes: {average_boxes[(n, kind, 'fractional')]}")
            print(f"Full Tree: {2 ** (n + 1) - 1}\n")

# B2. TSP

def tsp_bb(D, bound="levitin"):
    """
    D is an n × n table of road lengths (like weighted adjacency matrix)(whole numbers, D[i][j] = D[j][i]). The cities are 0, 1, …, n − 1. Every tour starts and ends at city 0.
    
    A box is a partial tour that starts at city 0. Its children add one unvisited city each, in increasing order.
    
    Symmetry trick: keep only tours in which city 1 comes before city 2. Skip  any child that adds city 2 while 
    city 1 is not yet in the path. Skipped boxes are not counted.
    
    lower_bound(D, path) is the bound from class. For each city, take its two shortest roads, but the roads 
    already in the path must be among them: count those first, then
    add the shortest other roads until the city has two. Add over all cities, divide by 2 and round up.

    bound="path": the length of the path so far, a much weaker lower bound.
    
    When a box has n − 1 cities, only one city is left, so the tour is fixed. Complete it (the
    last city, then back to 0), count it as a box and as a tour, and compare it with the best.

    Best-first: always open the waiting box with the smallest bound. On a tie, open the
    deeper box; if still tied, the box made first. Do not open a box whose bound ≥ the
    best tour so far.

    boxes counts the root plus every box you make, including complete tours."""
    if bound not in ("levitin", "path"):
        raise ValueError(f"unknown bound: {bound}")
    city_count = len(D)
    if city_count == 1:
        return (0, [0, 0], 1, 1)

    def tour_length(tour):
        return sum(D[tour[step]][tour[step + 1]] for step in range(len(tour) - 1))

    # every city's other cities, closest first, for picking the shortest roads in the levitin bound
    closest_cities = []
    for city in range(city_count):
        # (distance, other) pairs sort by distance, ties by city number
        roads = sorted((D[city][other], other) for other in range(city_count) if other != city)
        closest_cities.append([other for _, other in roads])

    def lower_bound(path):
        if bound == "path":
            return tour_length(path)
        # roads already in the path, listed for both of their cities
        path_neighbors = [[] for _ in range(city_count)]
        for step in range(len(path) - 1):
            path_neighbors[path[step]].append(path[step + 1])
            path_neighbors[path[step + 1]].append(path[step])
        total = 0
        for city in range(city_count):
            # count the path roads first
            roads = [D[city][neighbor] for neighbor in path_neighbors[city]]
            # then the shortest other roads until the city has two
            for other in closest_cities[city]:
                if len(roads) >= 2:
                    break
                if other not in path_neighbors[city]:
                    roads.append(D[city][other])
            total += sum(roads)
        return (total + 1) // 2 

    best_length, best_tour = math.inf, None
    boxes, tours = 1, 0  # the root
    made_count = 0 
    waiting = []

    def complete(path):
        #only one city is left so the tour is fixed. We count it as a box and a as a tour then compare with the best
        nonlocal best_length, best_tour, tours
        last_city = next(city for city in range(city_count) if city not in path)
        tour = path + [last_city, 0]
        tours += 1
        length = tour_length(tour)
        if length < best_length:
            best_length, best_tour = length, tour

    root = [0]
    if len(root) == city_count - 1:  # two cities therefore the root is already a fixed tour
        complete(root)
    else:
        # heapq is a min-heap so smallest bound first, then deepest, then made first
        heapq.heappush(waiting, (lower_bound(root), -1, made_count, root))

    while waiting:
        box_bound, _, _, path = heapq.heappop(waiting)
        if box_bound >= best_length:
            continue  # the best tour may have improved since this box was made

        # children add one unvisited city each, in increasing order
        for city in range(1, city_count):
            if city in path:
                continue
            if city == 2 and 1 not in path:
                continue  # symmetry trick: city 1 must come before city 2. not counted
            child = path + [city]
            boxes += 1
            if len(child) == city_count - 1:
                complete(child)
                continue
            child_bound = lower_bound(child)
            if child_bound < best_length:
                made_count += 1
                heapq.heappush(waiting, (child_bound, -len(child), made_count, child))

    return (best_length, best_tour, boxes, tours)

def tsp_brute(D):
    """
    Try every tour that starts and ends at city 0, keeping only those where city 1 comes
    before city 2 (the reverse of each tour is the same tour), so (n-1)!/2 tours are checked.
    Returns (length, tour, tours_checked)
    """
    city_count = len(D)
    if city_count <= 2:
        tour = list(range(city_count)) + [0]
        return (sum(D[tour[step]][tour[step + 1]] for step in range(len(tour) - 1)), tour, 1)
    best_length, best_tour = math.inf, None
    tours_checked = 0
    for order in itertools.permutations(range(1, city_count)):
        if order.index(1) > order.index(2):
            continue  # reverse of a tour already checked
        tours_checked += 1
        tour = [0, *order, 0]
        length = sum(D[tour[step]][tour[step + 1]] for step in range(len(tour) - 1))
        if length < best_length:
            best_length, best_tour = length, tour
    return (best_length, best_tour, tours_checked)

def test_b2():

    """
    Test: the five-city example from class (cities a, b, c, d, e = 0–4; a-b 3, a-c 1, a-d 5, a-e 8, b-c 6,
b-d 7, b-e 9, c-d 4, c-e 2, d-e 3) must give length 16, tour a-b-d-e-c-a, 11 boxes and 4 tours
with the Levitin bound. Write tsp_brute(D) that tries every tour, to check your answers.
Experiment. For n = 6, 7, …, 12 make 5 instances: n points with whole-number coordinates
from 0 to 100, and D[i][j] = the straight-line distance rounded to the nearest whole number.
Use the Levitin bound for every n, and the path bound and tsp_brute for n ≤ 10.
1. A table of the average number of boxes for each n and bound, next to the number of
tours brute force checks, (n − 1)!/2. 
2. One plot of these against n (logarithmic y-axis). """
    print("\nTest B2: TSP")
    D = [[0, 3, 1, 5, 8],
         [3, 0, 6, 7, 9],
         [1, 6, 0, 4, 2],
         [5, 7, 4, 0, 3],
         [8, 9, 2, 3, 0]]
    city_names = "abcde"
    length, tour, boxes, tours = tsp_bb(D, "levitin")
    brute_length, brute_tour, tours_checked = tsp_brute(D)
    print("Five-city example from class")
    print(f"Levitin Length: {length}\nLevitin Tour: {'-'.join(city_names[city] for city in tour)}")
    print(f"Levitin Boxes: {boxes}\nLevitin Tours: {tours}")
    print(f"Brute Force Length: {brute_length}\nBrute Force Tour: {'-'.join(city_names[city] for city in brute_tour)}")
    print(f"Brute Force Tours Checked: {tours_checked}\n")
    assert (length, tour, boxes, tours) == (16, [0, 1, 3, 4, 2, 0], 11, 4)  # a-b-d-e-c-a
    assert brute_length == 16

    def make_instance(n, rng):
        points = [(rng.randint(0, 100), rng.randint(0, 100)) for _ in range(n)]
        return [[round(math.dist(points[i], points[j])) for j in range(n)] for i in range(n)]

    def check_tour(D, length, tour):
        # tour visits every city once, starts and ends at 0, and has the reported length
        assert tour[0] == 0 and tour[-1] == 0
        assert sorted(tour[:-1]) == list(range(len(D)))
        assert sum(D[tour[step]][tour[step + 1]] for step in range(len(tour) - 1)) == length

    # experiment
    rng = random.Random(7010)
    test_n = range(6, 13)
    average_boxes = {}  # (n, bound) -> average boxes over 5 instances
    for n in test_n:
        box_totals = {"levitin": 0, "path": 0}
        for _ in range(5):
            D = make_instance(n, rng)
            levitin_length, levitin_tour, levitin_boxes, _ = tsp_bb(D, "levitin")
            check_tour(D, levitin_length, levitin_tour)
            box_totals["levitin"] += levitin_boxes
            if n <= 10:
                brute_length, _, tours_checked = tsp_brute(D)
                assert tours_checked == math.factorial(n - 1) // 2
                assert levitin_length == brute_length
                path_length, path_tour, path_boxes, _ = tsp_bb(D, "path")
                check_tour(D, path_length, path_tour)
                assert path_length == brute_length
                box_totals["path"] += path_boxes
        average_boxes[(n, "levitin")] = box_totals["levitin"] / 5
        if n <= 10:
            average_boxes[(n, "path")] = box_totals["path"] / 5

    for n in test_n:
        print(f"n = {n}")
        print(f"Levitin Bound Average Boxes: {average_boxes[(n, 'levitin')]}")
        if n <= 10:
            print(f"Path Bound Average Boxes: {average_boxes[(n, 'path')]}")
        print(f"Brute Force Tours (n-1)!/2: {math.factorial(n - 1) // 2}\n")

# ========= PART C =========

# done by hand, images included in pdf writeup

if __name__ == "__main__":
    arr = parse("014000356003000048050063100"
          "000002004305010090192047060"
          "407030005900006400500784200")
    for row in arr:
        print(*row)