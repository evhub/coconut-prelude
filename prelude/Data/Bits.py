#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5624f14a

# Compiled with Coconut version 3.3.1-post_dev20
# This file was compiled from ../../prelude-source/Data/Bits.coco by the Coconut compiler; edit that file rather than this one.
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
_coconut_header_info = ('3.3.1-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
_coconut_other_header = None
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
    #  use the header that was already loaded for this package if there is one, since running it again would give
    #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
    _coconut_other_header = _coconut_cached__coconut__
    if _coconut_other_header is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
    _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
    _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
    if _coconut_loaded_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
    else:
        _coconut_sys.modules.pop('__coconut__', None)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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

from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.newtype import Newtype  #14 (line in Coconut source)

INT_BITS: int = 64  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def _size(x: int, size: _coconut.typing.Optional[int]) -> int:  #19 (line in Coconut source)
    if size is not None:  #20 (line in Coconut source)
        return size  #20 (line in Coconut source)
    if (hasattr)(x, "__bitSize__"):  #20 (line in Coconut source)
        return _coconut_tail_call_of(T.cast(T.Any, x).__bitSize__)()  #20 (line in Coconut source)
    return INT_BITS  #20 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #19 (line in Coconut source)


def _coconut_op_U2e_U26_U2e(x: int, y: int) -> int:  #31 (line in Coconut source)
    """
    (.&.) :: Bits a => a -> a -> a
    -- bitwise and (Python's &)
    """  #35 (line in Coconut source)
    return x & y  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U2e)  #31 (line in Coconut source)


def _coconut_op_U2e_U7c_U2e(x: int, y: int) -> int:  #39 (line in Coconut source)
    """
    (.|.) :: Bits a => a -> a -> a
    -- bitwise or (Python's |)
    """  #43 (line in Coconut source)
    return x | y  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U2e)  #39 (line in Coconut source)


def xor(x: int, y: int) -> int:  #47 (line in Coconut source)
    """
    xor :: Bits a => a -> a -> a
    """  #50 (line in Coconut source)
    return x ^ y  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #47 (line in Coconut source)


def complement(x: int) -> int:  #54 (line in Coconut source)
    """
    complement :: Bits a => a -> a
    """  #57 (line in Coconut source)
    return ~x  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #54 (line in Coconut source)


def shift(x: int, n: int) -> int:  #61 (line in Coconut source)
    """
    shift :: Bits a => a -> Int -> a
    -- shifts left for positive n and right for negative n
    """  #65 (line in Coconut source)
    return x << n if n >= 0 else x >> -n  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #61 (line in Coconut source)


def shiftL(x: int, n: int) -> int:  #69 (line in Coconut source)
    """
    shiftL :: Bits a => a -> Int -> a
    """  #72 (line in Coconut source)
    return x << n  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftL)  #69 (line in Coconut source)


def shiftR(x: int, n: int) -> int:  #76 (line in Coconut source)
    """
    shiftR :: Bits a => a -> Int -> a
    -- arithmetic shift (preserves the sign)
    """  #80 (line in Coconut source)
    return x >> n  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftR)  #76 (line in Coconut source)


unsafeShiftL = shiftL  #84 (line in Coconut source)
unsafeShiftR = shiftR  #85 (line in Coconut source)


def rotate(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #88 (line in Coconut source)
    """
    rotate :: Bits a => a -> Int -> a
    -- rotates the low size bits of x left by n (right for negative n),
    --  interpreting the result as a signed size-bit integer (or, for
    --  fixed-width integers, as x's type)
    """  #94 (line in Coconut source)
    _coconut_where_bits_0 = _size(x, size)  #96 (line in Coconut source)
    _coconut_where_mask_0 = (1 << _coconut_where_bits_0) - 1  #97 (line in Coconut source)
    _coconut_where_u_0 = int(x) & _coconut_where_mask_0  #98 (line in Coconut source)
    _coconut_where_k_0 = n % _coconut_where_bits_0  #99 (line in Coconut source)


    return _rebuild_int(x, _signed(((_coconut_where_u_0 << _coconut_where_k_0) | (_coconut_where_u_0 >> (_coconut_where_bits_0 - _coconut_where_k_0))) & _coconut_where_mask_0, _coconut_where_bits_0))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _rebuild_int(x: int, result: int) -> int:  #102 (line in Coconut source)
    if (hasattr)(x, "__bitSize__"):  #103 (line in Coconut source)
        return _coconut_tail_call_of(type(x))(result)  #103 (line in Coconut source)
    return result  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild_int)  #102 (line in Coconut source)


