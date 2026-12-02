mapping = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

def load_input(f):
    with open(f) as f:
        inputL = f.read().strip()
    return inputL

def red_distance(inputL):
    # given an infinite string of roygbv... 
    # find distance to target from curr, then add that distance to cnt
    # starting at the first red element
    curr = mapping["r"]
    cnt = 0

    for ch in inputL:
        targ = mapping[ch]
        diff = 6 if targ == curr else (targ - curr) % 6
        cnt += diff
        curr = targ

    return cnt

def max_rearrange(inputL):
    # rearrange program to maximize
    # start on red, use up all reds, then go to max (farthest away), and do that too
    curr = mapping["r"]
    max_dist = 0
    ch = 0 

    cnt += (inputL.count("r") * 6) + 5 + (inputL.count("v") * 6) + 5 + (inputL.count(""))


def main():
    inputL = load_input("input.txt")
    print(red_distance(inputL))


if __name__ == '__main__':
    main()