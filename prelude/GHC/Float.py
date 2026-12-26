#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x925aac42

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/GHC/Float.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
GHC.Float: conversions between floating-point numbers and their bits, and
functions that are accurate near 0.

Python has only Doubles, so a Float here is a Double that's been rounded to
single precision (with double2Float).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import struct as _struct  #9 (line in Coconut source)

from prelude.Data.Word import Word32  #11 (line in Coconut source)
from prelude.Data.Word import Word64  #11 (line in Coconut source)
from prelude.Numeric import floatToDigits  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Numeric import showFloat  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Numeric import fromRat  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Numeric import log1p  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Numeric import expm1  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Numeric import log1pexp  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Numeric import log1mexp  # NOQA (re-exported)  #12 (line in Coconut source)


def double2Float(x: float) -> float:  #23 (line in Coconut source)
    """
    double2Float :: Double -> Float
    -- x rounded to single precision (Infinity if it's too big)
    """  #27 (line in Coconut source)
    return _struct.unpack("f", packed)[0] if (packed := safe_call(_struct.pack, "f", x).result_or(None)) is not None else (  #28 (line in Coconut source)
        float("inf") if x > 0 else float("-inf"))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double2Float)  #23 (line in Coconut source)


def float2Double(x: float) -> float:  #33 (line in Coconut source)
    """
    float2Double :: Float -> Double
    """  #36 (line in Coconut source)
    return x  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(float2Double)  #33 (line in Coconut source)


def int2Double(n: int) -> float:  #40 (line in Coconut source)
    """
    int2Double :: Int -> Double
    """  #43 (line in Coconut source)
    return float(n)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(int2Double)  #40 (line in Coconut source)


def double2Int(x: float) -> int:  #47 (line in Coconut source)
    """
    double2Int :: Double -> Int
    -- truncates
    """  #51 (line in Coconut source)
    return int(x)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double2Int)  #47 (line in Coconut source)


def castWord64ToDouble(w: int) -> float:  #55 (line in Coconut source)
    """
    castWord64ToDouble :: Word64 -> Double
    -- the Double with the bits of w
    """  #59 (line in Coconut source)
    return _struct.unpack("<d", _struct.pack("<Q", int(w)))[0]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castWord64ToDouble)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def castDoubleToWord64(x: float) -> Word64:  #63 (line in Coconut source)
    """
    castDoubleToWord64 :: Double -> Word64
    -- the bits of x
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(Word64)(_struct.unpack("<Q", _struct.pack("<d", x))[0])  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castDoubleToWord64)  #63 (line in Coconut source)


def castWord32ToFloat(w: int) -> float:  #71 (line in Coconut source)
    """
    castWord32ToFloat :: Word32 -> Float
    """  #74 (line in Coconut source)
    return _struct.unpack("<f", _struct.pack("<I", int(w)))[0]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castWord32ToFloat)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def castFloatToWord32(x: float) -> Word32:  #78 (line in Coconut source)
    """
    castFloatToWord32 :: Float -> Word32
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(Word32)(_struct.unpack("<I", _struct.pack("<f", x))[0])  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castFloatToWord32)  #78 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "double2Float",  #86 (line in Coconut source)
    "float2Double",  #87 (line in Coconut source)
    "int2Double",  #88 (line in Coconut source)
    "double2Int",  #89 (line in Coconut source)
    "castWord64ToDouble",  #90 (line in Coconut source)
    "castDoubleToWord64",  #91 (line in Coconut source)
    "castWord32ToFloat",  #92 (line in Coconut source)
    "castFloatToWord32",  #93 (line in Coconut source)
    "floatToDigits",  #94 (line in Coconut source)
    "showFloat",  #95 (line in Coconut source)
    "fromRat",  #96 (line in Coconut source)
    "log1p",  #97 (line in Coconut source)
    "expm1",  #98 (line in Coconut source)
    "log1pexp",  #99 (line in Coconut source)
    "log1mexp"]  #100 (line in Coconut source)
