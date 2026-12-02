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
    rev_mapping = {"r":0, "v":5, "b":4, "g":3, "y":2, "o":1}
    # rearrange program to maximize
    # start on red, use up all reds, then go to max (farthest away), and do that too
    cnt = 0
    curr = "r"
    for key in rev_mapping:
        if key in inputL:
            if key == curr:
                cnt += inputL.count(key) * 6
            else:
                cnt += (rev_mapping[key] - rev_mapping[curr]) % 6 + ((inputL.count(key) - 1) * 6)
            curr = key
            
    return cnt


def main():
    inputL = load_input("input.txt")
    print(f"{red_distance(inputL)} \n")
    print(f"{max_rearrange(inputL)} \n")


if __name__ == '__main__':
    main()