"""newtonsqrt

Square root can be computed with multiplies and adds. newtonsqrt is Newton's method.

Standard library only. No network calls.
"""
import sys

def newton_sqrt(n, iters=20):
    if n < 0:
        raise ValueError("negative")
    if n == 0:
        return 0.0
    x = float(n)
    for _ in range(iters):
        x = 0.5 * (x + n / x)
    return x


def newton_cbrt(n, iters=20):
    if n == 0:
        return 0.0
    sign = -1.0 if n < 0 else 1.0
    n = abs(float(n))
    x = n
    for _ in range(iters):
        x = (2 * x + n / (x * x)) / 3
    return sign * x


def main():
    if len(sys.argv) > 1:
        try:
            print(newton_sqrt(float(sys.argv[1])))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python newtonsqrt.py NUMBER\n")
            raise SystemExit(2)
        return

    print(newton_sqrt(2))
    print(newton_sqrt(9))



if __name__ == "__main__":
    main()
