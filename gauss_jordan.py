EPS = 1e-9 
def fmt(x):
    if abs(x) < EPS:
        return "0"
    if abs(x - round(x)) < EPS:
        return str(int(round(x)))
    return f"{x:.4f}".rstrip("0").rstrip(".")

def print_matrix(M, aug_from=None):
    width = max(len(fmt(x)) for row in M for x in row)
    for row in M:
        parts = []
        for j, x in enumerate(row):
            if aug_from is not None and j == aug_from:
                parts.append("|")
            parts.append(fmt(x).rjust(width))
        print("  [ " + " ".join(parts) + " ]")
    print()

def parse_number(text):
    text = text.strip()
    if "/" in text:
        a, b = text.split("/")
        return float(a) / float(b)
    return float(text)


def read_matrix(rows, cols, title):
    print(f"{title} ({rows} rows, {cols} columns). Enter each row with numbers separated by spaces:")
    M = []
    for i in range(rows):
        while True:
            try:
                row = [parse_number(t) for t in input(f"  row {i + 1}: ").split()]
                if len(row) != cols:
                    print(f"  ! Exactly {cols} numbers are required.")
                    continue
                M.append(row)
                break
            except ValueError:
                print("  ! Invalid input, try again.")
    return M


def read_int(prompt):
    while True:
        try:
            v = int(input(prompt))
            if v > 0:
                return v
        except ValueError:
            pass
        print("  ! Please enter a positive integer.")


def gauss_jordan(M, num_vars=None, verbose=True, aug_from=None):
    A = [row[:] for row in M]
    m = len(A)
    n = num_vars if num_vars is not None else len(A[0])
    pivot_cols = []
    r = 0 #Satre feli

    if verbose:
        print("Initial matrix:")
        print_matrix(A, aug_from)

    for c in range(n):
        if r >= m:
            break
        p = max(range(r, m), key=lambda i: abs(A[i][c]))
        if abs(A[p][c]) < EPS:
            continue 

        if p != r:
            A[r], A[p] = A[p], A[r]
            if verbose:
                print(f"R{r + 1} <-> R{p + 1}")
                print_matrix(A, aug_from)

        pv = A[r][c]
        if abs(pv - 1) > EPS:
            A[r] = [x / pv for x in A[r]]
            if verbose:
                print(f"R{r + 1} = R{r + 1} / {fmt(pv)}")
                print_matrix(A, aug_from)

        for i in range(m):
            if i != r and abs(A[i][c]) > EPS:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
                if verbose:
                    print(f"R{i + 1} = R{i + 1} - ({fmt(f)}) * R{r + 1}")
                    print_matrix(A, aug_from)

        pivot_cols.append(c)
        r += 1

    return A, pivot_cols


def solve_system(A, b, verbose=True):
    """حل دستگاه Ax = b با ماتریس افزوده [A | b]."""
    n = len(A[0])
    aug = [A[i][:] + [b[i]] for i in range(len(A))]
    R, pivots = gauss_jordan(aug, num_vars=n, verbose=verbose, aug_from=n)

    for row in R:
        if all(abs(x) < EPS for x in row[:n]) and abs(row[n]) > EPS:
            print("Result: the system is INCONSISTENT (no solution).")
            return None

    free = [j for j in range(n) if j not in pivots]

    if not free:
        x = [0.0] * n
        for i, c in enumerate(pivots):
            x[c] = R[i][n]
        print("Result: UNIQUE solution:")
        for j, v in enumerate(x):
            print(f"  x{j + 1} = {fmt(v)}")
        return x

    print(f"Result: INFINITELY many solutions ({len(free)} free variable(s)).")
    print("  Free variables: " + ", ".join(f"x{j + 1}" for j in free))
    for i, c in enumerate(pivots):
        terms = [fmt(R[i][n])]
        for j in free:
            coef = -R[i][j]
            if abs(coef) > EPS:
                sign = "+" if coef > 0 else "-"
                terms.append(f"{sign} {fmt(abs(coef))}*x{j + 1}")
        print(f"  x{c + 1} = " + " ".join(terms))
    return R

def inverse(A, verbose=True):
    n = len(A)
    if any(len(row) != n for row in A):
        print("The matrix must be square.")
        return None
    aug = [A[i][:] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    R, pivots = gauss_jordan(aug, num_vars=n, verbose=verbose, aug_from=n)
    if len(pivots) < n:
        print("Result: the matrix is SINGULAR (not invertible).")
        return None
    inv = [row[n:] for row in R]
    print("Result: the inverse matrix is:")
    print_matrix(inv)
    return inv


def rank(A, verbose=False):
    _, pivots = gauss_jordan(A, verbose=verbose)
    return len(pivots)





def menu():
    print("=" * 50)
    print("   Gauss-Jordan Elimination - Linear Algebra Project")
    print("=" * 50)
    while True:
        print("\n1) Solve a linear system (Ax = b)")
        print("2) Inverse of a matrix")
        print("3) Rank of a matrix")
        print("4) Run a demo")
        print("0) Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            m = read_int("Number of equations: ")
            n = read_int("Number of variables: ")
            aug = read_matrix(m, n + 1, "Augmented matrix [A | b]")
            A = [row[:n] for row in aug]
            b = [row[n] for row in aug]
            print()
            solve_system(A, b)
        elif choice == "2":
            n = read_int("Matrix size n (n x n): ")
            A = read_matrix(n, n, "Matrix A")
            print()
            inverse(A)
        elif choice == "3":
            m = read_int("Number of rows: ")
            n = read_int("Number of columns: ")
            A = read_matrix(m, n, "Matrix A")
            print("\nRank =", rank(A, verbose=True))
        elif choice == "4":
            demo()
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


def demo():
    print("\n--- Demo 1: unique solution ---")
    print("  x + y + z = 6\n  2y + 5z = -4\n  2x + 5y - z = 27\n")
    solve_system([[1, 1, 1], [0, 2, 5], [2, 5, -1]], [6, -4, 27])

    print("\n--- Demo 2: infinitely many solutions ---")
    solve_system([[1, 2, 3], [2, 4, 6], [1, 1, 1]], [6, 12, 3], verbose=False)

    print("\n--- Demo 3: no solution ---")
    solve_system([[1, 1], [2, 2]], [1, 3], verbose=False)

    print("\n--- Demo 4: inverse ---")
    inverse([[2, 1], [5, 3]], verbose=False)


if __name__ == "__main__":
    menu()
