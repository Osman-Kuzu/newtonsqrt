# newtonsqrt

Square root by Newton's method. Twenty iterations of `x = 0.5 * (x + n / x)`, starting from `x = n`.

```python
import newtonsqrt

newtonsqrt.newton_sqrt(2)  # 1.414213562373095
newtonsqrt.newton_sqrt(9)  # 3.0
newtonsqrt.newton_sqrt(0)  # 0.0
```

`python newtonsqrt.py` prints:

```
1.414213562373095
3.0
```

## What it does

Negative input raises `ValueError`. Zero returns `0.0` without entering the loop, so it does not divide by zero. The iteration count defaults to 20 and can be passed in.

The test checks `newton_sqrt(2)` against `math.sqrt(2)` to 9 decimal places, and `newton_sqrt(9)` against `3.0`.

## Run the tests

```
python -m unittest test_newtonsqrt.py
```

## Limits

Square root only. No cube root, and the function does not report how many iterations it actually needed. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python newtonsqrt.py 2
```

```
1.414213562373095
```

No arguments still prints both examples above.

`newton_cbrt(27)` uses `x = (2x + n / x^2) / 3` and returns `3.0`.
