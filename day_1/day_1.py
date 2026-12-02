from collections import Counter


freqs = {}
top3 = []
cnt = 0


def load_input(f):
    with open(f) as f:
        inputL = f.read().splitlines()
    return inputL

def gather_freqs(inputL):
    for num in inputL:
            conv = int(num)
            if conv not in freqs:
                freqs[conv] = 1
            else:
                freqs[conv] += 1
    return freqs

def top_3_elements(inputL):
    freqs = gather_freqs(inputL)
    top3 = Counter(freqs).most_common(3)

    cnt = top3[0][0] * top3[1][0] * top3[2][0]
    print(f"top3: {cnt} \n")

def bottom_3_elements(inputL):
    freqs = gather_freqs(inputL)
    bottom3 = Counter(freqs).most_common()[-3:]

    cnt = bottom3[0][0] * bottom3[1][0] * bottom3[2][0]
    print(f"bottom3: {cnt} \n")


def main():
    inputL = load_input("input.txt")
    top_3_elements(inputL)
    bottom_3_elements(inputL)


if __name__ == '__main__':
    main()
    