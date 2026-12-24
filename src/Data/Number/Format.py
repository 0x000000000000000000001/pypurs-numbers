# pypurs: raw
import math
import re


def _strip_exp_zeros(s):
    return re.sub(r"e([+-])0+(\d)", r"e\1\2", s.lower())


def toPrecisionNative(d):
    def _g(num):
        if math.isnan(num):
            return "NaN"
        if math.isinf(num):
            return "-Infinity" if num < 0 else "Infinity"
        # JS toPrecision uses exponential if exp < -6 or exp >= d
        if num == 0.0:
            return "0" if d == 1 else "0." + ("0" * (d - 1))
        sign = "-" if num < 0 else ""
        a = abs(num)
        exp = math.floor(math.log10(a))
        if exp < -6 or exp >= d:
            s = f"{a:.{d - 1}e}"
            return sign + _strip_exp_zeros(s)
        frac = max(0, d - 1 - exp)
        return sign + f"{a:.{frac}f}"

    return _g


def toFixedNative(d):
    def _g(num):
        if math.isnan(num):
            return "NaN"
        if math.isinf(num):
            return "-Infinity" if num < 0 else "Infinity"
        if abs(num) >= 1e21:
            return toString(num)
        return f"{num:.{d}f}"

    return _g


def toExponentialNative(d):
    def _g(num):
        if math.isnan(num):
            return "NaN"
        if math.isinf(num):
            return "-Infinity" if num < 0 else "Infinity"
        return _strip_exp_zeros(f"{num:.{d}e}")

    return _g


def toString(num):
    if math.isnan(num):
        return "NaN"
    if math.isinf(num):
        return "-Infinity" if num < 0 else "Infinity"
    if num == 0.0:
        return "0"
    a = abs(num)
    if 1e-6 <= a < 1e21:
        s = repr(float(num))
        if "e" in s or "E" in s:
            sign = "-" if num < 0 else ""
            mant, exp_s = s.lstrip("-").lower().split("e")
            exp = int(exp_s)
            whole, frac = mant.split(".") if "." in mant else (mant, "")
            digits = whole + frac
            dot_pos = len(whole) + exp
            if dot_pos <= 0:
                res = "0." + ("0" * (-dot_pos)) + digits
            elif dot_pos >= len(digits):
                res = digits + ("0" * (dot_pos - len(digits)))
            else:
                res = digits[:dot_pos] + "." + digits[dot_pos:]
            return sign + res
        return s[:-2] if s.endswith(".0") else s
    s = repr(float(num))
    if "e" not in s and "E" not in s:
        s = f"{float(num):.16e}"
    s = _strip_exp_zeros(s)
    return re.sub(r"\.0+e", "e", s)