def _signed(u: int, size: int) -> int:  #106 (line in Coconut source)
    return u - (1 << size) if u >> (size - 1) else u  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #106 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def rotateL(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #110 (line in Coconut source)
    """
    rotateL :: Bits a => a -> Int -> a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(rotate)(x, n, size)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateL)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def rotateR(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #117 (line in Coconut source)
    """
    rotateR :: Bits a => a -> Int -> a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(rotate)(x, -n, size)  #121 (line in Coconut source)


#: zeroBits :: Bits a => a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateR)  #117 (line in Coconut source)


zeroBits: int = 0  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


def bit(n: int) -> int:  #128 (line in Coconut source)
    """
    bit :: Bits a => Int -> a
    """  #131 (line in Coconut source)
    return 1 << n  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bit)  #128 (line in Coconut source)


def setBit(x: int, n: int) -> int:  #135 (line in Coconut source)
    """
    setBit :: Bits a => a -> Int -> a
    """  #138 (line in Coconut source)
    return x | bit(n)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBit)  #135 (line in Coconut source)


def clearBit(x: int, n: int) -> int:  #142 (line in Coconut source)
    """
    clearBit :: Bits a => a -> Int -> a
    """  #145 (line in Coconut source)
    return x & ~bit(n)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearBit)  #142 (line in Coconut source)


def complementBit(x: int, n: int) -> int:  #149 (line in Coconut source)
    """
    complementBit :: Bits a => a -> Int -> a
    """  #152 (line in Coconut source)
    return x ^ bit(n)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complementBit)  #149 (line in Coconut source)


def testBit(x: int, n: int) -> bool:  #156 (line in Coconut source)
    """
    testBit :: Bits a => a -> Int -> Bool
    """  #159 (line in Coconut source)
    return (x >> n) & 1 == 1  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testBit)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def popCount(x: int) -> int:  #163 (line in Coconut source)
    """
    popCount :: Bits a => a -> Int
    -- for negative fixed-width integers, the number of set bits in their
    --  two's complement representation; for other negative numbers,
    --  -(popCount(-x)), as for Integer
    """  #169 (line in Coconut source)
    if x >= 0:  #170 (line in Coconut source)
        return _coconut_tail_call_of(bin(int(x)).count)("1")  #170 (line in Coconut source)
    if (hasattr)(x, "__bitSize__"):  #170 (line in Coconut source)
        return _coconut_tail_call_of(bin(int(x) & ((1 << _size(x, None)) - 1)).count)("1")  #170 (line in Coconut source)
    return -bin(-int(x)).count("1")  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popCount)  #163 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def finiteBitSize(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #177 (line in Coconut source)
    """
    finiteBitSize :: FiniteBits b => b -> Int
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(_size)(x, size)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finiteBitSize)  #177 (line in Coconut source)


def countLeadingZeros(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #184 (line in Coconut source)
    """
    countLeadingZeros :: FiniteBits b => b -> Int
    """  #187 (line in Coconut source)
    _coconut_where_bits_1 = _size(x, size)  #189 (line in Coconut source)


    return _coconut_where_bits_1 - (int(x) & ((1 << _coconut_where_bits_1) - 1)).bit_length()  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countLeadingZeros)  #184 (line in Coconut source)


def countTrailingZeros(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #192 (line in Coconut source)
    """
    countTrailingZeros :: FiniteBits b => b -> Int
    """  #195 (line in Coconut source)
    _coconut_where_bits_2 = _size(x, size)  #197 (line in Coconut source)
    _coconut_where_u_1 = int(x) & ((1 << _coconut_where_bits_2) - 1)  #198 (line in Coconut source)



    return _coconut_where_bits_2 if _coconut_where_u_1 == 0 else (_coconut_where_u_1 & -_coconut_where_u_1).bit_length() - 1  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTrailingZeros)  #192 (line in Coconut source)


_coconut_op_U2e_U5e_U2e = xor  #205 (line in Coconut source)
_coconut_op_U2e_U3e_U3e_U2e = shiftR  #206 (line in Coconut source)
_coconut_op_U2e_U3c_U3c_U2e = shiftL  #207 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def oneBits(x: int=0) -> int:  #210 (line in Coconut source)
    """
    oneBits :: FiniteBits a => a
    -- every bit set, at the type of x: -1 for ints, maxBound for Word types
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(_rebuild_int)(x, -1)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneBits)  #210 (line in Coconut source)


