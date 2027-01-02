#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc0c3a360

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Core/Floating.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Core.Floating: operations on symbolic floating point numbers, with any way of rounding.

On values that are known, they give exactly what IEEE 754 says. The prelude's own solver doesn't
know about floating point numbers, so questions about symbolic ones need Z3.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import enum as _enum  #8 (line in Coconut source)
import math as _math  #9 (line in Coconut source)
import struct as _struct  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from fractions import Fraction  #12 (line in Coconut source)

from prelude.Data.SBV.Core.Data import also_evaluates  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import lifted  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literal  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import make  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBool  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KDouble  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KFloat  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import kindOfType  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KReal  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import ite  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sNot  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SDouble  #21 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SFloat  #21 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SWord32  #21 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SWord64  #21 (line in Coconut source)
from prelude.typevars import TypeForm  #22 (line in Coconut source)


class RoundingMode(_enum.Enum):  #25 (line in Coconut source)
    """
    data RoundingMode = RoundNearestTiesToEven | RoundNearestTiesToAway | RoundTowardPositive
                      | RoundTowardNegative | RoundTowardZero
    """  #29 (line in Coconut source)
    RoundNearestTiesToEven = "RNE"  #30 (line in Coconut source)
    RoundNearestTiesToAway = "RNA"  #31 (line in Coconut source)
    RoundTowardPositive = "RTP"  #32 (line in Coconut source)
    RoundTowardNegative = "RTN"  #33 (line in Coconut source)
    RoundTowardZero = "RTZ"  #34 (line in Coconut source)


#: sRNE :: SRoundingMode
sRNE: RoundingMode = RoundingMode.RoundNearestTiesToEven  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

#: sRNA :: SRoundingMode
sRNA: RoundingMode = RoundingMode.RoundNearestTiesToAway  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)

#: sRTP :: SRoundingMode
sRTP: RoundingMode = RoundingMode.RoundTowardPositive  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: sRTN :: SRoundingMode
sRTN: RoundingMode = RoundingMode.RoundTowardNegative  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

#: sRTZ :: SRoundingMode
sRTZ: RoundingMode = RoundingMode.RoundTowardZero  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


# What a rounded result is:


def _carried(mode: str, negative: bool, whole: int, rest: Fraction) -> int:  #56 (line in Coconut source)
    """Whether what's cut off makes a number's last digit one more."""  #57 (line in Coconut source)
    _coconut_where_half_0 = Fraction(1, 2)  #65 (line in Coconut source)


    return int(  #58 (line in Coconut source)
        rest > _coconut_where_half_0 or (rest == _coconut_where_half_0 and whole % 2 == 1) if mode == "RNE"  #59 (line in Coconut source)
        else rest >= _coconut_where_half_0 if mode == "RNA"  #60 (line in Coconut source)
        else rest > 0 and not negative if mode == "RTP"  #61 (line in Coconut source)
        else rest > 0 and negative if mode == "RTN"  #62 (line in Coconut source)
        else False)  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_carried)  #56 (line in Coconut source)


def _exponent(x: Fraction) -> int:  #68 (line in Coconut source)
    """The exponent of the largest power of two that isn't more than a positive number."""  #69 (line in Coconut source)
    _coconut_where_guess_0 = x.numerator.bit_length() - x.denominator.bit_length()  #71 (line in Coconut source)


    return _coconut_where_guess_0 if Fraction(2)**_coconut_where_guess_0 <= x else _coconut_where_guess_0 - 1  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exponent)  #68 (line in Coconut source)


def rounded(kind: Kind, mode: str, x: Fraction) -> float:  #74 (line in Coconut source)
    """The floating point number of a kind for an exact one, which isn't zero."""  #75 (line in Coconut source)
    digits, lowest, highest = (24, -149, 128) if kind == KFloat() else (53, -1074, 1024)  #76 (line in Coconut source)
    negative = x < 0  #77 (line in Coconut source)
    place = max(_exponent(abs(x)) - digits + 1, lowest)  #78 (line in Coconut source)
    exact = abs(x) / Fraction(2)**place  #79 (line in Coconut source)
    whole = _math.floor(exact)  #80 (line in Coconut source)
    found = Fraction(2)**place * (  #81 (line in Coconut source)
        whole + _carried(mode, negative, whole, exact - whole))  #82 (line in Coconut source)
    largest = Fraction(2)**highest - Fraction(2)**(highest - digits)  #84 (line in Coconut source)
    stays = mode == "RTZ" or mode == ("RTP" if negative else "RTN")  #85 (line in Coconut source)
    size = (  #86 (line in Coconut source)
        float(found) if found <= largest else float(largest) if stays else _math.inf)  #87 (line in Coconut source)
    return -size if negative else size  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rounded)  #74 (line in Coconut source)


def _zero(negative: bool) -> float:  #92 (line in Coconut source)
    return -0.0 if negative else 0.0  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zero)  #92 (line in Coconut source)


