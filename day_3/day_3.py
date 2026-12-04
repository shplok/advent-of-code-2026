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
    return


def main():
    inputL = load_input("input.txt")
    print(f" rows: {len(inputL)}, cols: {len(inputL[0])}")
    print(count_squares(inputL))

if __name__ == '__main__':
    main()