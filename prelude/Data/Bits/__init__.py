#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4ebbd9d8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Bits/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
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
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.newtype import Newtype  #15 (line in Coconut source)

INT_BITS: int = 64  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def _size(x: int, size: _coconut.typing.Optional[int]) -> int:  #20 (line in Coconut source)
    if size is not None:  #21 (line in Coconut source)
        return size  #21 (line in Coconut source)
    if (defines)(x, "__bitSize__"):  #22 (line in Coconut source)
        return _coconut_tail_call_of(method(T.cast(T.Any, x), "__bitSize__"))()  #22 (line in Coconut source)
    return INT_BITS  #23 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #20 (line in Coconut source)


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


@_coconut_tco  #88 (line in Coconut source)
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


    return _coconut_tail_call_of(_rebuild_int)(x, _signed(((_coconut_where_u_0 << _coconut_where_k_0) | (_coconut_where_u_0 >> (_coconut_where_bits_0 - _coconut_where_k_0))) & _coconut_where_mask_0, _coconut_where_bits_0))  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #88 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _rebuild_int(x: int, result: int) -> int:  #102 (line in Coconut source)
    if (defines)(x, "__bitSize__"):  #103 (line in Coconut source)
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
    if x >= 0:  #171 (line in Coconut source)
        return _coconut_tail_call_of(bin(int(x)).count)("1")  #171 (line in Coconut source)
    if (defines)(x, "__bitSize__"):  #174 (line in Coconut source)
        return _coconut_tail_call_of(bin(int(x) & ((1 << _size(x, None)) - 1)).count)(  #172 (line in Coconut source)
                "1")  #173 (line in Coconut source)
    return -bin(-int(x)).count("1")  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popCount)  #163 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def finiteBitSize(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #179 (line in Coconut source)
    """
    finiteBitSize :: FiniteBits b => b -> Int
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_size)(x, size)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finiteBitSize)  #179 (line in Coconut source)


def countLeadingZeros(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #186 (line in Coconut source)
    """
    countLeadingZeros :: FiniteBits b => b -> Int
    """  #189 (line in Coconut source)
    _coconut_where_bits_1 = _size(x, size)  #191 (line in Coconut source)


    return _coconut_where_bits_1 - (int(x) & ((1 << _coconut_where_bits_1) - 1)).bit_length()  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(countLeadingZeros)  #186 (line in Coconut source)


def countTrailingZeros(x: int, size: _coconut.typing.Union[int, None]=None) -> int:  #194 (line in Coconut source)
    """
    countTrailingZeros :: FiniteBits b => b -> Int
    """  #197 (line in Coconut source)
    _coconut_where_bits_2 = _size(x, size)  #199 (line in Coconut source)
    _coconut_where_u_1 = int(x) & ((1 << _coconut_where_bits_2) - 1)  #200 (line in Coconut source)



    return _coconut_where_bits_2 if _coconut_where_u_1 == 0 else (_coconut_where_u_1 & -_coconut_where_u_1).bit_length() - 1  #198 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTrailingZeros)  #194 (line in Coconut source)


_coconut_op_U2e_U5e_U2e = xor  #209 (line in Coconut source)
_coconut_op_U2e_U3e_U3e_U2e = shiftR  #210 (line in Coconut source)
_coconut_op_U2e_U3c_U3c_U2e = shiftL  #211 (line in Coconut source)
_coconut_op_U21_U3e_U3e_U2e = unsafeShiftR  #212 (line in Coconut source)
_coconut_op_U21_U3c_U3c_U2e = unsafeShiftL  #213 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def oneBits(x: int=0) -> int:  #216 (line in Coconut source)
    """
    oneBits :: FiniteBits a => a
    -- every bit set, at the type of x: -1 for ints, maxBound for Word types
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_rebuild_int)(x, -1)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneBits)  #216 (line in Coconut source)


