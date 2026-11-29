<<<<<<< HEAD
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
=======
# ESC180 Lab 8: Recursion
# Full questions and examples: Lab 8 Handout.pdf
# For each recursive function, find the base case and the recursive step first.
# Implement and test one function at a time.

# QUESTION 1. MULTIPLICATION WITHOUT *
# Part A:
#   Base case: b == 0 -> return 0
#   Recursive step: times(a, b) = a + times(a, b - 1)
#
# part c: call tree for times(2, 3)
#   times(2, 3)                    returns 2 + 2 + 2 + 0 = 6
#   |
#   +-- times(2, 2)                returns 2 + 2 + 0 = 4
#       |
#       +-- times(2, 1)            returns 2 + 0 = 2
#           |
#           +-- times(2, 0)        returns 0  (base case)
#
# Part D:  O(b)

# Part B: Return a * b recursively, using only addition. b is a nonnegative
# integer. Do not use loops, the * operator, or the math module.
def times(a, b):
    if b == 0:
        return 0
    return a + times(a, b - 1)


# QUESTION 2. SUM OF DIGITS
# Return the sum of the digits of the nonnegative integer n, recursively.
# Example: digit_sum(123) returns 6.
def digit_sum(n):
    # raise NotImplementedError
    if n < 10:
        return n
    return digit_sum(n // 10) + n % 10


# QUESTION 3. REMAINDER WITHOUT %, //, *, /
# Return a % b for positive integers a and b. Do not use loops, the %, //, *,
# or / operators, or the math module.
def remainder(a, b):
    # raise NotImplementedError
    if b > a:
        return a
    return remainder(a - b, b)


# QUESTION 4. LINEAR SEARCH
# Return the index of e in L, recursively. Do not use loops or L.index().
# len() and slicing are allowed. Example: linear_search([5, 8, 2, 9], 2) returns 2.
def linear_search(L, e):
    l = len(L)

    def recurse(L, e):
        if L[0] == e:
            return l - len(L)
        return recurse(L[1::], e)

    return recurse(L, e)
    # raise NotImplementedError


# QUESTION 5. INTERLEAVE
# L1 and L2 have the same length. Return [L1[0], L2[0], L1[1], L2[1], ...].
# Do not use loops.
# Example: interleave([1, 2, 3], ["a", "b", "c"]) returns [1, "a", 2, "b", 3, "c"].
def interleave(L1, L2):
    if len(L1) == 0:
        return []
    return [L1[0], L2[0]] + interleave(L1[1:], L2[1:])


# QUESTION 6. REVERSING A LIST IN PLACE
# Reverse L in place. Do not use loops or slicing. Return nothing.
# Hint: Write a helper function that calls itself. See the handout.
def reverse_rec(L):
    def recurse(L, l=0, r=len(L) - 1):
        if r <= l:
            return
        L[l], L[r] = L[r], L[l]
        l += 1
        r -= 1
        recurse(L, l, r)

    recurse(L)
    # raise NotImplementedError


# QUESTION 7. PRINTING FROM THE MIDDLE
# len(L) is odd. Print L[n//2] L[n//2-1] L[n//2+1] ... L[0] L[n-1].
# Do not use loops, and do not print a list. Print only single elements.
# Example: for [0, 1, 2, 3, 4, 5, 6], print 3 2 4 1 5 0 6.
# The handout does not give a function name. This name is a placeholder.
def zigzag1(L):
    # Hint from the handout: prints L[0] L[n-1] L[1] L[n-2] ... L[n//2].
    if len(L) == 0:
        print()
    elif len(L) == 1:
        print(L[0])
    else:
        print(L[0], L[-1], end=" ")
        zigzag1(L[1:-1])


def print_from_middle(L):
    mid = len(L) // 2
    zigzag1(L[mid:] + L[:mid])
    # raise NotImplementedError


# QUESTION 8. RECURSION PRACTICE WITH LLMS
# Get three recursion problems from an LLM (see the handout for the prompt).
# Solve at least two yourself, test them on the LLM's test cases, and discuss
# the handout questions with a TA. Put your solutions below.
#
# The three problems below were generated by an LLM (Claude) with the
# handout's prompt. Do not use loops. Check the test cases yourself too:
# the handout says that LLMs can make mistakes in expected outputs.


# PRACTICE PROBLEM 1 (easy). COUNT OCCURRENCES
# Return the number of times e appears in the list L, recursively.
#   count_occurrences([1, 2, 1, 3, 1], 1)    -> 3
#   count_occurrences([], 5)                 -> 0
#   count_occurrences(["a", "b", "a"], "c")  -> 0
def count_occurrences(L, e):
    def recurse(L, count):
        if not L:
            return count
        if L[0] == e:
            count += 1
        return recurse(L[1::], count)

    return recurse(L, 0)


def count_occurrences_gemini(L, e):
    if not L:
        return 0
    return (1 if L[0] == e else 0) + count_occurrences_gemini(L[1:], e)


# PRACTICE PROBLEM 2 (medium). PALINDROME
# Return True if the string s reads the same forwards and backwards,
# and False otherwise, recursively.
#   is_palindrome("racecar")  -> True
#   is_palindrome("ab")       -> False
#   is_palindrome("")         -> True
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] == s[-1]:
        return is_palindrome(s[1:-1])
    else:
        return False