bitDefault = bit  #218 (line in Coconut source)
testBitDefault = testBit  #219 (line in Coconut source)
popCountDefault = popCount  #220 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def bitSizeMaybe(x: int) -> Maybe[int]:  #223 (line in Coconut source)
    """
    bitSizeMaybe :: Bits a => a -> Maybe Int
    -- Just the size of a fixed-width integer; Nothing for a plain int,
    --  which is an Integer here
    """  #228 (line in Coconut source)
    if (hasattr)(x, "__bitSize__"):  #229 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_size(x, None))  #229 (line in Coconut source)
    return nothing  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitSizeMaybe)  #223 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def bitSize(x: int, size: _coconut.typing.Optional[int]=None) -> int:  #232 (line in Coconut source)
    """
    bitSize :: Bits a => a -> Int
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(_size)(x, size)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitSize)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def isSigned(x: int) -> bool:  #239 (line in Coconut source)
    """
    isSigned :: Bits a => a -> Bool
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(type(x), "_signed", True)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSigned)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def toIntegralSized(tp: type, x: int) -> Maybe[int]:  #246 (line in Coconut source)
    """
    toIntegralSized :: (Integral a, Integral b, Bits a, Bits b) => a -> Maybe b
    -- toIntegralSized(T, x) is Just(T(x)) if x fits in T (by its minBound
    --  and maxBound), and Nothing otherwise; any int fits in int
    """  #251 (line in Coconut source)
    from prelude.base.enum import minBound  #252 (line in Coconut source)
    from prelude.base.enum import maxBound  #252 (line in Coconut source)
    if not (hasattr)(tp, "__minBound__") or int(minBound(tp)) <= x <= int(maxBound(tp)):  #253 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tp(x))  #253 (line in Coconut source)
    return nothing  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIntegralSized)  #246 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #259 (line in Coconut source)