bitDefault = bit  #224 (line in Coconut source)
testBitDefault = testBit  #225 (line in Coconut source)
popCountDefault = popCount  #226 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def bitSizeMaybe(x: int) -> Maybe[int]:  #229 (line in Coconut source)
    """
    bitSizeMaybe :: Bits a => a -> Maybe Int
    -- Just the size of a fixed-width integer; Nothing for a plain int,
    --  which is an Integer here
    """  #234 (line in Coconut source)
    if (defines)(x, "__bitSize__"):  #235 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_size(x, None))  #235 (line in Coconut source)
    return nothing  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitSizeMaybe)  #229 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def bitSize(x: int, size: _coconut.typing.Optional[int]=None) -> int:  #238 (line in Coconut source)
    """
    bitSize :: Bits a => a -> Int
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_size)(x, size)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitSize)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def isSigned(x: int) -> bool:  #245 (line in Coconut source)
    """
    isSigned :: Bits a => a -> Bool
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(type(x), "_signed", True)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSigned)  #245 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", bound='int', infer_variance=True)  #252 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def toIntegralSized(tp: type[_coconut_typevar_N_0], x: int) -> Maybe[_coconut_typevar_N_0]:  #252 (line in Coconut source)
    """
    toIntegralSized :: (Integral a, Integral b, Bits a, Bits b) => a -> Maybe b
    -- toIntegralSized(T, x) is Just(T(x)) if x fits in T (by its minBound
    --  and maxBound), and Nothing otherwise; any int fits in int
    """  #257 (line in Coconut source)
    from prelude.base.enum import minBound  #258 (line in Coconut source)
    from prelude.base.enum import maxBound  #258 (line in Coconut source)
    if not (defines)(tp, "__minBound__") or int(minBound(tp)) <= x <= int(maxBound(tp)):  #261 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tp(x))  #260 (line in Coconut source)
    return nothing  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIntegralSized)  #252 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  # type: ignore  #271 (line in Coconut source)
