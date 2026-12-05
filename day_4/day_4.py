from pulp import LpProblem, LpMinimize, LpBinary, LpStatus, lpSum, getSolver, value


def load_input(f):
    inputL = []
    with open(f) as f:
        for line in f.readlines():
            row = list(line.strip())
            inputL.append(row)
    return inputL

def load_input_strip_newlines(f):
    inputL = ""
    with open(f) as f:
        for line in f.readlines():
            row = (line.strip())
            inputL += row
    return inputL

def min_period_length(row):
    for L in range(1, len(row) + 1):
        if not check_clash(row, L):
            return L
    return len(row)

def check_clash(row, L):
    slots = []
    for i in range(L):
        slots.append(set())
    for pos in range(len(row)):
        if row[pos] != '?':
            slots[pos%L].add(row[pos]) 
    for slot_set in slots:
        if len(slot_set) > 1:
            return True
    return False

def repair_barcode(inputL):
    n = len(inputL)
    cnt = 0
    for i in range(n): # for each barcode
        pick = []
        m = len(inputL[i])
        
        model = LpProblem('minimize_turns', LpMinimize)
        solver = getSolver('PULP_CBC_CMD', msg=False) # no idea what this solver is

        for j in range(m):
            pick.append(model.add_variable(f'L_{j}', cat=LpBinary))

        length = model.add_variable('l', lowBound=1, upBound=m)
        model.addConstraint(lpSum(pick) == 1, 'choose_one')
        model.addConstraint(length == lpSum(((k + 1) * pick[k]) for k in range(m)), 'check_thing')

        for k in range(m):
            L = k + 1
            if check_clash(inputL[i], L):
                    model.addConstraint(pick[k] == 0, f"limit_k_{k}")

        model += length
        status = model.solve(solver=solver)
        raw_val = value(length)
        if LpStatus[status] == "Optimal" and isinstance(raw_val, (int, float)):
            cnt += round(raw_val)

    return cnt
    

def main():
    inputL = load_input("input.txt")
    print(repair_barcode(inputL))
    
    inputL_oneline = load_input_strip_newlines("input.txt")
    print(min_period_length(list(inputL_oneline)))

if __name__ == '__main__':
    main()