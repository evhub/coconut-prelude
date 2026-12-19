#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf553823

# Compiled with Coconut version 3.3.1-post_dev10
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
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

INT_BITS: int = 64  #13 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def _size(x: int, size: _coconut.typing.Union[int, None]) -> int:  #16 (line in Coconut source)
    if size is not None:  #17 (line in Coconut source)
        return size  #17 (line in Coconut source)
    if (hasattr)(x, "__bitSize__"):  #17 (line in Coconut source)
        return _coconut_tail_call(T.cast(T.Any, x).__bitSize__)  #17 (line in Coconut source)
    return INT_BITS  #17 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #16 (line in Coconut source)


def _coconut_op_U2e_U26_U2e(x: int, y: int) -> int:  #28 (line in Coconut source)
    """
    (.&.) :: Bits a => a -> a -> a
    -- bitwise and (Python's &)
    """  #32 (line in Coconut source)
    return x & y  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U2e)  #28 (line in Coconut source)


def _coconut_op_U2e_U7c_U2e(x: int, y: int) -> int:  #36 (line in Coconut source)
    """
    (.|.) :: Bits a => a -> a -> a
    -- bitwise or (Python's |)
    """  #40 (line in Coconut source)
    return x | y  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U2e)  #36 (line in Coconut source)


def xor(x: int, y: int) -> int:  #44 (line in Coconut source)
    """
    xor :: Bits a => a -> a -> a
    """  #47 (line in Coconut source)
    return x ^ y  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #44 (line in Coconut source)


def complement(x: int) -> int:  #51 (line in Coconut source)
    """
    complement :: Bits a => a -> a
    """  #54 (line in Coconut source)
    return ~x  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #51 (line in Coconut source)


def shift(x: int, n: int) -> int:  #58 (line in Coconut source)
    """
    shift :: Bits a => a -> Int -> a
    -- shifts left for positive n and right for negative n
    """  #62 (line in Coconut source)
    return x << n if n >= 0 else x >> -n  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #58 (line in Coconut source)


def shiftL(x: int, n: int) -> int:  #66 (line in Coconut source)
    """
    shiftL :: Bits a => a -> Int -> a
    """  #69 (line in Coconut source)
    return x << n  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftL)  #66 (line in Coconut source)


def shiftR(x: int, n: int) -> int:  #73 (line in Coconut source)
    """
    shiftR :: Bits a => a -> Int -> a
    -- arithmetic shift (preserves the sign)
    """  #77 (line in Coconut source)
    return x >> n  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftR)  #73 (line in Coconut source)


unsafeShiftL = shiftL  #81 (line in Coconut source)
unsafeShiftR = shiftR  #82 (line in Coconut source)


def rotate(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #85 (line in Coconut source)
    """
    rotate :: Bits a => a -> Int -> a
    -- rotates the low size bits of x left by n (right for negative n),
    --  interpreting the result as a signed size-bit integer (or, for
    --  fixed-width integers, as x's type)
    """  #91 (line in Coconut source)
    _coconut_where_bits_0 = _size(x, size)  #93 (line in Coconut source)
    _coconut_where_mask_0 = (1 << _coconut_where_bits_0) - 1  #94 (line in Coconut source)
    _coconut_where_u_0 = int(x) & _coconut_where_mask_0  #95 (line in Coconut source)
    _coconut_where_k_0 = n % _coconut_where_bits_0  #96 (line in Coconut source)


    return _rebuild_int(x, _signed(((_coconut_where_u_0 << _coconut_where_k_0) | (_coconut_where_u_0 >> (_coconut_where_bits_0 - _coconut_where_k_0))) & _coconut_where_mask_0, _coconut_where_bits_0))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _rebuild_int(x: int, result: int) -> int:  #99 (line in Coconut source)
    if (hasattr)(x, "__bitSize__"):  #100 (line in Coconut source)
        return _coconut_tail_call(type(x), result)  #100 (line in Coconut source)
    return result  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild_int)  #99 (line in Coconut source)