def _is_negative(x: float) -> bool:  #95 (line in Coconut source)
    return _math.copysign(1, x) < 0  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_negative)  #95 (line in Coconut source)


def _finite(*xs: float) -> bool:  #98 (line in Coconut source)
    return all(map(_math.isfinite, xs))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finite)  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _added(mode: str, kind: Kind, x: float, y: float) -> float:  #101 (line in Coconut source)
    if not _finite(x, y):  #102 (line in Coconut source)
        return x + y  #103 (line in Coconut source)
    total = Fraction(x) + Fraction(y)  #104 (line in Coconut source)
    if total:  #106 (line in Coconut source)
        return _coconut_tail_call_of(rounded)(kind, mode, total)  #106 (line in Coconut source)
    if x == 0 and _is_negative(x) == _is_negative(y):  #107 (line in Coconut source)
        return x  #107 (line in Coconut source)
    return _coconut_tail_call_of(_zero)(mode == "RTN")  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added)  #101 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _product(mode: str, kind: Kind, x: float, y: float) -> float:  #112 (line in Coconut source)
    _coconut_where_exact_0 = Fraction(x) * Fraction(y) if _finite(x, y) else Fraction(0)  #117 (line in Coconut source)


    if not _finite(x, y):  #113 (line in Coconut source)
        return x * y  #113 (line in Coconut source)
    if _coconut_where_exact_0:  #114 (line in Coconut source)
        return _coconut_tail_call_of(rounded)(kind, mode, _coconut_where_exact_0)  #114 (line in Coconut source)
    return _coconut_tail_call_of(_zero)(_is_negative(x) != _is_negative(y))  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _quotient(mode: str, kind: Kind, x: float, y: float) -> float:  #120 (line in Coconut source)
    negative = _is_negative(x) != _is_negative(y)  #121 (line in Coconut source)
    if _math.isnan(x) or _math.isnan(y) or (x == 0 and y == 0) or (  #122 (line in Coconut source)
        _math.isinf(x) and _math.isinf(y)):  #123 (line in Coconut source)
        return _math.nan  #125 (line in Coconut source)
    if _math.isinf(x) or y == 0:  #126 (line in Coconut source)
        return -_math.inf if negative else _math.inf  #127 (line in Coconut source)
    if _math.isinf(y) or x == 0:  #128 (line in Coconut source)
        return _coconut_tail_call_of(_zero)(negative)  #129 (line in Coconut source)
    return _coconut_tail_call_of(rounded)(kind, mode, Fraction(x) / Fraction(y))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quotient)  #120 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _fused(mode: str, kind: Kind, x: float, y: float, z: float) -> float:  #133 (line in Coconut source)
    if not _finite(x, y):  #134 (line in Coconut source)
        return x * y + z  #135 (line in Coconut source)
    if not _finite(z):  #136 (line in Coconut source)
        return z  #137 (line in Coconut source)
    exact = Fraction(x) * Fraction(y)  #138 (line in Coconut source)
    if exact + Fraction(z):  #140 (line in Coconut source)
        return _coconut_tail_call_of(rounded)(kind, mode, exact + Fraction(z))  #140 (line in Coconut source)
    if not exact:  #143 (line in Coconut source)
        return _coconut_tail_call_of(_added)(  #141 (line in Coconut source)
                mode, kind, _zero(_is_negative(x) != _is_negative(y)), z)  #142 (line in Coconut source)
    return _coconut_tail_call_of(_zero)(mode == "RTN")  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fused)  #133 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _root(mode: str, kind: Kind, x: float) -> float:  #148 (line in Coconut source)
    if _math.isnan(x) or x == 0 or x == _math.inf:  #149 (line in Coconut source)
        return x  #150 (line in Coconut source)
    if x < 0:  #151 (line in Coconut source)
        return _math.nan  #152 (line in Coconut source)
    # (with many more digits than there's room for, and one at the end if it isn't exact)
    square = Fraction(x) * 4**700  #154 (line in Coconut source)
    root = _math.isqrt(_math.floor(square))  #155 (line in Coconut source)
    return _coconut_tail_call_of(rounded)(  #156 (line in Coconut source)
        kind, mode, Fraction(2 * root + int(root * root != square), 2**701))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #148 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _integral(mode: str, x: float) -> float:  #161 (line in Coconut source)
    _coconut_where_whole_0 = _math.floor(abs(x)) if _finite(x) else 0  #170 (line in Coconut source)


    if not _finite(x) or x == _coconut_where_whole_0:  #162 (line in Coconut source)
        return x  #162 (line in Coconut source)
    return _coconut_tail_call_of(_math.copysign)(  #163 (line in Coconut source)
            float(  #164 (line in Coconut source)
                _coconut_where_whole_0 + _carried(mode, _is_negative(x), _coconut_where_whole_0, Fraction(abs(x)) - _coconut_where_whole_0)), x)  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral)  #161 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _remainder(x: float, y: float) -> float:  #173 (line in Coconut source)
    if _math.isnan(x) or _math.isnan(y) or _math.isinf(x) or y == 0:  #174 (line in Coconut source)
        return _math.nan  #174 (line in Coconut source)
    return _coconut_tail_call_of(_math.remainder)(x, y)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remainder)  #173 (line in Coconut source)


