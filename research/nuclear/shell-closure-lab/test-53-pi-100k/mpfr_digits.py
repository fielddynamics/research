"""Enclose pi with MPFR directed rounding and certify a base-eight prefix."""
import ctypes as ct
from ctypes.util import find_library
from pathlib import Path
import sys


def digits(n):
    # Use an aligned, opaque buffer for mpfr_t. GMP limbs are owned by MPFR.
    m = ct.CDLL(find_library('mpfr') or 'libmpfr.so.6')
    ptr, lng, integer = ct.c_void_p, ct.c_long, ct.c_int
    def bind(name, restype, *types):
        f = getattr(m, 'mpfr_'+name)
        f.argtypes, f.restype = types, restype
        return f
    init = bind('init2', None, ptr, lng)
    clear = bind('clear', None, ptr)
    pi = bind('const_pi', integer, ptr, integer)
    string = bind('get_str', ptr, ptr, ptr, integer, ct.c_size_t, ptr, integer)
    def endpoint(mode):
        x = (ct.c_longdouble * 16)()
        init(x, 3*n + 96)
        try:
            sign = pi(x,mode)
            if (mode == 3 and sign >= 0) or (mode == 2 and sign <= 0):
                raise ArithmeticError('Unexpected pi rounding direction')
            out, exp = ct.create_string_buffer(n+4), lng()
            # Truncate both positive endpoints toward zero (MPFR_RNDZ).
            if not string(out,ct.byref(exp),8,n+1,x,1) or exp.value!=1:
                raise ArithmeticError('Failed base conversion')
            return out.value
        finally:
            clear(x)
    lo,hi = endpoint(3),endpoint(2)  # MPFR_RNDD, MPFR_RNDU
    if lo!=hi or len(lo)!=n+1 or lo[:1]!=b'3':
        raise ArithmeticError('Octal endpoints disagree')
    return lo


if __name__=='__main__':
    Path(sys.argv[2]).write_bytes(digits(int(sys.argv[1])))
