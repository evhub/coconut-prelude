#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaeaf7157

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Bits.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bits: bitwise operations on integers.

Python ints are arbitrary precision, like Haskell's Integer; operations
that need a finite size (rotate, finiteBitSize, countLeadingZeros) take
it as an optional argument, defaulting to the size of fixed-width
integers (Data.Int and Data.Word) and to 64 bits (Haskell's Int) for
plain ints.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
    _coconut_sys.path.insert(0, _coconut_file_dir)
    _coconut_pop_path = True
    _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
    if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
        _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
        import __coconut__ as _coconut__coconut__
        _coconut__coconut__.__name__ = _coconut_full_module_name
        for _coconut_v in vars(_coconut__coconut__).values():
            if getattr(_coconut_v, "__module__", None) == '__coconut__':
                try:
                    _coconut_v.__module__ = _coconut_full_module_name
                except AttributeError:
                    _coconut_v_type = type(_coconut_v)
                    if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                        _coconut_v_type.__module__ = _coconut_full_module_name
        _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
try:
    __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
except NameError:
    pass
else:
    if __file__ and '__coconut_cache__' in __file__:
        _coconut_file_comps = []
        while __file__:
            __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
            if not _coconut_file_comp:
                _coconut_file_comps.append(__file__)
                break
            if _coconut_file_comp != '__coconut_cache__':
                _coconut_file_comps.append(_coconut_file_comp)
        __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

INT_BITS: int = 64  #13 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #13 (line in Coconut source)


def _size(x: int, size: _coconut.typing.Union[int, None]) -> int:  #16 (line in Coconut source)
    return (size if size is not None else T.cast(T.Any, x).__bitSize__() if (hasattr)(x, "__bitSize__") else INT_BITS)  #17 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #26 (line in Coconut source)

def _coconut_op_U2e_U26_U2e(x: int, y: int) -> int:  #27 (line in Coconut source)
    """
    (.&.) :: Bits a => a -> a -> a
    -- bitwise and (Python's &)
    """  #31 (line in Coconut source)
    return x & y  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U2e)  #33 (line in Coconut source)

def _coconut_op_U2e_U7c_U2e(x: int, y: int) -> int:  #34 (line in Coconut source)
    """
    (.|.) :: Bits a => a -> a -> a
    -- bitwise or (Python's |)
    """  #38 (line in Coconut source)
    return x | y  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U2e)  #41 (line in Coconut source)

def xor(x: int, y: int) -> int:  #42 (line in Coconut source)
    """
    xor :: Bits a => a -> a -> a
    """  #45 (line in Coconut source)
    return x ^ y  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #48 (line in Coconut source)

def complement(x: int) -> int:  #49 (line in Coconut source)
    """
    complement :: Bits a => a -> a
    """  #52 (line in Coconut source)
    return ~x  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #55 (line in Coconut source)

def shift(x: int, n: int) -> int:  #56 (line in Coconut source)
    """
    shift :: Bits a => a -> Int -> a
    -- shifts left for positive n and right for negative n
    """  #60 (line in Coconut source)
    return x << n if n >= 0 else x >> -n  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #63 (line in Coconut source)

def shiftL(x: int, n: int) -> int:  #64 (line in Coconut source)
    """
    shiftL :: Bits a => a -> Int -> a
    """  #67 (line in Coconut source)
    return x << n  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftL)  #70 (line in Coconut source)

def shiftR(x: int, n: int) -> int:  #71 (line in Coconut source)
    """
    shiftR :: Bits a => a -> Int -> a
    -- arithmetic shift (preserves the sign)
    """  #75 (line in Coconut source)
    return x >> n  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftR)  #78 (line in Coconut source)

unsafeShiftL = shiftL  #79 (line in Coconut source)
unsafeShiftR = shiftR  #80 (line in Coconut source)


def rotate(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #83 (line in Coconut source)
    """
    rotate :: Bits a => a -> Int -> a
    -- rotates the low size bits of x left by n (right for negative n),
    --  interpreting the result as a signed size-bit integer (or, for
    --  fixed-width integers, as x's type)
    """  #89 (line in Coconut source)
    _coconut_where_bits_0 = _size(x, size)  #91 (line in Coconut source)
    _coconut_where_mask_0 = (1 << _coconut_where_bits_0) - 1  #92 (line in Coconut source)
    _coconut_where_u_0 = int(x) & _coconut_where_mask_0  #93 (line in Coconut source)
    _coconut_where_k_0 = n % _coconut_where_bits_0  #94 (line in Coconut source)


    return _rebuild_int(x, _signed(((_coconut_where_u_0 << _coconut_where_k_0) | (_coconut_where_u_0 >> (_coconut_where_bits_0 - _coconut_where_k_0))) & _coconut_where_mask_0, _coconut_where_bits_0))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #89 (line in Coconut source)

def _rebuild_int(x: int, result: int) -> int:  #97 (line in Coconut source)
    return type(x)(result) if (hasattr)(x, "__bitSize__") else result  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild_int)  #100 (line in Coconut source)