def _smaller(x: float, y: float) -> float:  #179 (line in Coconut source)
    return y if _math.isnan(x) else x if _math.isnan(y) or x < y else y  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smaller)  #179 (line in Coconut source)


def _larger(x: float, y: float) -> float:  #183 (line in Coconut source)
    return y if _math.isnan(x) else x if _math.isnan(y) or x > y else y  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_larger)  #183 (line in Coconut source)


_TESTS: T.Mapping[str, _coconut.typing.Callable[[Kind, float], bool]] = _coconut_frozendict({"Normal": lambda kind, x: _finite(x) and abs(x) >= _least_normal(kind),  #187 (line in Coconut source)
    "Subnormal": lambda kind, x: 0 < abs(x) < _least_normal(kind),  #189 (line in Coconut source)
    "Zero": lambda _kind, x: x == 0,  #190 (line in Coconut source)
    "Infinite": lambda _kind, x: _math.isinf(x),  #191 (line in Coconut source)
    "NaN": lambda _kind, x: _math.isnan(x),  #192 (line in Coconut source)
    "Negative": lambda _kind, x: _is_negative(x) and not _math.isnan(x),  #193 (line in Coconut source)
    "Positive": lambda _kind, x: not _is_negative(x) and not _math.isnan(x)})  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)


def _least_normal(kind: Kind) -> float:  #198 (line in Coconut source)
    return 2.0**(-126 if kind == KFloat() else -1022)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_least_normal)  #198 (line in Coconut source)


def _packed(kind: Kind) -> (_coconut.typing.Tuple[str, str]):  #201 (line in Coconut source)
    return (("<f", "<I") if kind == KFloat() else ("<d", "<Q"))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #201 (line in Coconut source)


def _repacked(formats: _coconut.typing.Sequence[str], x: T.Any) -> T.Any:  #206 (line in Coconut source)
    return _struct.unpack(formats[1], _struct.pack(formats[0], x))[0]  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repacked)  #206 (line in Coconut source)


def _mode(info: T.Any) -> str:  #210 (line in Coconut source)
    return ("RNE" if info is None else info)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mode)  #210 (line in Coconut source)


def _arithmetic(func: _coconut.typing.Callable[..., float]) -> _coconut.typing.Callable[..., float]:  #213 (line in Coconut source)
    return lambda info, kind, *args: func(_mode(info), kind, *map(((lambda _coconut_obj: _coconut_obj.info) if TYPE_CHECKING else _coconut.operator.attrgetter("info")), args))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic)  #213 (line in Coconut source)


def _without_rounding(func: _coconut.typing.Callable[..., float]) -> _coconut.typing.Callable[..., float]:  #217 (line in Coconut source)
    return lambda _info, _kind, *args: func(*map(((lambda _coconut_obj: _coconut_obj.info) if TYPE_CHECKING else _coconut.operator.attrgetter("info")), args))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_rounding)  #217 (line in Coconut source)


also_evaluates(  #221 (line in Coconut source)
    _coconut_frozendict({"fp.add": _arithmetic(_added),  #222 (line in Coconut source)
    "fp.sub": _arithmetic(lambda mode, kind, x, y: _added(mode, kind, x, -y)),  #223 (line in Coconut source)
    "fp.mul": _arithmetic(_product),  #224 (line in Coconut source)
    "fp.div": _arithmetic(_quotient),  #225 (line in Coconut source)
    "fp.fma": _arithmetic(_fused),  #226 (line in Coconut source)
    "fp.sqrt": _arithmetic(_root),  #227 (line in Coconut source)
    "fp.round": lambda info, _kind, x: _integral(info, x.info),  #228 (line in Coconut source)
    "fp.rem": _without_rounding(_remainder),  #229 (line in Coconut source)
    "fp.min": _without_rounding(_smaller),  #230 (line in Coconut source)
    "fp.max": _without_rounding(_larger),  #231 (line in Coconut source)
    "fp.is": lambda info, _kind, x: _TESTS[info](x.kind, x.info),  #232 (line in Coconut source)
    "fp.convert": lambda info, kind, x: _conversion(info, kind, x.info),  #233 (line in Coconut source)
    "fp.toBits": lambda _info, _kind, x: _repacked(_packed(x.kind), x.info),  #234 (line in Coconut source)
    "fp.fromBits": lambda _info, kind, x: _repacked(_packed(kind)[::-1], int(x.info))}))  #235 (line in Coconut source)


# Arithmetic:


@_coconut_tco  #242 (line in Coconut source)
def _with_mode(op: str, mode: RoundingMode, x: SBV[T.Any], *rest: T.Any) -> SBV[T.Any]:  #242 (line in Coconut source)
    return _coconut_tail_call_of(make)(op, mode.value, (x, *(lifted(x.kind, y) for y in rest)), x.kind)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mode)  #242 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #246 (line in Coconut source)

def fpAbs(x: SBV[_coconut_typevar_A_0]) -> SBV[_coconut_typevar_A_0]:  #246 (line in Coconut source)
    """
    fpAbs :: IEEEFloating a => SBV a -> SBV a
    """  #249 (line in Coconut source)
    return abs(x)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpAbs)  #246 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #253 (line in Coconut source)

def fpNeg(x: SBV[_coconut_typevar_A_1]) -> SBV[_coconut_typevar_A_1]:  #253 (line in Coconut source)
    """
    fpNeg :: IEEEFloating a => SBV a -> SBV a
    """  #256 (line in Coconut source)
    return -x  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpNeg)  #253 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def fpAdd(mode: RoundingMode, x: SBV[_coconut_typevar_A_2], y: _coconut.typing.Union[SBV[_coconut_typevar_A_2], _coconut_typevar_A_2]) -> SBV[_coconut_typevar_A_2]:  #260 (line in Coconut source)
    """
    fpAdd :: IEEEFloating a => SRoundingMode -> SBV a -> SBV a -> SBV a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)("fp.add", mode, x, y)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpAdd)  #260 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def fpSub(mode: RoundingMode, x: SBV[_coconut_typevar_A_3], y: _coconut.typing.Union[SBV[_coconut_typevar_A_3], _coconut_typevar_A_3]) -> SBV[_coconut_typevar_A_3]:  #267 (line in Coconut source)
    """
    fpSub :: IEEEFloating a => SRoundingMode -> SBV a -> SBV a -> SBV a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)("fp.sub", mode, x, y)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpSub)  #267 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def fpMul(mode: RoundingMode, x: SBV[_coconut_typevar_A_4], y: _coconut.typing.Union[SBV[_coconut_typevar_A_4], _coconut_typevar_A_4]) -> SBV[_coconut_typevar_A_4]:  #274 (line in Coconut source)
    """
    fpMul :: IEEEFloating a => SRoundingMode -> SBV a -> SBV a -> SBV a
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)("fp.mul", mode, x, y)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpMul)  #274 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def fpDiv(mode: RoundingMode, x: SBV[_coconut_typevar_A_5], y: _coconut.typing.Union[SBV[_coconut_typevar_A_5], _coconut_typevar_A_5]) -> SBV[_coconut_typevar_A_5]:  #281 (line in Coconut source)
    """
    fpDiv :: IEEEFloating a => SRoundingMode -> SBV a -> SBV a -> SBV a
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)("fp.div", mode, x, y)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpDiv)  #281 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def fpFMA(  #288 (line in Coconut source)
    mode: RoundingMode,  #289 (line in Coconut source)
    x: SBV[_coconut_typevar_A_6],  #290 (line in Coconut source)
    y: _coconut.typing.Union[SBV[_coconut_typevar_A_6], _coconut_typevar_A_6],  #291 (line in Coconut source)
    z: _coconut.typing.Union[SBV[_coconut_typevar_A_6], _coconut_typevar_A_6]  #292 (line in Coconut source)
    ) -> SBV[_coconut_typevar_A_6]:  #293 (line in Coconut source)
    """
    fpFMA :: IEEEFloating a => SRoundingMode -> SBV a -> SBV a -> SBV a -> SBV a
    -- x * y + z, which is rounded only once
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)("fp.fma", mode, x, y, z)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpFMA)  #288 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def fpSqrt(mode: RoundingMode, x: SBV[_coconut_typevar_A_7]) -> SBV[_coconut_typevar_A_7]:  #301 (line in Coconut source)
    """
    fpSqrt :: IEEEFloating a => SRoundingMode -> SBV a -> SBV a
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)("fp.sqrt", mode, x)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpSqrt)  #301 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def fpRem(x: SBV[_coconut_typevar_A_8], y: _coconut.typing.Union[SBV[_coconut_typevar_A_8], _coconut_typevar_A_8]) -> SBV[_coconut_typevar_A_8]:  #308 (line in Coconut source)
    """
    fpRem :: IEEEFloating a => SBV a -> SBV a -> SBV a
    -- x - y * n, for the n that's closest to x / y
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(make)("fp.rem", None, (x, lifted(x.kind, y)), x.kind)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpRem)  #308 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def fpRoundToIntegral(mode: RoundingMode, x: SBV[_coconut_typevar_A_9]) -> SBV[_coconut_typevar_A_9]:  #316 (line in Coconut source)
    """
    fpRoundToIntegral :: IEEEFloating a => SRoundingMode -> SBV a -> SBV a
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_with_mode)("fp.round", mode, x)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpRoundToIntegral)  #316 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def fpMin(x: SBV[_coconut_typevar_A_10], y: _coconut.typing.Union[SBV[_coconut_typevar_A_10], _coconut_typevar_A_10]) -> SBV[_coconut_typevar_A_10]:  #323 (line in Coconut source)
    """
    fpMin :: IEEEFloating a => SBV a -> SBV a -> SBV a
    -- of zeros with different signs, it's the second one
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_lesser)("fp.min", x, lifted(x.kind, y))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpMin)  #323 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #331 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def fpMax(x: SBV[_coconut_typevar_A_11], y: _coconut.typing.Union[SBV[_coconut_typevar_A_11], _coconut_typevar_A_11]) -> SBV[_coconut_typevar_A_11]:  #331 (line in Coconut source)
    """
    fpMax :: IEEEFloating a => SBV a -> SBV a -> SBV a
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(_lesser)("fp.max", x, lifted(x.kind, y))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpMax)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def _lesser(op: str, x: SBV[T.Any], y: SBV[T.Any]) -> SBV[T.Any]:  #338 (line in Coconut source)
    return _coconut_tail_call_of(ite)(fpIsZero(x) & fpIsZero(y), y, make(op, None, (x, y), x.kind))  #339 (line in Coconut source)