if TYPE_CHECKING:  #266 (line in Coconut source)
    class _coconut_data_fields_And(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #266 (line in Coconut source)
        __match_args__ = ('getAnd',)  #266 (line in Coconut source)
        def __new__(cls, getAnd: '_coconut_typevar_A_0'):  #266 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #266 (line in Coconut source)
        @_coconut.property  #266 (line in Coconut source)
        def getAnd(self) -> '_coconut_typevar_A_0':  #266 (line in Coconut source)
            raise _coconut.NotImplementedError()  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    class _coconut_data_fields_And(_coconut.NamedTuple("And", [("getAnd", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #266 (line in Coconut source)
        __slots__ = ()  #266 (line in Coconut source)
class And(_coconut_data_fields_And[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #266 (line in Coconut source)
    """
    newtype And a = And {getAnd :: a}
    -- the monoid of .&. (mempty has every bit set)
    """  #270 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('getAnd',)  #266 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        getAnd: _coconut_typevar_A_0  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAnd,) = _coconut.data_field_getters(1)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #266 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #266 (line in Coconut source)
        __iter_getitem__ = None  #266 (line in Coconut source)

    def __mappend__(self, other: And[_coconut_typevar_B_0]) -> And[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  # type: ignore  #271 (line in Coconut source)
        return And((_coconut_op_U2e_U26_U2e)(self.getAnd, other.getAnd))  # type: ignore  #271 (line in Coconut source)


    @staticmethod  #273 (line in Coconut source)
    def __mempty__() -> And[int]:  #274 (line in Coconut source)
        return And(-1)  #274 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAnd',))  #274 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #277 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  # type: ignore  #282 (line in Coconut source)
if TYPE_CHECKING:  #277 (line in Coconut source)
    class _coconut_data_fields_Ior(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #277 (line in Coconut source)
        __match_args__ = ('getIor',)  #277 (line in Coconut source)
        def __new__(cls, getIor: '_coconut_typevar_A_1'):  #277 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #277 (line in Coconut source)
        @_coconut.property  #277 (line in Coconut source)
        def getIor(self) -> '_coconut_typevar_A_1':  #277 (line in Coconut source)
            raise _coconut.NotImplementedError()  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    class _coconut_data_fields_Ior(_coconut.NamedTuple("Ior", [("getIor", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #277 (line in Coconut source)
        __slots__ = ()  #277 (line in Coconut source)
class Ior(_coconut_data_fields_Ior[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #277 (line in Coconut source)
    """
    newtype Ior a = Ior {getIor :: a}
    -- the monoid of .|. (mempty is 0)
    """  #281 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('getIor',)  #277 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #277 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #277 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        getIor: _coconut_typevar_A_1  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getIor,) = _coconut.data_field_getters(1)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #277 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #277 (line in Coconut source)
        __iter_getitem__ = None  #277 (line in Coconut source)

    def __mappend__(self, other: Ior[_coconut_typevar_B_1]) -> Ior[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_1]]:  # type: ignore  #282 (line in Coconut source)
        return Ior((_coconut_op_U2e_U7c_U2e)(self.getIor, other.getIor))  # type: ignore  #282 (line in Coconut source)


    @staticmethod  #284 (line in Coconut source)
    def __mempty__() -> Ior[int]:  #285 (line in Coconut source)
        return Ior(0)  #285 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getIor',))  #285 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  # type: ignore  #293 (line in Coconut source)
if TYPE_CHECKING:  #288 (line in Coconut source)
    class _coconut_data_fields_Xor(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #288 (line in Coconut source)
        __match_args__ = ('getXor',)  #288 (line in Coconut source)
        def __new__(cls, getXor: '_coconut_typevar_A_2'):  #288 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #288 (line in Coconut source)
        @_coconut.property  #288 (line in Coconut source)
        def getXor(self) -> '_coconut_typevar_A_2':  #288 (line in Coconut source)
            raise _coconut.NotImplementedError()  #288 (line in Coconut source)
else:  #288 (line in Coconut source)
    class _coconut_data_fields_Xor(_coconut.NamedTuple("Xor", [("getXor", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #288 (line in Coconut source)
        __slots__ = ()  #288 (line in Coconut source)
class Xor(_coconut_data_fields_Xor[_coconut_typevar_A_2], Newtype, _coconut.typing.Generic[_coconut_typevar_A_2]):  #288 (line in Coconut source)
    """
    newtype Xor a = Xor {getXor :: a}
    -- the monoid of xor (mempty is 0)
    """  #292 (line in Coconut source)
    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('getXor',)  #288 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #288 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #288 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        getXor: _coconut_typevar_A_2  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getXor,) = _coconut.data_field_getters(1)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #288 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #288 (line in Coconut source)
        __iter_getitem__ = None  #288 (line in Coconut source)

    def __mappend__(self, other: Xor[_coconut_typevar_B_2]) -> Xor[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_2]]:  # type: ignore  #293 (line in Coconut source)
        return Xor(xor(self.getXor, other.getXor))  # type: ignore  #293 (line in Coconut source)


    @staticmethod  #295 (line in Coconut source)
    def __mempty__() -> Xor[int]:  #296 (line in Coconut source)
        return Xor(0)  #296 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getXor',))  #296 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #299 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  # type: ignore  #305 (line in Coconut source)
if TYPE_CHECKING:  #299 (line in Coconut source)
    class _coconut_data_fields_Iff(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #299 (line in Coconut source)
        __match_args__ = ('getIff',)  #299 (line in Coconut source)
        def __new__(cls, getIff: '_coconut_typevar_A_3'):  #299 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #299 (line in Coconut source)
        @_coconut.property  #299 (line in Coconut source)
        def getIff(self) -> '_coconut_typevar_A_3':  #299 (line in Coconut source)
            raise _coconut.NotImplementedError()  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    class _coconut_data_fields_Iff(_coconut.NamedTuple("Iff", [("getIff", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #299 (line in Coconut source)
        __slots__ = ()  #299 (line in Coconut source)
class Iff(_coconut_data_fields_Iff[_coconut_typevar_A_3], Newtype, _coconut.typing.Generic[_coconut_typevar_A_3]):  #299 (line in Coconut source)
    """
    newtype Iff a = Iff {getIff :: a}
    -- the monoid of bitwise equality, complement . xor (mempty has every
    --  bit set)
    """  #304 (line in Coconut source)
    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ('getIff',)  #299 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        getIff: _coconut_typevar_A_3  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #299 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getIff,) = _coconut.data_field_getters(1)  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #299 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #299 (line in Coconut source)
        __iter_getitem__ = None  #299 (line in Coconut source)

    def __mappend__(self, other: Iff[_coconut_typevar_B_3]) -> Iff[_coconut.Union[_coconut_typevar_A_3, _coconut_typevar_B_3]]:  # type: ignore  #305 (line in Coconut source)
        return Iff(complement(xor(self.getIff, other.getIff)))  # type: ignore  #305 (line in Coconut source)


    @staticmethod  #307 (line in Coconut source)
    def __mempty__() -> Iff[int]:  #308 (line in Coconut source)
        return Iff(-1)  #308 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getIff',))  #308 (line in Coconut source)

getAnd = ((lambda _coconut_obj: _coconut_obj.getAnd) if TYPE_CHECKING else _coconut.operator.attrgetter("getAnd"))  #311 (line in Coconut source)
getIor = ((lambda _coconut_obj: _coconut_obj.getIor) if TYPE_CHECKING else _coconut.operator.attrgetter("getIor"))  #312 (line in Coconut source)
getXor = ((lambda _coconut_obj: _coconut_obj.getXor) if TYPE_CHECKING else _coconut.operator.attrgetter("getXor"))  #313 (line in Coconut source)
getIff = ((lambda _coconut_obj: _coconut_obj.getIff) if TYPE_CHECKING else _coconut.operator.attrgetter("getIff"))  #314 (line in Coconut source)


__all__ = ["_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U7c_U2e",  #317 (line in Coconut source)
    "xor",  #320 (line in Coconut source)
    "complement",  #321 (line in Coconut source)
    "shift",  #322 (line in Coconut source)
    "shiftL",  #323 (line in Coconut source)
    "shiftR",  #324 (line in Coconut source)
    "unsafeShiftL",  #325 (line in Coconut source)
    "unsafeShiftR",  #326 (line in Coconut source)
    "rotate",  #327 (line in Coconut source)
    "rotateL",  #328 (line in Coconut source)
    "rotateR",  #329 (line in Coconut source)
    "zeroBits",  #330 (line in Coconut source)
    "bit",  #331 (line in Coconut source)
    "setBit",  #332 (line in Coconut source)
    "clearBit",  #333 (line in Coconut source)
    "complementBit",  #334 (line in Coconut source)
    "testBit",  #335 (line in Coconut source)
    "popCount",  #336 (line in Coconut source)
    "finiteBitSize",  #337 (line in Coconut source)
    "countLeadingZeros",  #338 (line in Coconut source)
    "countTrailingZeros",  #339 (line in Coconut source)
    "oneBits",  #340 (line in Coconut source)
    "bitDefault",  #341 (line in Coconut source)
    "testBitDefault",  #342 (line in Coconut source)
    "popCountDefault",  #343 (line in Coconut source)
    "bitSizeMaybe",  #344 (line in Coconut source)
    "bitSize",  #345 (line in Coconut source)
    "isSigned",  #346 (line in Coconut source)
    "toIntegralSized",  #347 (line in Coconut source)
    "And",  #348 (line in Coconut source)
    "Ior",  #349 (line in Coconut source)
    "Xor",  #350 (line in Coconut source)
    "Iff", "_coconut_op_U2e_U5e_U2e", "_coconut_op_U2e_U3e_U3e_U2e", "_coconut_op_U2e_U3c_U3c_U2e",  #351 (line in Coconut source)
    "getAnd",  #355 (line in Coconut source)
    "getIor",  #356 (line in Coconut source)
    "getXor",  #357 (line in Coconut source)
    "getIff", "_coconut_op_U21_U3e_U3e_U2e", "_coconut_op_U21_U3c_U3c_U2e"]  #358 (line in Coconut source)
