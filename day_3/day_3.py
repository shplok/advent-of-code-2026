def load_input(f):
    inputL = []
    with open(f) as f:
        for line in f.readlines():
            row = list(line.strip())
            inputL.append(row)
    return inputL

def count_squares(inputL):
    '''
    determine if square, 
    i.e.

    - start with top left #
    - spread right until row is complete, whilst...
        - check for another #, if exists,
            - calculate the distance, i.e. diff =  x_2 - x_1
            - look for # at x_1 + diff on the y
            - look for # at x_2 + diff on the y
            - if all corner points contain #:
                - inc cnt
    '''
    DIMENSION = len(inputL)
    cnt = 0
    start_x = 0
    start_y = 0
    curr_y = 0

    while start_x < len(inputL) and start_y < len(inputL[0]):
        if inputL[start_x][start_y] == '#':
            for curr_x in range(start_x, DIMENSION):
                if inputL[curr_x][curr_y] == '#':
                    diff = curr_x - start_x
                    if start_y + diff < DIMENSION and start_x + diff < DIMENSION:
                        if inputL[curr_x][curr_y + diff] == '#' and inputL[curr_x + diff][curr_y + diff] == '#':
                            cnt += 1

        start_x += 1 
        start_y += 1 # after completing the row  
    return cnt


def main():
    inputL = load_input("input.txt")
    print(f" rows: {len(inputL)}, cols: {len(inputL[0])}")
    print(count_squares(inputL))

if __name__ == '__main__':
    main()