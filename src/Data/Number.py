# pypurs: raw
import math
import re

_FLOAT_PREFIX = re.compile(r"^\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?|[+-]?Infinity)")

nan = math.nan
infinity = math.inf


def isNaN(x):
    return math.isnan(x)


def isFinite(x):
    return math.isfinite(x)


def fromStringImpl(s, is_finite, just, nothing):
    m = _FLOAT_PREFIX.match(s)
    if m is None:
        return nothing
    try:
        num = float(m.group(1))
    except ValueError:
        return nothing
    return just(num) if is_finite(num) else nothing


def abs(x):
    return math.fabs(x)


def acos(x):
    if math.isnan(x) or x < -1.0 or x > 1.0:
        return math.nan
    return math.acos(x)


def asin(x):
    if math.isnan(x) or x < -1.0 or x > 1.0:
        return math.nan
    return math.asin(x)


def atan(x):
    return math.nan if math.isnan(x) else math.atan(x)


def atan2(y):
    def _g(x):
        if math.isnan(y) or math.isnan(x):
            return math.nan
        return math.atan2(y, x)

    return _g


def ceil(x):
    if math.isnan(x) or math.isinf(x) or x == 0.0:
        return x
    res = float(math.ceil(x))
    return -0.0 if (res == 0.0 and x < 0.0) else res


def cos(x):
    if math.isnan(x) or math.isinf(x):
        return math.nan
    return math.cos(x)


def exp(x):
    if math.isnan(x):
        return math.nan
    try:
        return math.exp(x)
    except OverflowError:
        return math.inf


def floor(x):
    if math.isnan(x) or math.isinf(x) or x == 0.0:
        return x
    return float(math.floor(x))


def log(x):
    if math.isnan(x) or x < 0.0:
        return math.nan
    if x == 0.0:
        return -math.inf
    return math.log(x)


def max(n1):
    def _g(n2):
        if math.isnan(n1) or math.isnan(n2):
            return math.nan
        if n1 == 0.0 and n2 == 0.0:
            return 0.0 if (math.copysign(1.0, n1) > 0 or math.copysign(1.0, n2) > 0) else -0.0
        return n1 if n1 >= n2 else n2

    return _g


def min(n1):
    def _g(n2):
        if math.isnan(n1) or math.isnan(n2):
            return math.nan
        if n1 == 0.0 and n2 == 0.0:
            return -0.0 if (math.copysign(1.0, n1) < 0 or math.copysign(1.0, n2) < 0) else 0.0
        return n1 if n1 <= n2 else n2

    return _g


def pow(n):
    def _g(p):
        if math.isnan(p):
            return math.nan
        if p == 0.0:
            return 1.0
        if math.isnan(n):
            return math.nan
        if math.fabs(n) == 1.0 and math.isinf(p):
            return math.nan
        try:
            return math.pow(n, p)
        except ValueError:
            return math.nan
        except OverflowError:
            neg_odd = n < 0.0 and math.isfinite(p) and p == int(p) and (int(p) % 2 != 0)
            return -math.inf if neg_odd else math.inf

    return _g


def remainder(n):
    def _g(m):
        if m == 0.0 or math.isnan(n) or math.isnan(m) or math.isinf(n):
            return math.nan
        return math.fmod(n, m)

    return _g


def round(x):
    if math.isnan(x) or math.isinf(x) or x == 0.0:
        return x
    if -0.5 <= x < 0.0:
        return -0.0
    return float(math.floor(x + 0.5))


def sign(x):
    if math.isnan(x) or x == 0.0:
        return x
    return 1.0 if x > 0.0 else -1.0


def sin(x):
    if math.isnan(x) or math.isinf(x):
        return math.nan
    return math.sin(x)


def sqrt(x):
    if math.isnan(x) or x < 0.0:
        return math.nan
    return math.sqrt(x)


def tan(x):
    if math.isnan(x) or math.isinf(x):
        return math.nan
    return math.tan(x)


def trunc(x):
    if math.isnan(x) or math.isinf(x) or x == 0.0:
        return x
    res = float(math.trunc(x))
    return -0.0 if (res == 0.0 and x < 0.0) else res
