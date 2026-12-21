"""Exact symbolic checks for the four-corner inverse, Proof 32 supplement."""
from sympy import Matrix, expand, symbols


def mixed(F, i, j):
    return F[i, j] - F[i - 1, j] - F[i, j - 1] + F[i - 1, j - 1]


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    print("PASS", label)


def main():
    m, n = 3, 4
    F = Matrix(m + 1, n + 1, symbols("B:20"))
    D = Matrix(m, n, lambda i, j: mixed(F, i + 1, j + 1))
    check("Walsh signs in the mean convention", D[0, 0] / 4 ==
          sum((2*i-1)*(2*j-1)*F[i, j] for i in range(2) for j in range(2)) / 4)
    check("strip telescoping", all(expand(sum(D.row(i))-F[i+1,n]+F[i,n]+F[i+1,0]-F[i,0]) == 0
                                    for i in range(m)))
    G = Matrix(m+1, n+1, lambda i,j: F[i,0]+F[0,j]-F[0,0]+sum(D[:i,:j]))
    check("every subrectangle including empty sums", (G-F).applyfunc(expand).is_zero_matrix)
    A = Matrix(list(D)).jacobian(list(F))
    check("full row rank", A.rank() == m*n)
    check("dimension of additive kernel", len(A.nullspace()) == m+n+1)
    u, v = symbols("u:4"), symbols("v:5")
    H = Matrix(m+1, n+1, lambda i,j: u[i]+v[j])
    check("additive offsets cancel", (A * Matrix(list(H))).applyfunc(expand).is_zero_matrix)
    X = Matrix(3, 4, lambda i,j: 10+2*i+3*j+i*j)
    check("worked example", X[2,3] == 29 and all(mixed(X,i,j) == 1
          for i in (1,2) for j in (1,2,3)))
    print("7/7 passed")


if __name__ == "__main__":
    main()