if TYPE_CHECKING:  #259 (line in Coconut source)
    class _coconut_data_fields_And(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #259 (line in Coconut source)
        __match_args__ = ('getAnd',)  #259 (line in Coconut source)
        def __new__(cls, getAnd: '_coconut_typevar_A_0'):  #259 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #259 (line in Coconut source)
        @_coconut.property  #259 (line in Coconut source)
        def getAnd(self) -> '_coconut_typevar_A_0':  #259 (line in Coconut source)
            raise _coconut.NotImplementedError()  #259 (line in Coconut source)
else:  #259 (line in Coconut source)
    class _coconut_data_fields_And(_coconut.typing.NamedTuple("And", [("getAnd", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #259 (line in Coconut source)
        __slots__ = ()  #259 (line in Coconut source)
class And(_coconut_data_fields_And[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #259 (line in Coconut source)
    """
    newtype And a = And {getAnd :: a}
    -- the monoid of .&. (mempty has every bit set)
    """  #263 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('getAnd',)  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAnd,) = _coconut.data_field_getters(1)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)

    @_coconut_tco  # type: ignore  #264 (line in Coconut source)
    def __mappend__(self, other: And[_coconut_typevar_A_0]) -> And[_coconut_typevar_A_0]:  # type: ignore  #264 (line in Coconut source)
        return _coconut_tail_call_of(And)((_coconut_op_U2e_U26_U2e)(self.getAnd, other.getAnd))  # type: ignore  #264 (line in Coconut source)


    @staticmethod  #266 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def __mempty__() -> And[int]:  #267 (line in Coconut source)
        return _coconut_tail_call_of(And)(-1)  #267 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #270 (line in Coconut source)
if TYPE_CHECKING:  #270 (line in Coconut source)
    class _coconut_data_fields_Ior(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #270 (line in Coconut source)
        __match_args__ = ('getIor',)  #270 (line in Coconut source)
        def __new__(cls, getIor: '_coconut_typevar_A_1'):  #270 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #270 (line in Coconut source)
        @_coconut.property  #270 (line in Coconut source)
        def getIor(self) -> '_coconut_typevar_A_1':  #270 (line in Coconut source)
            raise _coconut.NotImplementedError()  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    class _coconut_data_fields_Ior(_coconut.typing.NamedTuple("Ior", [("getIor", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #270 (line in Coconut source)
        __slots__ = ()  #270 (line in Coconut source)
class Ior(_coconut_data_fields_Ior[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #270 (line in Coconut source)
    """
    newtype Ior a = Ior {getIor :: a}
    -- the monoid of .|. (mempty is 0)
    """  #274 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('getIor',)  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getIor,) = _coconut.data_field_getters(1)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)

    @_coconut_tco  # type: ignore  #275 (line in Coconut source)
    def __mappend__(self, other: Ior[_coconut_typevar_A_1]) -> Ior[_coconut_typevar_A_1]:  # type: ignore  #275 (line in Coconut source)
        return _coconut_tail_call_of(Ior)((_coconut_op_U2e_U7c_U2e)(self.getIor, other.getIor))  # type: ignore  #275 (line in Coconut source)


    @staticmethod  #277 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def __mempty__() -> Ior[int]:  #278 (line in Coconut source)
        return _coconut_tail_call_of(Ior)(0)  #278 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #281 (line in Coconut source)
if TYPE_CHECKING:  #281 (line in Coconut source)
    class _coconut_data_fields_Xor(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #281 (line in Coconut source)
        __match_args__ = ('getXor',)  #281 (line in Coconut source)
        def __new__(cls, getXor: '_coconut_typevar_A_2'):  #281 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #281 (line in Coconut source)
        @_coconut.property  #281 (line in Coconut source)
        def getXor(self) -> '_coconut_typevar_A_2':  #281 (line in Coconut source)
            raise _coconut.NotImplementedError()  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    class _coconut_data_fields_Xor(_coconut.typing.NamedTuple("Xor", [("getXor", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #281 (line in Coconut source)
        __slots__ = ()  #281 (line in Coconut source)
class Xor(_coconut_data_fields_Xor[_coconut_typevar_A_2], Newtype, _coconut.typing.Generic[_coconut_typevar_A_2]):  #281 (line in Coconut source)
    """
    newtype Xor a = Xor {getXor :: a}
    -- the monoid of xor (mempty is 0)
    """  #285 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('getXor',)  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getXor,) = _coconut.data_field_getters(1)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)

    @_coconut_tco  # type: ignore  #286 (line in Coconut source)
    def __mappend__(self, other: Xor[_coconut_typevar_A_2]) -> Xor[_coconut_typevar_A_2]:  # type: ignore  #286 (line in Coconut source)
        return _coconut_tail_call_of(Xor)(xor(self.getXor, other.getXor))  # type: ignore  #286 (line in Coconut source)


    @staticmethod  #288 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    def __mempty__() -> Xor[int]:  #289 (line in Coconut source)
        return _coconut_tail_call_of(Xor)(0)  #289 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #292 (line in Coconut source)
if TYPE_CHECKING:  #292 (line in Coconut source)
    class _coconut_data_fields_Iff(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #292 (line in Coconut source)
        __match_args__ = ('getIff',)  #292 (line in Coconut source)
        def __new__(cls, getIff: '_coconut_typevar_A_3'):  #292 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #292 (line in Coconut source)
        @_coconut.property  #292 (line in Coconut source)
        def getIff(self) -> '_coconut_typevar_A_3':  #292 (line in Coconut source)
            raise _coconut.NotImplementedError()  #292 (line in Coconut source)
else:  #292 (line in Coconut source)
    class _coconut_data_fields_Iff(_coconut.typing.NamedTuple("Iff", [("getIff", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #292 (line in Coconut source)
        __slots__ = ()  #292 (line in Coconut source)
class Iff(_coconut_data_fields_Iff[_coconut_typevar_A_3], Newtype, _coconut.typing.Generic[_coconut_typevar_A_3]):  #292 (line in Coconut source)
    """
    newtype Iff a = Iff {getIff :: a}
    -- the monoid of bitwise equality, complement . xor (mempty has every
    --  bit set)
    """  #297 (line in Coconut source)
    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('getIff',)  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getIff,) = _coconut.data_field_getters(1)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)

    @_coconut_tco  # type: ignore  #298 (line in Coconut source)
    def __mappend__(self, other: Iff[_coconut_typevar_A_3]) -> Iff[_coconut_typevar_A_3]:  # type: ignore  #298 (line in Coconut source)
        return _coconut_tail_call_of(Iff)(complement(xor(self.getIff, other.getIff)))  # type: ignore  #298 (line in Coconut source)


    @staticmethod  #300 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    def __mempty__() -> Iff[int]:  #301 (line in Coconut source)
        return _coconut_tail_call_of(Iff)(-1)  #301 (line in Coconut source)



__all__ = ["_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U7c_U2e", "xor", "complement", "shift", "shiftL", "shiftR", "unsafeShiftL", "unsafeShiftR", "rotate", "rotateL", "rotateR", "zeroBits", "bit", "setBit", "clearBit", "complementBit", "testBit", "popCount", "finiteBitSize", "countLeadingZeros", "countTrailingZeros", "oneBits", "bitDefault", "testBitDefault", "popCountDefault", "bitSizeMaybe", "bitSize", "isSigned", "toIntegralSized", "And", "Ior", "Xor", "Iff", "_coconut_op_U2e_U5e_U2e", "_coconut_op_U2e_U3e_U3e_U2e", "_coconut_op_U2e_U3c_U3c_U2e"]  #304 (line in Coconut source)
