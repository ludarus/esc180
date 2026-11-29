import numpy as np

def print_matrix(M_lol):
    print(np.array(M_lol))

def get_lead_ind(row):
    # iterate like a NOOOb
    for i in range(len(row)):
        if row[i] != 0:
            return i
    return len(row)

def get_row_to_swap(M, start_i):
    #iterate thru rows
    leftistIdx = get_lead_ind(M[start_i])
    leftistRow = start_i
    for r in range(start_i + 1, len(M)):
        # check rows below for lowest
        if get_lead_ind(M[r]) < leftistIdx:
            leftistRow = r
            leftistIdx = get_lead_ind(M[r])
    return leftistRow

def 


if __name__ == "__main__":
    M1 = [[0, 0, 1, 0, 2],
          [1, 0, 2, 3, 4],
          [3, 0, 4, 2, 1],
          [1, 0, 1, 1, 2]]
    print_matrix(M1)
    print(get_lead_ind(M1[0]))