# What kind of number one is:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lesser)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def _test(name: str, x: SBV[T.Any]) -> SBool:  #345 (line in Coconut source)
    return _coconut_tail_call_of(make)("fp.is", name, (x,), KBool())  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test)  #345 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #348 (line in Coconut source)

def fpIsEqualObject(x: SBV[_coconut_typevar_A_12], y: _coconut.typing.Union[SBV[_coconut_typevar_A_12], _coconut_typevar_A_12]) -> SBool:  #348 (line in Coconut source)
    """
    fpIsEqualObject :: IEEEFloating a => SBV a -> SBV a -> SBool
    -- whether two numbers are the same, which NaNs are, but not 0 and -0
    """  #352 (line in Coconut source)
    _coconut_where_other_0: SBV[T.Any] = lifted(x.kind, y)  #356 (line in Coconut source)


    return (fpIsNaN(x) & fpIsNaN(_coconut_where_other_0)) | (  #353 (line in Coconut source)
        (x == _coconut_where_other_0) & (fpIsNegative(x) == fpIsNegative(_coconut_where_other_0)))  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsEqualObject)  #348 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def fpIsNormal(x: SBV[T.Any]) -> SBool:  #359 (line in Coconut source)
    """
    fpIsNormal :: IEEEFloating a => SBV a -> SBool
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(_test)("Normal", x)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsNormal)  #359 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def fpIsSubnormal(x: SBV[T.Any]) -> SBool:  #366 (line in Coconut source)
    """
    fpIsSubnormal :: IEEEFloating a => SBV a -> SBool
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(_test)("Subnormal", x)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsSubnormal)  #366 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def fpIsZero(x: SBV[T.Any]) -> SBool:  #373 (line in Coconut source)
    """
    fpIsZero :: IEEEFloating a => SBV a -> SBool
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(_test)("Zero", x)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsZero)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def fpIsInfinite(x: SBV[T.Any]) -> SBool:  #380 (line in Coconut source)
    """
    fpIsInfinite :: IEEEFloating a => SBV a -> SBool
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(_test)("Infinite", x)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsInfinite)  #380 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def fpIsNaN(x: SBV[T.Any]) -> SBool:  #387 (line in Coconut source)
    """
    fpIsNaN :: IEEEFloating a => SBV a -> SBool
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(_test)("NaN", x)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsNaN)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def fpIsNegative(x: SBV[T.Any]) -> SBool:  #394 (line in Coconut source)
    """
    fpIsNegative :: IEEEFloating a => SBV a -> SBool
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(_test)("Negative", x)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsNegative)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def fpIsPositive(x: SBV[T.Any]) -> SBool:  #401 (line in Coconut source)
    """
    fpIsPositive :: IEEEFloating a => SBV a -> SBool
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(_test)("Positive", x)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsPositive)  #401 (line in Coconut source)


def fpIsNegativeZero(x: SBV[T.Any]) -> SBool:  #408 (line in Coconut source)
    """
    fpIsNegativeZero :: IEEEFloating a => SBV a -> SBool
    """  #411 (line in Coconut source)
    return fpIsZero(x) & fpIsNegative(x)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsNegativeZero)  #408 (line in Coconut source)


def fpIsPositiveZero(x: SBV[T.Any]) -> SBool:  #415 (line in Coconut source)
    """
    fpIsPositiveZero :: IEEEFloating a => SBV a -> SBool
    """  #418 (line in Coconut source)
    return fpIsZero(x) & fpIsPositive(x)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsPositiveZero)  #415 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def fpIsPoint(x: SBV[T.Any]) -> SBool:  #422 (line in Coconut source)
    """
    fpIsPoint :: IEEEFloating a => SBV a -> SBool
    -- whether it's a number on the line of numbers, neither infinite nor NaN
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(sNot)(fpIsNaN(x) | fpIsInfinite(x))  #427 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fpIsPoint)  #422 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def toSFloat(mode: RoundingMode, x: SBV[T.Any]) -> SFloat:  #433 (line in Coconut source)
    """
    toSFloat :: IEEEFloatConvertible a => SRoundingMode -> SBV a -> SFloat
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(_converted)(mode, KFloat(), x)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSFloat)  #433 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def toSDouble(mode: RoundingMode, x: SBV[T.Any]) -> SDouble:  #440 (line in Coconut source)
    """
    toSDouble :: IEEEFloatConvertible a => SRoundingMode -> SBV a -> SDouble
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(_converted)(mode, KDouble(), x)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSDouble)  #440 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def fromSFloat(mode: RoundingMode, tp: TypeForm[_coconut_typevar_A_13], x: SFloat) -> SBV[_coconut_typevar_A_13]:  #447 (line in Coconut source)
    """
    fromSFloat :: IEEEFloatConvertible a => SRoundingMode -> SFloat -> SBV a
    -- the type to convert to comes second. A number that doesn't fit gives anything
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(_converted)(mode, kindOfType(tp), x)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSFloat)  #447 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #455 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def fromSDouble(mode: RoundingMode, tp: TypeForm[_coconut_typevar_A_14], x: SDouble) -> SBV[_coconut_typevar_A_14]:  #455 (line in Coconut source)
    """
    fromSDouble :: IEEEFloatConvertible a => SRoundingMode -> SDouble -> SBV a
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(_converted)(mode, kindOfType(tp), x)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSDouble)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _converted(mode: RoundingMode, kind: Kind, x: SBV[T.Any]) -> SBV[T.Any]:  #462 (line in Coconut source)
    if x.kind == kind:  #463 (line in Coconut source)
        return x  #463 (line in Coconut source)
    return _coconut_tail_call_of(make)("fp.convert", mode.value, (x,), kind)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #462 (line in Coconut source)


