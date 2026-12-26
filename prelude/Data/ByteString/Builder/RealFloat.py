#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1917b97e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/ByteString/Builder/RealFloat.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ByteString.Builder.RealFloat: floating point numbers as decimal text.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import struct as _struct  #5 (line in Coconut source)

from prelude.Numeric import showEFloat  #7 (line in Coconut source)
from prelude.Numeric import showFFloat  #7 (line in Coconut source)
from prelude.Numeric import showGFloat  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #10 (line in Coconut source)


class FloatFormat(_coconut.NamedTuple("FloatFormat", [("digits", '_coconut.typing.Callable[[float], str]')])):  #13 (line in Coconut source)
    """
    data FloatFormat
    -- how to write a number: standard(n), standardDefaultPrecision,
    --  scientific, or generic
    """  #18 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('digits',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        digits: _coconut.typing.Callable[[float], str]  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (digits,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    def __repr__(self) -> str:  #19 (line in Coconut source)
        return "<FloatFormat>"  #19 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('digits',))  #19 (line in Coconut source)

def standard(n: int) -> FloatFormat:  #22 (line in Coconut source)
    """
    standard :: Int -> FloatFormat
    -- without an exponent, and with n digits after the decimal point
    """  #26 (line in Coconut source)
    return FloatFormat(lambda x: showFFloat(Just(n), x)(""))  #27 (line in Coconut source)


#: standardDefaultPrecision :: FloatFormat
#: -- without an exponent, and with as many digits as needed
if not TYPE_CHECKING: _coconut_lazy_annotate_def(standard)  #22 (line in Coconut source)


standardDefaultPrecision: FloatFormat = FloatFormat(lambda x: showFFloat(nothing, x)(""))  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)

#: scientific :: FloatFormat
#: -- with an exponent
scientific: FloatFormat = FloatFormat(lambda x: showEFloat(nothing, x)(""))  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

#: generic :: FloatFormat
#: -- as show writes it: with an exponent unless 0.1 <= |x| < 10^7
generic: FloatFormat = FloatFormat(lambda x: showGFloat(nothing, x)(""))  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def formatDouble(fmt: FloatFormat, x: float) -> Builder:  #43 (line in Coconut source)
    """
    formatDouble :: FloatFormat -> Double -> Builder
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(Builder)(fmt.digits(x).encode("ascii"))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatDouble)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def formatFloat(fmt: FloatFormat, x: float) -> Builder:  #50 (line in Coconut source)
    """
    formatFloat :: FloatFormat -> Float -> Builder
    -- formatDouble, with only the digits that a single-precision number has
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(formatDouble)(fmt, _shortest_single(x))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatFloat)  #50 (line in Coconut source)


def _to_single(x: float) -> float:  #58 (line in Coconut source)
    return _struct.unpack("f", _struct.pack("f", x))[0]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_single)  #58 (line in Coconut source)


def _shortest_single(x: float) -> float:  #61 (line in Coconut source)
    """The double with the fewest digits that rounds to the same single as x."""  #62 (line in Coconut source)
    _coconut_where_candidates_0 = (float(f"{x:.{precision}g}") for precision in range(1, 10))  #64 (line in Coconut source)


    return next((y for y in _coconut_where_candidates_0 if _to_single(y) == _to_single(x)), x)  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortest_single)  #61 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def doubleDec(x: float) -> Builder:  #67 (line in Coconut source)
    """
    doubleDec :: Double -> Builder
    -- as show writes it
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(Builder)(show(float(x)).encode("ascii"))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleDec)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def floatDec(x: float) -> Builder:  #75 (line in Coconut source)
    """
    floatDec :: Float -> Builder
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(doubleDec)(_shortest_single(x))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatDec)  #75 (line in Coconut source)


__all__ = [  #82 (line in Coconut source)
    "FloatFormat",  #83 (line in Coconut source)
    "standard",  #84 (line in Coconut source)
    "standardDefaultPrecision",  #85 (line in Coconut source)
    "scientific",  #86 (line in Coconut source)
    "generic",  #87 (line in Coconut source)
    "formatFloat",  #88 (line in Coconut source)
    "formatDouble",  #89 (line in Coconut source)
    "floatDec",  #90 (line in Coconut source)
    "doubleDec"]  #91 (line in Coconut source)