def is_palindrome_gemini(s):
    def helper(l, r):
        if l >= r:
            return True
        if s[l] != s[r]:
            return False
        return helper(l + 1, r - 1)

    return helper(0, len(s) - 1)


# PRACTICE PROBLEM 3 (hard). GRID PATHS
# A grid has rows rows and cols cols (both at least 1). You start in the
# top-left cell and can move only one cell right or one cell down. Return the
# number of different paths to the bottom-right cell, recursively.
#   count_paths(2, 2)  -> 2
#   count_paths(3, 3)  -> 6
#   count_paths(1, 5)  -> 1
def count_paths(rows, cols):
    count = 0

    def recurse(x, y):
        nonlocal count
        if x == cols and y == rows:
            count += 1
            return
        if x < cols:
            recurse(x + 1, y)
        if y < rows:
            recurse(x, y + 1)

    recurse(1, 1)
    return count


def count_paths_gemini(rows, cols):
    if rows == 1 or cols == 1:
        return 1
    return count_paths_gemini(rows - 1, cols) + count_paths_gemini(rows, cols - 1)


# all llm cases are correct. it is able to independently verify in its own env with tools
# yes appropiate level
# llms solution was less readable instantly to me, but that is inevitable, because i didnt write the code. probably more elegeant on average also
# for learning - at solving problems. probably have a time limimt you have to spend struggling with the idea. there are ways of getting llms not to give you the answer. sometimes you just have to be paitent -- maybe tackle it after a walk or sleep. takes time


# QUESTION 9. SPLITTING A LIST
# Loops are allowed. Split L into sublists separated by any element of seps.
# Example: split_list([1, 2, 6, 4, 5, 3, 7], [3, 6]) returns [[1, 2], [4, 5], [7]].
# Hint: First write a helper that splits by one separator. See the handout.


# the thing but one sep
def _split_by_one(L, sep):
    res = []
    current = []
    for item in L:
        if item == sep:
            if current:
                res.append(current)
                current = []
        else:
            current.append(item)
    if current:
        res.append(current)
    return res


# we make everyting one sep :think:
def split_list(L, seps):
    if not L:
        return []
    if not seps:
        return [L[:]]
    first_sep = seps[0]
    normalized = [first_sep if item in seps else item for item in L]
    return _split_by_one(normalized, first_sep)


if __name__ == "__main__":
    # Q1: times
    assert times(2, 3) == 6
    assert times(0, 5) == 0
    assert times(5, 0) == 0
    assert times(-2, 3) == -6

    # Q2: digit_sum
    assert digit_sum(123) == 6
    assert digit_sum(0) == 0
    assert digit_sum(999) == 27

    # Q3: remainder
    assert remainder(7, 3) == 1
    assert remainder(6, 3) == 0
    assert remainder(2, 5) == 2

    # Q4: linear_search
    assert linear_search([5, 8, 2, 9], 2) == 2
    assert linear_search([5, 8, 2, 9], 5) == 0
    assert linear_search([5, 8, 2, 9], 9) == 3

    # Q5: interleave
    assert interleave([1, 2, 3], ["a", "b", "c"]) == [1, "a", 2, "b", 3, "c"]
    assert interleave([], []) == []

    # Q6: reverse_rec
    L = [1, 2, 3, 4]
    assert reverse_rec(L) is None and L == [4, 3, 2, 1]
    L2 = [1, 2, 3]
    reverse_rec(L2)
    assert L2 == [3, 2, 1]
    L3 = []
    reverse_rec(L3)
    assert L3 == []

    # Q7: print_from_middle
    print_from_middle([0, 1, 2, 3, 4, 5, 6])  # Expected: 3 2 4 1 5 0 6

    # Q8: LLM practice problems
    assert count_occurrences([1, 2, 1, 3, 1], 1) == 3
    assert count_occurrences([], 5) == 0
    assert count_occurrences(["a", "b", "a"], "c") == 0
    assert count_occurrences_gemini([1, 2, 1, 3, 1], 1) == 3
    assert count_occurrences_gemini([], 5) == 0
    assert count_occurrences_gemini(["a", "b", "a"], "c") == 0

    assert is_palindrome("racecar") is True
    assert is_palindrome("ab") is False
    assert is_palindrome("") is True
    assert is_palindrome_gemini("racecar") is True
    assert is_palindrome_gemini("ab") is False
    assert is_palindrome_gemini("") is True

    assert count_paths(2, 2) == 2
    assert count_paths(3, 3) == 6
    assert count_paths(1, 5) == 1
    assert count_paths_gemini(2, 2) == 2
    assert count_paths_gemini(3, 3) == 6
    assert count_paths_gemini(1, 5) == 1

    # Q9: split_list
    assert split_list([1, 2, 6, 4, 5, 3, 7], [3, 6]) == [[1, 2], [4, 5], [7]]
    assert split_list([3, 1, 2, 6, 3, 4, 6], [3, 6]) == [[1, 2], [4]]
    assert split_list([1, 2, 3], []) == [[1, 2, 3]]
    assert split_list([], [3, 6]) == []

    print("All tests passed!")
>>>>>>> 96a38f5e57b6a66da2f4cca9ea7c89f2593cd896