if TYPE_CHECKING:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def _conversion(mode: str, kind: Kind, x: T.Any) -> T.Any:  #466 (line in Coconut source)
        """What a number is as one of another kind."""  #466 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, KFloat, 'KFloat', 0)  # type: _coconut_matched_fields  #469 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, KDouble, 'KDouble', 0)  # type: _coconut_matched_fields  #469 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #476 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(KFloat, _coconut.typing.cast(KFloat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #469 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(KDouble, _coconut.typing.cast(KDouble, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #469 (line in Coconut source)
        if (_coconut.is_instance(kind, _coconut_case_instance_0) or  #469 (line in Coconut source)
            _coconut.is_instance(kind, _coconut_case_instance_1)):  #471 (line in Coconut source)
            _coconut_case_kind_0 = kind  #470 (line in Coconut source)
            return (x if (_coconut.isinstance)(x, float) and (x == 0 or not _finite(x))  #470 (line in Coconut source)
                else rounded(_coconut_case_kind_0, mode, Fraction(x)) if x  #471 (line in Coconut source)
                else 0.0)  #472 (line in Coconut source)
        _coconut_case_x_0 = x  #474 (line in Coconut source)
        if not (_coconut.isinstance)(_coconut_case_x_0, float):  #474 (line in Coconut source)
            return _coconut_case_x_0  #474 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #475 (line in Coconut source)
        if not _finite(_coconut_case_x_1):  #475 (line in Coconut source)
            return 0  #475 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(KReal, _coconut.typing.cast(KReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #476 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_2):  #476 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #476 (line in Coconut source)
            return Fraction(_coconut_case_x_2)  #476 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #477 (line in Coconut source)
        return int(_integral(mode, _coconut_case_x_3))  #477 (line in Coconut source)


# Numbers as their bits:


else:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    @_coconut_match_params('0 mode, kind, x', {"mode": 'str', "kind": 'Kind', "x": 'T.Any', "return": 'T.Any'})  #466 (line in Coconut source)
    def _conversion(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #466 (line in Coconut source)
        """What a number is as one of another kind."""  #466 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #466 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #466 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #466 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #466 (line in Coconut source)
        if not _coconut_match_check_0:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #469 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("mode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #469 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("mode")  #469 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #469 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #469 (line in Coconut source)
                _coconut_match_set_name_mode = _coconut_match_temp_0  #469 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_1  #469 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #469 (line in Coconut source)
                if not _coconut_match_kwargs:  #469 (line in Coconut source)
                    _coconut_match_check_0 = True  #469 (line in Coconut source)
            if _coconut_match_check_0:  #469 (line in Coconut source)
                _coconut_match_check_0 = False  #469 (line in Coconut source)
                if not _coconut_match_check_0:  #469 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, KFloat if TYPE_CHECKING or _coconut_type(KFloat) is _coconut_type else _coconut_checkable(KFloat)):  #469 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, KFloat, 'KFloat', 0)  # type: _coconut_matched_fields  #469 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #469 (line in Coconut source)
                            _coconut_match_check_0 = True  #469 (line in Coconut source)

                if not _coconut_match_check_0:  #469 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_1  #469 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, KDouble if TYPE_CHECKING or _coconut_type(KDouble) is _coconut_type else _coconut_checkable(KDouble)):  #469 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, KDouble, 'KDouble', 0)  # type: _coconut_matched_fields  #469 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #469 (line in Coconut source)
                            _coconut_match_check_0 = True  #469 (line in Coconut source)

            if _coconut_match_check_0:  #469 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #469 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #469 (line in Coconut source)
                x = _coconut_match_set_name_x  #469 (line in Coconut source)

                if (_coconut.isinstance)(x, float) and (x == 0 or not _finite(x)):  #470 (line in Coconut source)
                    return x  #470 (line in Coconut source)
                if x:  #471 (line in Coconut source)
                    return _coconut_tail_call_of(rounded)(kind, mode, Fraction(x))  #471 (line in Coconut source)
                return 0.0  #471 (line in Coconut source)

        if not _coconut_match_check_0:  #474 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #474 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #474 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #474 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #474 (line in Coconut source)
                if not _coconut_match_kwargs:  #474 (line in Coconut source)
                    _coconut_match_check_0 = True  #474 (line in Coconut source)
            if _coconut_match_check_0:  #474 (line in Coconut source)
                x = _coconut_match_set_name_x  #474 (line in Coconut source)
                if not (_coconut.isinstance)(x, float):  #474 (line in Coconut source)

                    return x  #474 (line in Coconut source)
                else:  #474 (line in Coconut source)
                    _coconut_match_check_0 = False  #474 (line in Coconut source)

        if not _coconut_match_check_0:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #475 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #475 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #475 (line in Coconut source)
                if not _coconut_match_kwargs:  #475 (line in Coconut source)
                    _coconut_match_check_0 = True  #475 (line in Coconut source)
            if _coconut_match_check_0:  #475 (line in Coconut source)
                x = _coconut_match_set_name_x  #475 (line in Coconut source)
                if not _finite(x):  #475 (line in Coconut source)

                    return 0  #475 (line in Coconut source)
                else:  #475 (line in Coconut source)
                    _coconut_match_check_0 = False  #475 (line in Coconut source)

        if not _coconut_match_check_0:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #476 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #476 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, KReal if TYPE_CHECKING or _coconut_type(KReal) is _coconut_type else _coconut_checkable(KReal)):  #476 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #476 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #476 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_0 = True  #476 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #476 (line in Coconut source)
                        _coconut_match_check_0 = None  #476 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, KReal, 'KReal', 0, ())  #476 (line in Coconut source)
            if _coconut_match_check_0:  #476 (line in Coconut source)
                x = _coconut_match_set_name_x  #476 (line in Coconut source)

                return _coconut_tail_call_of(Fraction)(x)  #476 (line in Coconut source)

        if not _coconut_match_check_0:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #477 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("mode" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                _coconut_match_set_name_mode = _coconut_match_args[0]  #477 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #477 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_0 = True  #477 (line in Coconut source)
            if _coconut_match_check_0:  #477 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #477 (line in Coconut source)
                x = _coconut_match_set_name_x  #477 (line in Coconut source)

                return int(_integral(mode, x))  #477 (line in Coconut source)






        if not _coconut_match_check_0:  #466 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _conversion', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #466 (line in Coconut source)




@_coconut_tco  #483 (line in Coconut source)
def _to_bits(size: int, kind: Kind, x: SBV[T.Any]) -> SBV[T.Any]:  #483 (line in Coconut source)
    return _coconut_tail_call_of(make)("fp.toBits", None, (lifted(kind, x),), KBounded(False, size))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_bits)  #483 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def sFloatAsSWord32(x: SFloat) -> SWord32:  #487 (line in Coconut source)
    """
    sFloatAsSWord32 :: SFloat -> SWord32
    -- a number's bits. For a NaN, that could be any of several
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_to_bits)(32, KFloat(), x)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sFloatAsSWord32)  #487 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def sDoubleAsSWord64(x: SDouble) -> SWord64:  #495 (line in Coconut source)
    """
    sDoubleAsSWord64 :: SDouble -> SWord64
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(_to_bits)(64, KDouble(), x)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sDoubleAsSWord64)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def sWord32AsSFloat(x: SWord32) -> SFloat:  #502 (line in Coconut source)
    """
    sWord32AsSFloat :: SWord32 -> SFloat
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(make)("fp.fromBits", None, (x,), KFloat())  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord32AsSFloat)  #502 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def sWord64AsSDouble(x: SWord64) -> SDouble:  #509 (line in Coconut source)
    """
    sWord64AsSDouble :: SWord64 -> SDouble
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(make)("fp.fromBits", None, (x,), KDouble())  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord64AsSDouble)  #509 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def _comparable(x: SBV[T.Any], bits: SBV[T.Any], top: int) -> SBV[T.Any]:  #516 (line in Coconut source)
    return _coconut_tail_call_of(ite)(  #517 (line in Coconut source)
        fpIsNegativeZero(x),  #518 (line in Coconut source)
        literalOf(bits.kind, top),  #519 (line in Coconut source)
        ite((bits & top) == 0, bits ^ top, ~bits))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparable)  #516 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _from_comparable(x: SBV[T.Any], top: int) -> SBV[T.Any]:  #524 (line in Coconut source)
    return _coconut_tail_call_of(ite)((x & top) == 0, ~x, x ^ top)  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_comparable)  #524 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def sFloatAsComparableSWord32(x: SFloat) -> SWord32:  #528 (line in Coconut source)
    """
    sFloatAsComparableSWord32 :: SFloat -> SWord32
    -- words that are in the same order as the numbers, if none is NaN
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(_comparable)(x, sFloatAsSWord32(x), 2**31)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sFloatAsComparableSWord32)  #528 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def sDoubleAsComparableSWord64(x: SDouble) -> SWord64:  #536 (line in Coconut source)
    """
    sDoubleAsComparableSWord64 :: SDouble -> SWord64
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(_comparable)(x, sDoubleAsSWord64(x), 2**63)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sDoubleAsComparableSWord64)  #536 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def sComparableSWord32AsSFloat(x: SWord32) -> SFloat:  #543 (line in Coconut source)
    """
    sComparableSWord32AsSFloat :: SWord32 -> SFloat
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(sWord32AsSFloat)(_from_comparable(x, 2**31))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sComparableSWord32AsSFloat)  #543 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def sComparableSWord64AsSDouble(x: SWord64) -> SDouble:  #550 (line in Coconut source)
    """
    sComparableSWord64AsSDouble :: SWord64 -> SDouble
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(sWord64AsSDouble)(_from_comparable(x, 2**63))  #554 (line in Coconut source)


