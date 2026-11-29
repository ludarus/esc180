# q1
def times(a: float, b: int) -> float:
    # a * 0 = 0
    if b == 0:
        return 0
    # a * b = a + a * (b - 1)
    return a + times(a, b - 1)


# q2
def digit_sum(n: int) -> int:
    # a single digit is its own sum
    if n < 10:
        return n
    # last digit + sum of the rest
    return n % 10 + digit_sum(n // 10)


# q3
def remainder(a: int, b: int) -> int:
    # b no longer fits into a, so a is what's left
    if a < b:
        return a
    # a % b == (a - b) % b
    return remainder(a - b, b)


# q4
NOT_FOUND: int = -1


def linear_search[T](L: list[T], e: T) -> int:
    if len(L) == 0:
        return NOT_FOUND
    if L[0] == e:
        return 0
    # index in L[1:] is one less than the index in L
    rest_i: int = linear_search(L[1:], e)
    return NOT_FOUND if rest_i == NOT_FOUND else rest_i + 1


# q5
def interleave[T, U](L1: list[T], L2: list[U]) -> list[T | U]:
    if len(L1) == 0:
        return []
    head: list[T | U] = [L1[0], L2[0]]
    return head + interleave(L1[1:], L2[1:])


# q6
def _reverse_between[T](L: list[T], lo: int, hi: int) -> None:
    # pointers met or crossed: nothing left to swap
    if lo >= hi:
        return
    L[lo], L[hi] = L[hi], L[lo]
    _reverse_between(L, lo + 1, hi - 1)


def reverse_rec[T](L: list[T]) -> None:
    _reverse_between(L, 0, len(L) - 1)


# q7
def _print_middle_out[T](L: list[T]) -> None:
    # odd length, so we always bottom out at the single middle element
    if len(L) == 1:
        print(L[0], end="")
        return
    # inner elements first, then the outer pair
    _print_middle_out(L[1:-1])
    print("", L[0], L[-1], end="")  # "" gives the leading space


def print_from_middle[T](L: list[T]) -> None:
    _print_middle_out(L)
    print()


# q8
# do this one yourself: it's about your own practice with an LLM and talking it over with a TA


# q9
def _split_on[T](L: list[T], sep: T) -> list[list[T]]:
    chunks: list[list[T]] = [[]]
    for x in L:
        if x == sep:
            chunks.append([])  # start a new sublist
        else:
            chunks[-1].append(x)
    return chunks


def split_list[T](L: list[T], seps: list[T]) -> list[list[T]]:
    if len(seps) == 0:
        return [L[:]]
    # swap every separator for seps[0], then split on just that one
    first: T = seps[0]
    unified: list[T] = [first if x in seps else x for x in L]
    return _split_on(unified, first)


if __name__ == "__main__":
    # Q1
    print(times(2, 3))  # 6
    print(times(5, 0))  # 0

    # Q2
    print(digit_sum(123))  # 6
    print(digit_sum(0))  # 0

    # Q3
    print(remainder(17, 5))  # 2
    print(remainder(3, 7))  # 3
    print(remainder(10, 5))  # 0

    # Q4
    print(linear_search([5, 8, 2, 9], 2))  # 2
    print(linear_search([5, 8, 2, 9], 7))  # -1

    # Q5
    print(interleave([1, 2, 3], ["a", "b", "c"]))  # [1, 'a', 2, 'b', 3, 'c']

    # Q6
    L: list[int] = [1, 2, 3, 4, 5]
    reverse_rec(L)
    print(L)  # [5, 4, 3, 2, 1]
    L = [1, 2, 3, 4]
    reverse_rec(L)
    print(L)  # [4, 3, 2, 1]

    # Q7
    print_from_middle([0, 1, 2, 3, 4, 5, 6])  # 3 2 4 1 5 0 6
    print_from_middle([7])  # 7

    # Q9
    print(split_list([1, 2, 6, 4, 5, 3, 7], [3, 6]))  # [[1, 2], [4, 5], [7]]
