def load_input(f):
    inputL = []
    with open(f) as f:
        for line in f.readlines():
            row = list(line.strip())
            inputL.append(row)
    return inputL

def count_squares(inputL):
    cnt = 0
    rows = len(inputL)
    cols = len(inputL[0])

    for row in range(rows-1):
        for col in range(cols-1):
            if inputL[row][col] == '#':
                for d in range(1, cols):
                    if col + d < cols and row + d < rows:
                        if (
                            inputL[row][col + d] == '#' and
                            inputL[row + d][col] == '#' and
                            inputL[row + d][col + d] == '#'
                        ):
                            cnt += 1
    return cnt

def count_squares_with_rotation(inputL):
    found = set()
    rows = len(inputL)
    cols = len(inputL[0])
    allem = []
    
    for row in range(rows):
        for col in range(cols):
            if inputL[row][col] == '#':
                allem.append((row,col))

    trees = set(allem)
    
    for i, (r1, c1) in enumerate(allem):
        for j in range(i + 1, len(allem)):
            r2, c2 = allem[j]
            dr = r2 - r1
            dc = c2 - c1

            if (r2 - dc, c2 + dr) in trees and (r1 - dc, c1 + dr) in trees:
                corners = tuple(sorted([(r1, c1), (r2, c2), (r2 - dc, c2 + dr), (r1 - dc, c1 + dr)]))
                found.add(corners)

            if (r2 + dc, c2 - dr) in trees and (r1 + dc, c1 - dr) in trees:
                corners = tuple(sorted([(r1, c1), (r2, c2), (r2 + dc, c2 - dr), (r1 + dc, c1 - dr)]))
                found.add(corners)

    return len(found)


def main():
    inputL = load_input("input.txt")
    print(f" rows: {len(inputL)}, cols: {len(inputL[0])}")
    print(count_squares(inputL))
    print(count_squares_with_rotation(inputL))

if __name__ == '__main__':
    main()