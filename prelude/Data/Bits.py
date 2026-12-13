#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x51045f0

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Bits.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bits: bitwise operations on integers.

Python ints are arbitrary precision, like Haskell's Integer; operations
that need a finite size (rotate, finiteBitSize, countLeadingZeros) take
it as an optional argument, defaulting to 64 bits (Haskell's Int).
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



INT_BITS: int = 64  #9 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #9 (line in Coconut source)



def _coconut_op_U2e_U26_U2e(x: int, y: int) -> int:  #15 (line in Coconut source)
    """
    (.&.) :: Bits a => a -> a -> a
    -- bitwise and (Python's &)
    """  #19 (line in Coconut source)
    return x & y  #20 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U2e)  #21 (line in Coconut source)

def _coconut_op_U2e_U7c_U2e(x: int, y: int) -> int:  #22 (line in Coconut source)
    """
    (.|.) :: Bits a => a -> a -> a
    -- bitwise or (Python's |)
    """  #26 (line in Coconut source)
    return x | y  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U2e)  #29 (line in Coconut source)

def xor(x: int, y: int) -> int:  #30 (line in Coconut source)
    """
    xor :: Bits a => a -> a -> a
    """  #33 (line in Coconut source)
    return x ^ y  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #36 (line in Coconut source)

def complement(x: int) -> int:  #37 (line in Coconut source)
    """
    complement :: Bits a => a -> a
    """  #40 (line in Coconut source)
    return ~x  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #43 (line in Coconut source)

def shift(x: int, n: int) -> int:  #44 (line in Coconut source)
    """
    shift :: Bits a => a -> Int -> a
    -- shifts left for positive n and right for negative n
    """  #48 (line in Coconut source)
    return x << n if n >= 0 else x >> -n  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #51 (line in Coconut source)

def shiftL(x: int, n: int) -> int:  #52 (line in Coconut source)
    """
    shiftL :: Bits a => a -> Int -> a
    """  #55 (line in Coconut source)
    return x << n  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftL)  #58 (line in Coconut source)

def shiftR(x: int, n: int) -> int:  #59 (line in Coconut source)
    """
    shiftR :: Bits a => a -> Int -> a
    -- arithmetic shift (preserves the sign)
    """  #63 (line in Coconut source)
    return x >> n  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftR)  #66 (line in Coconut source)

unsafeShiftL = shiftL  #67 (line in Coconut source)
unsafeShiftR = shiftR  #68 (line in Coconut source)


def rotate(x: int, n: int, size: int=INT_BITS) -> int:  #71 (line in Coconut source)
    """
    rotate :: Bits a => a -> Int -> a
    -- rotates the low size bits of x left by n (right for negative n),
    --  interpreting the result as a signed size-bit integer
    """  #76 (line in Coconut source)
    _coconut_where_mask_0 = (1 << size) - 1  #78 (line in Coconut source)
    _coconut_where_u_0 = x & _coconut_where_mask_0  #79 (line in Coconut source)
    _coconut_where_k_0 = n % size  #80 (line in Coconut source)


    return _signed(((_coconut_where_u_0 << _coconut_where_k_0) | (_coconut_where_u_0 >> (size - _coconut_where_k_0))) & _coconut_where_mask_0, size)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #76 (line in Coconut source)

def _signed(u: int, size: int) -> int:  #83 (line in Coconut source)
    return u - (1 << size) if u >> (size - 1) else u  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #86 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def rotateL(x: int, n: int, size: int=INT_BITS) -> int:  #87 (line in Coconut source)
    """
    rotateL :: Bits a => a -> Int -> a
    """  #90 (line in Coconut source)
    return _coconut_tail_call(rotate, x, n, size)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateL)  #93 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def rotateR(x: int, n: int, size: int=INT_BITS) -> int:  #94 (line in Coconut source)
    """
    rotateR :: Bits a => a -> Int -> a
    """  #97 (line in Coconut source)
    return _coconut_tail_call(rotate, x, -n, size)  #98 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateR)  #: zeroBits :: Bits a => a  #101 (line in Coconut source)

zeroBits: int = 0  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


def bit(n: int) -> int:  #105 (line in Coconut source)
    """
    bit :: Bits a => Int -> a
    """  #108 (line in Coconut source)
    return 1 << n  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bit)  #111 (line in Coconut source)

def setBit(x: int, n: int) -> int:  #112 (line in Coconut source)
    """
    setBit :: Bits a => a -> Int -> a
    """  #115 (line in Coconut source)
    return x | bit(n)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBit)  #118 (line in Coconut source)

def clearBit(x: int, n: int) -> int:  #119 (line in Coconut source)
    """
    clearBit :: Bits a => a -> Int -> a
    """  #122 (line in Coconut source)
    return x & ~bit(n)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearBit)  #125 (line in Coconut source)

def complementBit(x: int, n: int) -> int:  #126 (line in Coconut source)
    """
    complementBit :: Bits a => a -> Int -> a
    """  #129 (line in Coconut source)
    return x ^ bit(n)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complementBit)  #132 (line in Coconut source)

def testBit(x: int, n: int) -> bool:  #133 (line in Coconut source)
    """
    testBit :: Bits a => a -> Int -> Bool
    """  #136 (line in Coconut source)
    return (x >> n) & 1 == 1  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testBit)  #139 (line in Coconut source)

def popCount(x: int) -> int:  #140 (line in Coconut source)
    """
    popCount :: Bits a => a -> Int
    -- for negative numbers, -(popCount(-x)), as for Integer
    """  #144 (line in Coconut source)
    return bin(x).count("1") if x >= 0 else -bin(-x).count("1")  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popCount)  #147 (line in Coconut source)

def finiteBitSize(x: int, size: int=INT_BITS) -> int:  #148 (line in Coconut source)
    """
    finiteBitSize :: FiniteBits b => b -> Int
    """  #151 (line in Coconut source)
    return size  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finiteBitSize)  #154 (line in Coconut source)

def countLeadingZeros(x: int, size: int=INT_BITS) -> int:  #155 (line in Coconut source)
    """
    countLeadingZeros :: FiniteBits b => b -> Int
    """  #158 (line in Coconut source)
    return size - (x & ((1 << size) - 1)).bit_length()  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countLeadingZeros)  #161 (line in Coconut source)

def countTrailingZeros(x: int, size: int=INT_BITS) -> int:  #162 (line in Coconut source)
    """
    countTrailingZeros :: FiniteBits b => b -> Int
    """  #165 (line in Coconut source)
    _coconut_where_u_1 = x & ((1 << size) - 1)  #167 (line in Coconut source)


    return size if _coconut_where_u_1 == 0 else (_coconut_where_u_1 & -_coconut_where_u_1).bit_length() - 1  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTrailingZeros)  #165 (line in Coconut source)

__all__ = ["_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U7c_U2e", "xor", "complement", "shift", "shiftL", "shiftR", "unsafeShiftL", "unsafeShiftR", "rotate", "rotateL", "rotateR", "zeroBits", "bit", "setBit", "clearBit", "complementBit", "testBit", "popCount", "finiteBitSize", "countLeadingZeros", "countTrailingZeros"]  #170 (line in Coconut source)
