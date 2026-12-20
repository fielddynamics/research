"""Six-site port, power-normalized traveling waves, and local readouts."""
import sympy as s

I = s.eye(6)
labels = ((0, 1), (2, 1), (2, 0), (1, 0), (1, 2), (0, 2))
A, B = (s.Matrix([list(s.eye(3).row(edge[j])) for edge in labels])
        for j in (0, 1))
D = A - B
SA, SB = A*A.T - I, B*B.T - I
U = SB*SA
R = I[:, [1, 2, 3, 4, 5, 0]]
J = R**3
seed = D*s.Matrix([0, 1, 1])


def power(z):
    return s.factor(s.conjugate(z)*z)


def response(incoming, outgoing):
    """Positive direction into the junction. None means a dark port."""
    f, b = power(incoming), power(outgoing)
    total = s.factor(f+b)
    return None if total == 0 else s.factor(17+4*(f-b)/total)


def spring(swap, h):
    """Equal lossless leads with one spring per pair, h = omega Z/(2 kappa)."""
    return (s.I*h*I + swap)/(1+s.I*h)


def local_series(site=0, start=seed, first=SA, last=SB, samples=4):
    """Sample immediately after last, starting from a prescribed outgoing field.

    Recover the initial incoming field via the inverse, then propagate forward.
    For singular last stages specify the incoming field separately instead.
    """
    incoming = last.inv()*start
    out = []
    for _ in range(samples):
        outgoing = last*incoming
        out.append((s.factor(incoming[site]), s.factor(outgoing[site])))
        incoming = (first*outgoing).applyfunc(s.factor)
    return out


def readings(*args, **kwargs):
    return [response(a, b) for a, b in local_series(*args, **kwargs)]


def sweep():
    print("site,step0,step1,step2,step3")
    for k in range(6):
        print(k, *readings(k), sep=",")
    print("h,step0,step1,step2,step3")
    for h in map(s.Rational, ("0", "1/100", "1/10", "1/2", "1", "2", "10")):
        row = readings(first=spring(SA, h), last=spring(SB, h))
        print(h, *(f"{float(z):.9f}" for z in row), sep=",")


if __name__ == "__main__":
    sweep()