def _signed(u: int, size: int) -> int:  #101 (line in Coconut source)
    return u - (1 << size) if u >> (size - 1) else u  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #104 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def rotateL(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #105 (line in Coconut source)
    """
    rotateL :: Bits a => a -> Int -> a
    """  #108 (line in Coconut source)
    return _coconut_tail_call(rotate, x, n, size)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateL)  #111 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def rotateR(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #112 (line in Coconut source)
    """
    rotateR :: Bits a => a -> Int -> a
    """  #115 (line in Coconut source)
    return _coconut_tail_call(rotate, x, -n, size)  #116 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateR)  #: zeroBits :: Bits a => a  #119 (line in Coconut source)

zeroBits: int = 0  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)


def bit(n: int) -> int:  #123 (line in Coconut source)
    """
    bit :: Bits a => Int -> a
    """  #126 (line in Coconut source)
    return 1 << n  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bit)  #129 (line in Coconut source)

def setBit(x: int, n: int) -> int:  #130 (line in Coconut source)
    """
    setBit :: Bits a => a -> Int -> a
    """  #133 (line in Coconut source)
    return x | bit(n)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBit)  #136 (line in Coconut source)

def clearBit(x: int, n: int) -> int:  #137 (line in Coconut source)
    """
    clearBit :: Bits a => a -> Int -> a
    """  #140 (line in Coconut source)
    return x & ~bit(n)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearBit)  #143 (line in Coconut source)

def complementBit(x: int, n: int) -> int:  #144 (line in Coconut source)
    """
    complementBit :: Bits a => a -> Int -> a
    """  #147 (line in Coconut source)
    return x ^ bit(n)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complementBit)  #150 (line in Coconut source)

def testBit(x: int, n: int) -> bool:  #151 (line in Coconut source)
    """
    testBit :: Bits a => a -> Int -> Bool
    """  #154 (line in Coconut source)
    return (x >> n) & 1 == 1  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testBit)  #157 (line in Coconut source)

def popCount(x: int) -> int:  #158 (line in Coconut source)
    """
    popCount :: Bits a => a -> Int
    -- for negative fixed-width integers, the number of set bits in their
    --  two's complement representation; for other negative numbers,
    --  -(popCount(-x)), as for Integer
    """  #164 (line in Coconut source)
    return (bin(int(x)).count("1") if x >= 0 else bin(int(x) & ((1 << _size(x, None)) - 1)).count("1") if (hasattr)(x, "__bitSize__") else -bin(-int(x)).count("1"))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popCount)  #171 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def finiteBitSize(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #172 (line in Coconut source)
    """
    finiteBitSize :: FiniteBits b => b -> Int
    """  #175 (line in Coconut source)
    return _coconut_tail_call(_size, x, size)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finiteBitSize)  #178 (line in Coconut source)

def countLeadingZeros(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #179 (line in Coconut source)
    """
    countLeadingZeros :: FiniteBits b => b -> Int
    """  #182 (line in Coconut source)
    _coconut_where_bits_1 = _size(x, size)  #184 (line in Coconut source)


    return _coconut_where_bits_1 - (int(x) & ((1 << _coconut_where_bits_1) - 1)).bit_length()  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countLeadingZeros)  #182 (line in Coconut source)

def countTrailingZeros(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #187 (line in Coconut source)
    """
    countTrailingZeros :: FiniteBits b => b -> Int
    """  #190 (line in Coconut source)
    _coconut_where_bits_2 = _size(x, size)  #192 (line in Coconut source)
    _coconut_where_u_1 = int(x) & ((1 << _coconut_where_bits_2) - 1)  #193 (line in Coconut source)


    return _coconut_where_bits_2 if _coconut_where_u_1 == 0 else (_coconut_where_u_1 & -_coconut_where_u_1).bit_length() - 1  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTrailingZeros)  #190 (line in Coconut source)

__all__ = ["_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U7c_U2e", "xor", "complement", "shift", "shiftL", "shiftR", "unsafeShiftL", "unsafeShiftR", "rotate", "rotateL", "rotateR", "zeroBits", "bit", "setBit", "clearBit", "complementBit", "testBit", "popCount", "finiteBitSize", "countLeadingZeros", "countTrailingZeros"]  #196 (line in Coconut source)
