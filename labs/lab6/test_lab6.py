import io
import contextlib
import importlib.util
import pathlib

import numpy as np

# the lab answers live in q1-8.py (hyphen means a plain import won't work)
_spec = importlib.util.spec_from_file_location(
    "lab6", pathlib.Path(__file__).with_name("q1-8.py")
)
assert _spec is not None and _spec.loader is not None
lab6 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lab6)


# run a lab6 function but swallow all the debug prints so the test
# output stays readable
def quiet(fn, *args, **kwargs):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        result = fn(*args, **kwargs)
    return result


def approx_equal(a, b, tol=1e-9):
    if len(a) != len(b):
        return False
    return all(abs(x - y) < tol for x, y in zip(a, b))


# ---------------------------------------------------------------------------
# unit tests for the helper functions (Q2-Q5)
# ---------------------------------------------------------------------------
def test_helpers():
    print("=== helper function tests ===")

    # get_lead_ind
    assert lab6.get_lead_ind([0, 0, 5, 2]) == 2
    assert lab6.get_lead_ind([3, 0, 0]) == 0
    assert lab6.get_lead_ind([0, 0, 0]) == 3   # all zeros -> len
    print("get_lead_ind ok")

    # get_row_to_swap (example from handout Q3)
    M = [[5, 6, 7, 8],
         [0, 0, 0, 1],
         [0, 0, 5, 2],
         [0, 1, 0, 0]]
    assert lab6.get_row_to_swap(M, 1) == 3
    print("get_row_to_swap ok")

    # add_rows_coefs
    assert lab6.add_rows_coefs([1, 2, 3], 2, [1, 1, 1], 3) == [5, 7, 9]
    assert lab6.add_rows_coefs([4, 6], 0.5, [2, 2], -1) == [0.0, 1.0]
    print("add_rows_coefs ok")

    # eliminate (example from handout Q5)
    M = [[5, 6, 7, 8],
         [0, 0, 1, 1],
         [0, 0, 5, 2],
         [0, 0, 7, 0]]
    lab6.eliminate(M, 1, 2)
    expected = [[5, 6, 7, 8],
                [0, 0, 1, 1],
                [0, 0, 0, -3],
                [0, 0, 0, -7]]
    assert M == expected, M
    print("eliminate ok")
    print()


# ---------------------------------------------------------------------------
# given forward step test (Example 1 from the sample run)
# ---------------------------------------------------------------------------
def test_forward_given():
    print("=== given forward_step test (sample run example 1) ===")
    M = [[0, 0, 1, 0, 2],
         [1, 0, 2, 3, 4],
         [3, 0, 4, 2, 1],
         [1, 0, 1, 1, 2]]
    quiet(lab6.forward_step, M)
    expected = [[1, 0, 2, 3, 4],
                [0, 0, 1, 0, 2],
                [0, 0, 0, -7, -7],
                [0, 0, 0, 0, 2]]
    assert all(approx_equal(M[i], expected[i]) for i in range(len(M))), M
    print("forward_step matches sample run\n")


# ---------------------------------------------------------------------------
# given solve test (Q8 example)
# ---------------------------------------------------------------------------
def test_solve_given():
    print("=== given solve test (handout Q8) ===")
    M = np.array([[1, -2, 3], [3, 10, 1], [1, 5, 3]])
    x = np.array([75, 10, -11])
    b = np.matmul(M, x)
    x_found = quiet(lab6.solve, M.tolist(), b.tolist())
    print("recovered:", x_found)
    assert approx_equal(x_found, [75, 10, -11], tol=1e-6)
    print("solve recovers the known x\n")


# ---------------------------------------------------------------------------
# new randomized tests: pick random invertible M and random x, make
# b = M @ x, then check solve() recovers x. compare against numpy too.
# ---------------------------------------------------------------------------
def test_solve_random():
    print("=== new randomized solve tests ===")
    rng = np.random.default_rng(1234)
    passed = 0
    trials = 200
    for t in range(trials):
        n = rng.integers(2, 6)  # size 2..5
        # build a matrix, redraw if it's close to singular
        while True:
            M = rng.integers(-9, 10, size=(n, n)).astype(float)
            if abs(np.linalg.det(M)) > 1e-6:
                break
        x = rng.integers(-20, 21, size=n).astype(float)
        b = M @ x

        x_found = quiet(lab6.solve, M.tolist(), b.tolist())
        x_numpy = np.linalg.solve(M, b)

        if not approx_equal(x_found, list(x), tol=1e-5):
            print(f"  FAIL trial {t}: n={n}")
            print("   M =", M.tolist())
            print("   expected x =", x.tolist())
            print("   got        =", x_found)
            raise AssertionError("solve did not recover x")
        if not approx_equal(x_found, list(x_numpy), tol=1e-5):
            raise AssertionError("solve disagrees with numpy")
        passed += 1
    print(f"{passed}/{trials} random systems solved correctly "
          f"(matches numpy.linalg.solve)\n")


# ---------------------------------------------------------------------------
# new edge cases
# ---------------------------------------------------------------------------
def test_edge_cases():
    print("=== new edge case tests ===")

    # 1x1 system: 4x = 12  ->  x = 3
    x = quiet(lab6.solve, [[4]], [12])
    assert approx_equal(x, [3]), x
    print("1x1 system ok")

    # system that needs a row swap (zero in the first pivot)
    # 0x + 2y = 4 ; 3x + 1y = 5  -> x=1, y=2
    M = [[0, 2], [3, 1]]
    b = [4, 5]
    x = quiet(lab6.solve, M, b)
    assert approx_equal(x, [1, 2]), x
    print("row-swap system ok")

    # identity -> x == b
    M = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    b = [7, -3, 42]
    x = quiet(lab6.solve, M, b)
    assert approx_equal(x, [7, -3, 42]), x
    print("identity system ok")

    # non-integer solution: 2x = 3 -> 1.5
    x = quiet(lab6.solve, [[2]], [3])
    assert approx_equal(x, [1.5]), x
    print("fractional solution ok")
    print()


if __name__ == "__main__":
    test_helpers()
    test_forward_given()
    test_solve_given()
    test_solve_random()
    test_edge_cases()
    print("ALL TESTS PASSED")