#: nan :: Floating a => a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sComparableSWord64AsSDouble)  #550 (line in Coconut source)


nan: SDouble = literal(_math.nan)  #558 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #558 (line in Coconut source)

#: infinity :: Floating a => a
infinity: SDouble = literal(_math.inf)  #561 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #561 (line in Coconut source)


__all__ = [  #564 (line in Coconut source)
    "fpAbs",  #565 (line in Coconut source)
    "fpAdd",  #566 (line in Coconut source)
    "fpDiv",  #567 (line in Coconut source)
    "fpFMA",  #568 (line in Coconut source)
    "fpIsEqualObject",  #569 (line in Coconut source)
    "fpIsInfinite",  #570 (line in Coconut source)
    "fpIsNaN",  #571 (line in Coconut source)
    "fpIsNegative",  #572 (line in Coconut source)
    "fpIsNegativeZero",  #573 (line in Coconut source)
    "fpIsNormal",  #574 (line in Coconut source)
    "fpIsPoint",  #575 (line in Coconut source)
    "fpIsPositive",  #576 (line in Coconut source)
    "fpIsPositiveZero",  #577 (line in Coconut source)
    "fpIsSubnormal",  #578 (line in Coconut source)
    "fpIsZero",  #579 (line in Coconut source)
    "fpMax",  #580 (line in Coconut source)
    "fpMin",  #581 (line in Coconut source)
    "fpMul",  #582 (line in Coconut source)
    "fpNeg",  #583 (line in Coconut source)
    "fpRem",  #584 (line in Coconut source)
    "fpRoundToIntegral",  #585 (line in Coconut source)
    "fpSqrt",  #586 (line in Coconut source)
    "fpSub",  #587 (line in Coconut source)
    "fromSDouble",  #588 (line in Coconut source)
    "fromSFloat",  #589 (line in Coconut source)
    "infinity",  #590 (line in Coconut source)
    "nan",  #591 (line in Coconut source)
    "rounded",  #592 (line in Coconut source)
    "RoundingMode",  #593 (line in Coconut source)
    "sComparableSWord32AsSFloat",  #594 (line in Coconut source)
    "sComparableSWord64AsSDouble",  #595 (line in Coconut source)
    "sDoubleAsComparableSWord64",  #596 (line in Coconut source)
    "sDoubleAsSWord64",  #597 (line in Coconut source)
    "sFloatAsComparableSWord32",  #598 (line in Coconut source)
    "sFloatAsSWord32",  #599 (line in Coconut source)
    "sRNA",  #600 (line in Coconut source)
    "sRNE",  #601 (line in Coconut source)
    "sRTN",  #602 (line in Coconut source)
    "sRTP",  #603 (line in Coconut source)
    "sRTZ",  #604 (line in Coconut source)
    "sWord32AsSFloat",  #605 (line in Coconut source)
    "sWord64AsSDouble",  #606 (line in Coconut source)
    "toSDouble",  #607 (line in Coconut source)
    "toSFloat"]  #608 (line in Coconut source)
