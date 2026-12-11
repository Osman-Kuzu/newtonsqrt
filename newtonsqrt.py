"""newtonsqrt

Square root can be computed with multiplies and adds. newtonsqrt is Newton's method.

Standard library only. No network calls.
"""
def newton_sqrt(n, iters=20):
    if n < 0:
        raise ValueError("negative")
    if n == 0:
        return 0.0
    x = float(n)
    for _ in range(iters):
        x = 0.5 * (x + n / x)
    return x

def main():
    print(newton_sqrt(2))
    print(newton_sqrt(9))


if __name__ == "__main__":
    main()