def _signed(u: int, size: int) -> int:  #103 (line in Coconut source)
    return u - (1 << size) if u >> (size - 1) else u  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #103 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def rotateL(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #107 (line in Coconut source)
    """
    rotateL :: Bits a => a -> Int -> a
    """  #110 (line in Coconut source)
    return _coconut_tail_call(rotate, x, n, size)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateL)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def rotateR(x: int, n: int, size: _coconut.typing.Union[int, None]=None) -> int:  #114 (line in Coconut source)
    """
    rotateR :: Bits a => a -> Int -> a
    """  #117 (line in Coconut source)
    return _coconut_tail_call(rotate, x, -n, size)  #118 (line in Coconut source)


#: zeroBits :: Bits a => a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateR)  #114 (line in Coconut source)


zeroBits: int = 0  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


def bit(n: int) -> int:  #125 (line in Coconut source)
    """
    bit :: Bits a => Int -> a
    """  #128 (line in Coconut source)
    return 1 << n  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bit)  #125 (line in Coconut source)


def setBit(x: int, n: int) -> int:  #132 (line in Coconut source)
    """
    setBit :: Bits a => a -> Int -> a
    """  #135 (line in Coconut source)
    return x | bit(n)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBit)  #132 (line in Coconut source)


def clearBit(x: int, n: int) -> int:  #139 (line in Coconut source)
    """
    clearBit :: Bits a => a -> Int -> a
    """  #142 (line in Coconut source)
    return x & ~bit(n)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearBit)  #139 (line in Coconut source)


def complementBit(x: int, n: int) -> int:  #146 (line in Coconut source)
    """
    complementBit :: Bits a => a -> Int -> a
    """  #149 (line in Coconut source)
    return x ^ bit(n)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complementBit)  #146 (line in Coconut source)


def testBit(x: int, n: int) -> bool:  #153 (line in Coconut source)
    """
    testBit :: Bits a => a -> Int -> Bool
    """  #156 (line in Coconut source)
    return (x >> n) & 1 == 1  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testBit)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def popCount(x: int) -> int:  #160 (line in Coconut source)
    """
    popCount :: Bits a => a -> Int
    -- for negative fixed-width integers, the number of set bits in their
    --  two's complement representation; for other negative numbers,
    --  -(popCount(-x)), as for Integer
    """  #166 (line in Coconut source)
    if x >= 0:  #167 (line in Coconut source)
        return _coconut_tail_call(bin(int(x)).count, "1")  #167 (line in Coconut source)
    if (hasattr)(x, "__bitSize__"):  #167 (line in Coconut source)
        return _coconut_tail_call(bin(int(x) & ((1 << _size(x, None)) - 1)).count, "1")  #167 (line in Coconut source)
    return -bin(-int(x)).count("1")  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popCount)  #160 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def finiteBitSize(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #174 (line in Coconut source)
    """
    finiteBitSize :: FiniteBits b => b -> Int
    """  #177 (line in Coconut source)
    return _coconut_tail_call(_size, x, size)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finiteBitSize)  #174 (line in Coconut source)


def countLeadingZeros(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #181 (line in Coconut source)
    """
    countLeadingZeros :: FiniteBits b => b -> Int
    """  #184 (line in Coconut source)
    _coconut_where_bits_1 = _size(x, size)  #186 (line in Coconut source)


    return _coconut_where_bits_1 - (int(x) & ((1 << _coconut_where_bits_1) - 1)).bit_length()  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countLeadingZeros)  #181 (line in Coconut source)


def countTrailingZeros(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #189 (line in Coconut source)
    """
    countTrailingZeros :: FiniteBits b => b -> Int
    """  #192 (line in Coconut source)
    _coconut_where_bits_2 = _size(x, size)  #194 (line in Coconut source)
    _coconut_where_u_1 = int(x) & ((1 << _coconut_where_bits_2) - 1)  #195 (line in Coconut source)


    return _coconut_where_bits_2 if _coconut_where_u_1 == 0 else (_coconut_where_u_1 & -_coconut_where_u_1).bit_length() - 1  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTrailingZeros)  #189 (line in Coconut source)


__all__ = ["_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U7c_U2e", "xor", "complement", "shift", "shiftL", "shiftR", "unsafeShiftL", "unsafeShiftR", "rotate", "rotateL", "rotateR", "zeroBits", "bit", "setBit", "clearBit", "complementBit", "testBit", "popCount", "finiteBitSize", "countLeadingZeros", "countTrailingZeros"]  #198 (line in Coconut source)
