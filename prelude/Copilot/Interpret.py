#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x142bfbbc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Copilot/Interpret.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Interpret: what a specification does, without compiling it
(the copilot-interpreter package).

Its numbers are those of C: whole ones wrap around, and dividing a number with
a fraction by 0 gives an infinity. Only what C would work out is worked out
here, so mux(y == 0, 0, div(x, y)) is fine (Haskell's interpreter stops there).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import math as _math  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from itertools import islice as _islice  #12 (line in Coconut source)

from prelude.base import num as _num  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Copilot import Core as _C  #16 (line in Coconut source)
from prelude.Copilot.Core import arrayUpdate  #17 (line in Coconut source)
from prelude.Copilot.Core import CopilotError  #17 (line in Coconut source)
from prelude.Copilot.Core import Float  #17 (line in Coconut source)
from prelude.Copilot.Core import showWithType  #17 (line in Coconut source)
from prelude.Copilot.Core import Spec  #17 (line in Coconut source)
from prelude.Copilot.Core import updateField  #17 (line in Coconut source)


class InterpException(CopilotError):  #22 (line in Coconut source)
    """data InterpException -- what can go wrong while interpreting"""  #23 (line in Coconut source)
    about = ""  #24 (line in Coconut source)

    def __init__(self, *args: T.Any):  #26 (line in Coconut source)
        super().__init__(f"Copilot error: {self.about.format(*args)}")  #27 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #27 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)

class ArrayIdxOutofBounds(InterpException):  #30 (line in Coconut source)
    about = (  #31 (line in Coconut source)
        "you gave an index of {} where the size of the array is {}; the size must be strictly "  #32 (line in Coconut source)
        + "greater than the index.")  #33 (line in Coconut source)


class DivideByZero(InterpException):  #37 (line in Coconut source)
    about = "divide by zero."  #38 (line in Coconut source)


class NotEnoughValues(InterpException):  #41 (line in Coconut source)
    about = "on the {1}th iteration, we ran out of values for simulating the external element {0}."  #42 (line in Coconut source)


class NoExtsInterp(InterpException):  #45 (line in Coconut source)
    about = (  #46 (line in Coconut source)
        "there are no values for the external symbol {}, so it can't be interpreted. In your "  #47 (line in Coconut source)
        + "declaration of it, give some: extern(Word8, 'temperature', [18, 19, 20]).")  #48 (line in Coconut source)


# What operators do:


def _floating(func: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #55 (line in Coconut source)
    """A function of numbers that gives what C's does where Python's raises an exception."""  #56 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def found(x: T.Any) -> T.Any:  #58 (line in Coconut source)
        if x != x:  #59 (line in Coconut source)
            return x  #60 (line in Coconut source)
        result = safe_call(func, float(x))  #61 (line in Coconut source)
        return _coconut_tail_call_of(type(x))(result.result if result.error is None else _limit(func, float(x)))  #62 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"T": lambda: T})  #58 (line in Coconut source)


    return found  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floating)  #55 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _limit(func: T.Any, x: float) -> float:  #67 (line in Coconut source)
    if func is _num.log and x == 0:  #68 (line in Coconut source)
        return float("-inf")  #68 (line in Coconut source)
    if func is _num.atanh and abs(x) == 1:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_math.copysign)(_math.inf, x)  #69 (line in Coconut source)
    if func in (_num.exp, _num.cosh) and abs(x) < _math.inf:  #70 (line in Coconut source)
        return _math.inf  #70 (line in Coconut source)
    if func is _num.sinh:  #71 (line in Coconut source)
        return _coconut_tail_call_of(_math.copysign)(_math.inf, x)  #71 (line in Coconut source)
    return _math.nan  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #67 (line in Coconut source)


def _whole(func: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #76 (line in Coconut source)
    # (which is -0.0 for a small negative number)
    return (lambda x: type(x)(_math.copysign(func(x), x)) if _math.isfinite(x) else x)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #76 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _divided(x: T.Any, y: T.Any) -> T.Any:  #82 (line in Coconut source)
    if y != 0:  #83 (line in Coconut source)
        return x / y  #83 (line in Coconut source)
    if x == 0 or x != x:  #84 (line in Coconut source)
        return _coconut_tail_call_of(type(x))(_math.nan)  #84 (line in Coconut source)
    return _coconut_tail_call_of(type(x))(_math.copysign(1, x) * _math.copysign(_math.inf, y))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _power(x: T.Any, y: T.Any) -> T.Any:  #89 (line in Coconut source)
    _coconut_where_found_0 = safe_call(_math.pow, float(x), float(y))  #95 (line in Coconut source)


    return _coconut_tail_call_of(type(x))(  #90 (line in Coconut source)
        _coconut_where_found_0.result if _coconut_where_found_0.error is None  #91 (line in Coconut source)
        else _math.nan if x < 0 and y != _math.floor(y)  #92 (line in Coconut source)
        else _math.copysign(_math.inf, x if y % 2 == 1 else 1))  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power)  #89 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _log_base(base: T.Any, x: T.Any) -> T.Any:  #98 (line in Coconut source)
    _coconut_where_log_0 = _floating(_num.log)  #100 (line in Coconut source)


    return _coconut_tail_call_of(_divided)(_coconut_where_log_0(x), _coconut_where_log_0(base))  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_base)  #98 (line in Coconut source)


def _nonzero(func: T.Any) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def found(x: T.Any, y: T.Any) -> T.Any:  #104 (line in Coconut source)
        if y == 0:  #105 (line in Coconut source)
            raise DivideByZero()  #106 (line in Coconut source)
        return _coconut_tail_call_of(type(x))(func(int(x), int(y)))  #107 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"T": lambda: T})  #104 (line in Coconut source)


    return found  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonzero)  #103 (line in Coconut source)


def _shifted(func: T.Any) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #112 (line in Coconut source)
    return lambda x, n: func(x, min(int(n), 64))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted)  #112 (line in Coconut source)


def _at(xs: T.Any, i: T.Any) -> T.Any:  #116 (line in Coconut source)
    if i >= len(xs):  #117 (line in Coconut source)
        raise ArrayIdxOutofBounds(int(i), len(xs))  #118 (line in Coconut source)
    return xs[int(i)]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #116 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def converted(tp: T.Any, x: T.Any) -> T.Any:  #122 (line in Coconut source)
    """A whole number as one of another type, as C's casts do it."""  #123 (line in Coconut source)
    _coconut_where_size_0 = abs(int(x))  #133 (line in Coconut source)
    _coconut_where_extra_0 = _coconut_where_size_0.bit_length() - 40  #134 (line in Coconut source)


    if tp is not Float or _coconut_where_extra_0 <= 0:  #125 (line in Coconut source)
        return _coconut_tail_call_of(tp)(x)  #125 (line in Coconut source)
    # (rounding only once: the bits that aren't there any more only say which way)
    return _coconut_tail_call_of(Float)(  #127 (line in Coconut source)
            _math.ldexp(  #128 (line in Coconut source)
                (-1 if x < 0 else 1) * (_coconut_where_size_0 >> _coconut_where_extra_0 | bool(_coconut_where_size_0 % (1 << _coconut_where_extra_0))), _coconut_where_extra_0))  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(converted)  #122 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _sign(x: T.Any) -> T.Any:  #137 (line in Coconut source)
    """-1, 0, or 1, or for -0.0 and NaN what they are, as in C."""  #138 (line in Coconut source)
    if x > 0:  #139 (line in Coconut source)
        return _coconut_tail_call_of(type(x))(1)  #139 (line in Coconut source)
    if x < 0:  #139 (line in Coconut source)
        return _coconut_tail_call_of(type(x))(-1)  #139 (line in Coconut source)
    return x  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #137 (line in Coconut source)


_OP1: T.Dict[T.Any, T.Any] = {  #142 (line in Coconut source)
    _C.Not: (_coconut.operator.not_),  #143 (line in Coconut source)
    _C.Abs: abs,  #144 (line in Coconut source)
    _C.Sign: _sign,  #145 (line in Coconut source)
    _C.Recip: (lambda x: _divided(type(x)(1), x)),  #146 (line in Coconut source)
    _C.Exp: _floating(_num.exp),  #147 (line in Coconut source)
    _C.Sqrt: _floating(_num.sqrt),  #148 (line in Coconut source)
    _C.Log: _floating(_num.log),  #149 (line in Coconut source)
    _C.Sin: _floating(_num.sin),  #150 (line in Coconut source)
    _C.Tan: _floating(_num.tan),  #151 (line in Coconut source)
    _C.Cos: _floating(_num.cos),  #152 (line in Coconut source)
    _C.Asin: _floating(_num.asin),  #153 (line in Coconut source)
    _C.Atan: _floating(_num.atan),  #154 (line in Coconut source)
    _C.Acos: _floating(_num.acos),  #155 (line in Coconut source)
    _C.Sinh: _floating(_num.sinh),  #156 (line in Coconut source)
    _C.Tanh: _floating(_num.tanh),  #157 (line in Coconut source)
    _C.Cosh: _floating(_num.cosh),  #158 (line in Coconut source)
    _C.Asinh: _floating(_num.asinh),  #159 (line in Coconut source)
    _C.Atanh: _floating(_num.atanh),  #160 (line in Coconut source)
    _C.Acosh: _floating(_num.acosh),  #161 (line in Coconut source)
    _C.Ceiling: _whole(_math.ceil),  #162 (line in Coconut source)
    _C.Floor: _whole(_math.floor),  #163 (line in Coconut source)
    _C.BwNot: (_coconut.operator.inv)}  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)

_OP2: T.Dict[T.Any, T.Any] = {  #167 (line in Coconut source)
    _C.Add: (_coconut.operator.add),  #168 (line in Coconut source)
    _C.Sub: (_coconut_minus),  #169 (line in Coconut source)
    _C.Mul: (_coconut.operator.mul),  #170 (line in Coconut source)
    _C.Mod: _nonzero((_coconut.operator.mod)),  #171 (line in Coconut source)
    _C.Div: _nonzero(_num.quot),  #172 (line in Coconut source)
    _C.Fdiv: _divided,  #173 (line in Coconut source)
    _C.Pow: _power,  #174 (line in Coconut source)
    _C.Logb: _log_base,  #175 (line in Coconut source)
    _C.Atan2: (lambda y, x: type(y)(_math.atan2(y, x))),  #176 (line in Coconut source)
    _C.Eq: (_coconut.operator.eq),  #177 (line in Coconut source)
    _C.Ne: (_coconut.operator.ne),  #178 (line in Coconut source)
    _C.Le: (_coconut.operator.le),  #179 (line in Coconut source)
    _C.Ge: (_coconut.operator.ge),  #180 (line in Coconut source)
    _C.Lt: (_coconut.operator.lt),  #181 (line in Coconut source)
    _C.Gt: (_coconut.operator.gt),  #182 (line in Coconut source)
    _C.BwAnd: (_coconut.operator.and_),  #183 (line in Coconut source)
    _C.BwOr: (_coconut.operator.or_),  #184 (line in Coconut source)
    _C.BwXor: (_coconut.operator.xor),  #185 (line in Coconut source)
    _C.BwShiftL: _shifted((_coconut.operator.lshift)),  #186 (line in Coconut source)
    _C.BwShiftR: _shifted((_coconut.operator.rshift)),  #187 (line in Coconut source)
    _C.Index: _at}  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


# Each expression becomes a function from a step, and the local streams' values then:


if TYPE_CHECKING:  #195 (line in Coconut source)
    _Evaluator = _coconut.TypeAliasType("_Evaluator", '_coconut.typing.Callable[[int, T.Mapping[str, T.Any]], T.Any]')  # type: _coconut.typing.TypeAlias  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    _Evaluator = _coconut_type_alias('_Evaluator', '_coconut.typing.Callable[[int, T.Mapping[str, T.Any]], T.Any]', _coconut.globals())  #195 (line in Coconut source)

if TYPE_CHECKING:  #196 (line in Coconut source)
    _Buffers = _coconut.TypeAliasType("_Buffers", 'T.Mapping[int, T.List[T.Any]]')  # type: _coconut.typing.TypeAlias  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    _Buffers = _coconut_type_alias('_Buffers', 'T.Mapping[int, T.List[T.Any]]', _coconut.globals())  #196 (line in Coconut source)



if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def _evaluator(steps: int, buffers: _Buffers, expr: _C.Expr) -> _Evaluator:  #199 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _C.Const, '_C.Const', 2)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _C.Drop, '_C.Drop', 3)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _C.Local, '_C.Local', 5)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _C.Var, '_C.Var', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _C.ExternVar, '_C.ExternVar', 3)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _C.Op1, '_C.Op1', 2)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _C.Mux, '_C.Mux', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _C.UpdateArray, '_C.UpdateArray', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _C.Label, '_C.Label', 3)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Const):  #201 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(_C.Const)(expr))[1]  #201 (line in Coconut source)
            return lambda _k, _names: value  #201 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Drop):  #202 (line in Coconut source)
            amount = _coconut.data_fields_tuple(_coconut.fields_of(_C.Drop)(expr))[1]  #202 (line in Coconut source)
            number = _coconut.data_fields_tuple(_coconut.fields_of(_C.Drop)(expr))[2]  #202 (line in Coconut source)
            _coconut_where_buffer_0 = buffers[number]  #205 (line in Coconut source)
            return (lambda k, _names: _coconut_where_buffer_0[k + amount])  #203 (line in Coconut source)

        if _coconut.isinstance(expr, _C.Local):  #206 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[2]  #206 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[3]  #206 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[4]  #206 (line in Coconut source)
            _coconut_where_bound_0 = _evaluator(steps, buffers, _coconut_case_a_0)  #209 (line in Coconut source)
            _coconut_where_body_0 = _evaluator(steps, buffers, _coconut_case_b_0)  #210 (line in Coconut source)
            return (lambda k, names: _coconut_where_body_0(k, {**names, _coconut_case_name_0: _coconut_where_bound_0(k, names)}))  #207 (line in Coconut source)

        if _coconut.isinstance(expr, _C.Var):  #211 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Var)(expr))[1]  #211 (line in Coconut source)
            return lambda _k, names: names[_coconut_case_name_1]  #211 (line in Coconut source)
        if _coconut.isinstance(expr, _C.ExternVar):  #212 (line in Coconut source)
            tp = _coconut.data_fields_tuple(_coconut.fields_of(_C.ExternVar)(expr))[0]  #212 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.ExternVar)(expr))[1]  #212 (line in Coconut source)
            samples = _coconut.data_fields_tuple(_coconut.fields_of(_C.ExternVar)(expr))[2]  #212 (line in Coconut source)
            _coconut_where_values_0 = None if samples is None else tuple(_islice(samples, steps))  #213 (line in Coconut source)
            return _sampled(tp, _coconut_case_name_2, _coconut_where_values_0)  #212 (line in Coconut source)

        if _coconut.isinstance(expr, _C.Op1):  #214 (line in Coconut source)
            _coconut_case_op_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op1)(expr))[0]  #214 (line in Coconut source)
            _coconut_case_a_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op1)(expr))[1]  #214 (line in Coconut source)
            _coconut_where_x_0 = _evaluator(steps, buffers, _coconut_case_a_1)  #215 (line in Coconut source)
            _coconut_where_func_0 = _function1(_coconut_case_op_0)  #216 (line in Coconut source)
            return lambda k, names: _coconut_where_func_0(_coconut_where_x_0(k, names))  #214 (line in Coconut source)

        if _coconut.isinstance(expr, _C.Op2):  #217 (line in Coconut source)
            _coconut_case_op_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[0]  #217 (line in Coconut source)
            _coconut_case_a_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[1]  #217 (line in Coconut source)
            _coconut_case_b_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[2]  #217 (line in Coconut source)
            return _lazily(  #217 (line in Coconut source)
                _coconut_case_op_1, _evaluator(steps, buffers, _coconut_case_a_2), _evaluator(steps, buffers, _coconut_case_b_1))  #218 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op3) and _coconut.bool():  #220 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[0]  #220 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _C.Mux)  #220 (line in Coconut source)
            _coconut_case_a_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[1]  #220 (line in Coconut source)
            _coconut_case_b_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[2]  #220 (line in Coconut source)
            _coconut_case_c_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[3]  #220 (line in Coconut source)
            _coconut_where_test_0 = _evaluator(steps, buffers, _coconut_case_a_3)  #223 (line in Coconut source)
            _coconut_where_x_1 = _evaluator(steps, buffers, _coconut_case_b_2)  #224 (line in Coconut source)
            _coconut_where_y_0 = _evaluator(steps, buffers, _coconut_case_c_0)  #225 (line in Coconut source)
            return (lambda k, names: (_coconut_where_x_1 if _coconut_where_test_0(k, names) else _coconut_where_y_0)(k, names))  #221 (line in Coconut source)

        if _coconut.isinstance(expr, _C.Op3) and _coconut.bool():  #226 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[0]  #226 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _C.UpdateArray)  #226 (line in Coconut source)
            _coconut_case_a_4 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[1]  #226 (line in Coconut source)
            _coconut_case_b_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[2]  #226 (line in Coconut source)
            _coconut_case_c_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[3]  #226 (line in Coconut source)
            _coconut_where_xs_0 = _evaluator(steps, buffers, _coconut_case_a_4)  #229 (line in Coconut source)
            _coconut_where_i_0 = _evaluator(steps, buffers, _coconut_case_b_3)  #230 (line in Coconut source)
            _coconut_where_x_2 = _evaluator(steps, buffers, _coconut_case_c_1)  #231 (line in Coconut source)
            return (lambda k, names: _updated(_coconut_where_xs_0(k, names), _coconut_where_i_0(k, names), _coconut_where_x_2(k, names)))  #227 (line in Coconut source)

        if _coconut.isinstance(expr, _C.Label):  #232 (line in Coconut source)
            _coconut_case_a_5 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Label)(expr))[2]  #232 (line in Coconut source)
            return _evaluator(steps, buffers, _coconut_case_a_5)  #232 (line in Coconut source)
        return _C.impossible("_evaluator", "copilot-interpreter")  #233 (line in Coconut source)


else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('3 steps, buffers, expr', {"steps": 'int', "buffers": '_Buffers', "expr": '_C.Expr', "return": '_Evaluator'})  #199 (line in Coconut source)
    def _evaluator(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        if not TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #199 (line in Coconut source)
        if not _coconut_match_check_0:  #201 (line in Coconut source)
            if _coconut_match_args_len == 3:  #201 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #201 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_1, _C.Const):  #201 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, _C.Const, '_C.Const', 2)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_2[1]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_0 = True  #201 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #201 (line in Coconut source)
                        _coconut_match_check_0 = None  #201 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, _C.Const, '_C.Const', 2, ())  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)
                value = _coconut_match_set_name_value  #201 (line in Coconut source)

                return lambda _k, _names: value  #201 (line in Coconut source)

        if not _coconut_match_check_0:  #202 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("buffers" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                _coconut_match_set_name_buffers = _coconut_match_args[1]  #202 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #202 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_3, _C.Drop):  #202 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, _C.Drop, '_C.Drop', 3)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_amount = _coconut_match_temp_4[1]  #202 (line in Coconut source)
                        _coconut_match_set_name_number = _coconut_match_temp_4[2]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_0 = True  #202 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #202 (line in Coconut source)
                        _coconut_match_check_0 = None  #202 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, _C.Drop, '_C.Drop', 3, ())  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)
                buffers = _coconut_match_set_name_buffers  #202 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #202 (line in Coconut source)
                number = _coconut_match_set_name_number  #202 (line in Coconut source)

                _coconut_where_buffer_0 = buffers[number]  #205 (line in Coconut source)
                return (lambda k, _names: _coconut_where_buffer_0[k + amount])  #203 (line in Coconut source)


        if not _coconut_match_check_0:  #206 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("steps" not in _coconut_match_kwargs) and ("buffers" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_args[0]  #206 (line in Coconut source)
                _coconut_match_set_name_buffers = _coconut_match_args[1]  #206 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #206 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_5, _C.Local):  #206 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, _C.Local, '_C.Local', 5)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[2]  #206 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_6[3]  #206 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_6[4]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_0 = True  #206 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #206 (line in Coconut source)
                        _coconut_match_check_0 = None  #206 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, _C.Local, '_C.Local', 5, ())  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #206 (line in Coconut source)
                buffers = _coconut_match_set_name_buffers  #206 (line in Coconut source)
                name = _coconut_match_set_name_name  #206 (line in Coconut source)
                a = _coconut_match_set_name_a  #206 (line in Coconut source)
                b = _coconut_match_set_name_b  #206 (line in Coconut source)

                _coconut_where_bound_0 = _evaluator(steps, buffers, a)  #209 (line in Coconut source)
                _coconut_where_body_0 = _evaluator(steps, buffers, b)  #210 (line in Coconut source)
                return (lambda k, names: _coconut_where_body_0(k, {**names, name: _coconut_where_bound_0(k, names)}))  #207 (line in Coconut source)


        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if _coconut_match_args_len == 3:  #211 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #211 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_7, _C.Var):  #211 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, _C.Var, '_C.Var', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[1]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #211 (line in Coconut source)
                        _coconut_match_check_0 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, _C.Var, '_C.Var', 2, ())  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                name = _coconut_match_set_name_name  #211 (line in Coconut source)

                return lambda _k, names: names[name]  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("steps" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #212 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_9, _C.ExternVar):  #212 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, _C.ExternVar, '_C.ExternVar', 3)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_10[0]  #212 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[1]  #212 (line in Coconut source)
                        _coconut_match_set_name_samples = _coconut_match_temp_10[2]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_0 = True  #212 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #212 (line in Coconut source)
                        _coconut_match_check_0 = None  #212 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, _C.ExternVar, '_C.ExternVar', 3, ())  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #212 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #212 (line in Coconut source)
                name = _coconut_match_set_name_name  #212 (line in Coconut source)
                samples = _coconut_match_set_name_samples  #212 (line in Coconut source)

                _coconut_where_values_0 = None if samples is None else tuple(_islice(samples, steps))  #213 (line in Coconut source)
                return _coconut_tail_call_of(_sampled)(tp, name, _coconut_where_values_0)  #212 (line in Coconut source)


        if not _coconut_match_check_0:  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("steps" not in _coconut_match_kwargs) and ("buffers" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_set_name_buffers = _coconut_match_args[1]  #214 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #214 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_11, _C.Op1):  #214 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, _C.Op1, '_C.Op1', 2)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_12[0]  #214 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_12[1]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_0 = True  #214 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #214 (line in Coconut source)
                        _coconut_match_check_0 = None  #214 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, _C.Op1, '_C.Op1', 2, ())  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #214 (line in Coconut source)
                buffers = _coconut_match_set_name_buffers  #214 (line in Coconut source)
                op = _coconut_match_set_name_op  #214 (line in Coconut source)
                a = _coconut_match_set_name_a  #214 (line in Coconut source)

                _coconut_where_x_0 = _evaluator(steps, buffers, a)  #215 (line in Coconut source)
                _coconut_where_func_0 = _function1(op)  #216 (line in Coconut source)
                return lambda k, names: _coconut_where_func_0(_coconut_where_x_0(k, names))  #214 (line in Coconut source)


        if not _coconut_match_check_0:  #217 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("steps" not in _coconut_match_kwargs) and ("buffers" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_set_name_buffers = _coconut_match_args[1]  #217 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #217 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_13, _C.Op2):  #217 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #217 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_14[0]  #217 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_14[1]  #217 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_14[2]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_0 = True  #217 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #217 (line in Coconut source)
                        _coconut_match_check_0 = None  #217 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, _C.Op2, '_C.Op2', 3, ())  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #217 (line in Coconut source)
                buffers = _coconut_match_set_name_buffers  #217 (line in Coconut source)
                op = _coconut_match_set_name_op  #217 (line in Coconut source)
                a = _coconut_match_set_name_a  #217 (line in Coconut source)
                b = _coconut_match_set_name_b  #217 (line in Coconut source)

                return _coconut_tail_call_of(_lazily)(  #217 (line in Coconut source)
                    op, _evaluator(steps, buffers, a), _evaluator(steps, buffers, b))  #218 (line in Coconut source)

        if not _coconut_match_check_0:  #220 (line in Coconut source)
            if not TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_isinstance(_coconut_match_args[2], _C.Op3)) if _coconut_match_args_len == 3 else False  #220 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #220 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("steps" not in _coconut_match_kwargs) and ("buffers" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                    _coconut_match_set_name_steps = _coconut_match_args[0]  #220 (line in Coconut source)
                    _coconut_match_set_name_buffers = _coconut_match_args[1]  #220 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2]  #220 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_15, _C.Op3)):  #220 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_15, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #220 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_0[0]  #220 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_0[1]  #220 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_0[2]  #220 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_0[3]  #220 (line in Coconut source)
                            if _coconut_isinstance(_coconut_match_temp_16, _C.Mux):  #220 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, _C.Mux, '_C.Mux', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                                if _coconut_match_temp_17 is not None:  #220 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                                        _coconut_match_check_0 = True  #220 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #220 (line in Coconut source)
                                    _coconut_match_check_0 = None  #220 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_16, _C.Mux, '_C.Mux', 1, ())  #220 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #220 (line in Coconut source)
                            _coconut_match_check_0 = None  #220 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, _C.Op3, '_C.Op3', 4, ())  #220 (line in Coconut source)
                if _coconut_match_check_0:  #220 (line in Coconut source)
                    steps = _coconut_match_set_name_steps  #220 (line in Coconut source)
                    buffers = _coconut_match_set_name_buffers  #220 (line in Coconut source)
                    a = _coconut_match_set_name_a  #220 (line in Coconut source)
                    b = _coconut_match_set_name_b  #220 (line in Coconut source)
                    c = _coconut_match_set_name_c  #220 (line in Coconut source)

                    _coconut_where_test_0 = _evaluator(steps, buffers, a)  #223 (line in Coconut source)
                    _coconut_where_x_1 = _evaluator(steps, buffers, b)  #224 (line in Coconut source)
                    _coconut_where_y_0 = _evaluator(steps, buffers, c)  #225 (line in Coconut source)
                    return (lambda k, names: (_coconut_where_x_1 if _coconut_where_test_0(k, names) else _coconut_where_y_0)(k, names))  #221 (line in Coconut source)


        if not _coconut_match_check_0:  #226 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #226 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("steps" not in _coconut_match_kwargs) and ("buffers" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                    _coconut_match_set_name_steps = _coconut_match_args[0]  #226 (line in Coconut source)
                    _coconut_match_set_name_buffers = _coconut_match_args[1]  #226 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2]  #226 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_18, _C.Op3)):  #226 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, _C.Op3, '_C.Op3', 4) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #226 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #226 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #226 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_19[1]  #226 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_19[2]  #226 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_19[3]  #226 (line in Coconut source)
                            if _coconut_isinstance(_coconut_match_temp_20, _C.UpdateArray):  #226 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, _C.UpdateArray, '_C.UpdateArray', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                                if _coconut_match_temp_21 is not None:  #226 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                                        _coconut_match_check_0 = True  #226 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #226 (line in Coconut source)
                                    _coconut_match_check_0 = None  #226 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_20, _C.UpdateArray, '_C.UpdateArray', 1, ())  #226 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #226 (line in Coconut source)
                            _coconut_match_check_0 = None  #226 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, _C.Op3, '_C.Op3', 4, ())  #226 (line in Coconut source)
                if _coconut_match_check_0:  #226 (line in Coconut source)
                    steps = _coconut_match_set_name_steps  #226 (line in Coconut source)
                    buffers = _coconut_match_set_name_buffers  #226 (line in Coconut source)
                    a = _coconut_match_set_name_a  #226 (line in Coconut source)
                    b = _coconut_match_set_name_b  #226 (line in Coconut source)
                    c = _coconut_match_set_name_c  #226 (line in Coconut source)

                    _coconut_where_xs_0 = _evaluator(steps, buffers, a)  #229 (line in Coconut source)
                    _coconut_where_i_0 = _evaluator(steps, buffers, b)  #230 (line in Coconut source)
                    _coconut_where_x_2 = _evaluator(steps, buffers, c)  #231 (line in Coconut source)
                    return (lambda k, names: _updated(_coconut_where_xs_0(k, names), _coconut_where_i_0(k, names), _coconut_where_x_2(k, names)))  #227 (line in Coconut source)


        if not _coconut_match_check_0:  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("steps" not in _coconut_match_kwargs) and ("buffers" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_set_name_buffers = _coconut_match_args[1]  #232 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #232 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_22, _C.Label):  #232 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, _C.Label, '_C.Label', 3)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_23[2]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_0 = True  #232 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #232 (line in Coconut source)
                        _coconut_match_check_0 = None  #232 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, _C.Label, '_C.Label', 3, ())  #232 (line in Coconut source)
            if _coconut_match_check_0:  #232 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #232 (line in Coconut source)
                buffers = _coconut_match_set_name_buffers  #232 (line in Coconut source)
                a = _coconut_match_set_name_a  #232 (line in Coconut source)

                return _coconut_tail_call_of(_evaluator)(steps, buffers, a)  #232 (line in Coconut source)

        if not _coconut_match_check_0:  #233 (line in Coconut source)
            if _coconut_match_args_len == 3:  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_0 = True  #233 (line in Coconut source)
            if _coconut_match_check_0:  #233 (line in Coconut source)

                return _coconut_tail_call_of(_C.impossible)("_evaluator", "copilot-interpreter")  #233 (line in Coconut source)



        if not _coconut_match_check_0:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _evaluator', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #199 (line in Coconut source)




if TYPE_CHECKING:  #236 (line in Coconut source)
    def _function1(op: _C.AnyOp1) -> _coconut.typing.Callable[[T.Any], T.Any]:  #236 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, _C.Cast, '_C.Cast', 2)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, _C.GetField, '_C.GetField', 3)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        if _coconut.isinstance(op, _C.Cast):  #238 (line in Coconut source)
            tp = _coconut.data_fields_tuple(_coconut.fields_of(_C.Cast)(op))[1]  #238 (line in Coconut source)
            return _coconut_partial(converted, tp)  #238 (line in Coconut source)
        if _coconut.isinstance(op, _C.GetField):  #239 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(_C.GetField)(op))[2]  #239 (line in Coconut source)
            return lambda x: getattr(x, name)  #239 (line in Coconut source)
        return _OP1[type(op)]  #240 (line in Coconut source)


else:  #236 (line in Coconut source)
    @_coconut_match_params('0 op', {"op": '_C.AnyOp1', "return": '_coconut.typing.Callable[[T.Any], T.Any]'})  #236 (line in Coconut source)
    def _function1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not _coconut_match_check_1:  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_24, _C.Cast):  #238 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, _C.Cast, '_C.Cast', 2)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_25[1]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_1 = True  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #238 (line in Coconut source)
                        _coconut_match_check_1 = None  #238 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, _C.Cast, '_C.Cast', 2, ())  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #238 (line in Coconut source)

                return _coconut_partial(converted, tp)  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_26, _C.GetField):  #239 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, _C.GetField, '_C.GetField', 3)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_27[2]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #239 (line in Coconut source)
                        _coconut_match_check_1 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, _C.GetField, '_C.GetField', 3, ())  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                name = _coconut_match_set_name_name  #239 (line in Coconut source)

                return lambda x: getattr(x, name)  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #240 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_28  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_1 = True  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)
                op = _coconut_match_set_name_op  #240 (line in Coconut source)

                return _OP1[type(op)]  #240 (line in Coconut source)



        if not _coconut_match_check_1:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _function1', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #236 (line in Coconut source)




if TYPE_CHECKING:  #243 (line in Coconut source)
    def _lazily(op: _C.AnyOp2, x: _Evaluator, y: _Evaluator) -> _Evaluator:  #243 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, _C.And, '_C.And', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, _C.Or, '_C.Or', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, _C.UpdateField, '_C.UpdateField', 3)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_C.And, _coconut.typing.cast(_C.And, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #245 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_0):  #245 (line in Coconut source)
            return lambda k, names: x(k, names) and y(k, names)  #245 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_C.Or, _coconut.typing.cast(_C.Or, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #246 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_1):  #246 (line in Coconut source)
            return lambda k, names: x(k, names) or y(k, names)  #246 (line in Coconut source)
        if _coconut.isinstance(op, _C.UpdateField):  #247 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(_C.UpdateField)(op))[2]  #247 (line in Coconut source)
            return (lambda k, names: updateField(x(k, names), name, y(k, names)))  #248 (line in Coconut source)
        _coconut_where_func_1 = _OP2[type(op)]  #251 (line in Coconut source)


        return lambda k, names: _coconut_where_func_1(x(k, names), y(k, names))  #250 (line in Coconut source)

else:  #243 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": '_C.AnyOp2', "x": '_Evaluator', "y": '_Evaluator', "return": '_Evaluator'})  #243 (line in Coconut source)
    def _lazily(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #243 (line in Coconut source)
        if not _coconut_match_check_2:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #245 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #245 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_29, _C.And):  #245 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_29, _C.And, '_C.And', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #245 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_31  #245 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_2 = True  #245 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #245 (line in Coconut source)
                        _coconut_match_check_2 = None  #245 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_29, _C.And, '_C.And', 0, ())  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)
                x = _coconut_match_set_name_x  #245 (line in Coconut source)
                y = _coconut_match_set_name_y  #245 (line in Coconut source)

                return lambda k, names: x(k, names) and y(k, names)  #245 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #246 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #246 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #246 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_33, _C.Or):  #246 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_33, _C.Or, '_C.Or', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #246 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_35  #246 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_2 = True  #246 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #246 (line in Coconut source)
                        _coconut_match_check_2 = None  #246 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_33, _C.Or, '_C.Or', 0, ())  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                x = _coconut_match_set_name_x  #246 (line in Coconut source)
                y = _coconut_match_set_name_y  #246 (line in Coconut source)

                return lambda k, names: x(k, names) or y(k, names)  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #247 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #247 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #247 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_37, _C.UpdateField):  #247 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_37, _C.UpdateField, '_C.UpdateField', 3)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #247 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_39  #247 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #247 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_40[2]  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_2 = True  #247 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #247 (line in Coconut source)
                        _coconut_match_check_2 = None  #247 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_37, _C.UpdateField, '_C.UpdateField', 3, ())  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                name = _coconut_match_set_name_name  #247 (line in Coconut source)
                x = _coconut_match_set_name_x  #247 (line in Coconut source)
                y = _coconut_match_set_name_y  #247 (line in Coconut source)

                return (lambda k, names: updateField(x(k, names), name, y(k, names)))  #248 (line in Coconut source)

        if not _coconut_match_check_2:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #250 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #250 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #250 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_41  #250 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #250 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_43  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_2 = True  #250 (line in Coconut source)
            if _coconut_match_check_2:  #250 (line in Coconut source)
                op = _coconut_match_set_name_op  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)
                y = _coconut_match_set_name_y  #250 (line in Coconut source)

                _coconut_where_func_1 = _OP2[type(op)]  #251 (line in Coconut source)


                return lambda k, names: _coconut_where_func_1(x(k, names), y(k, names))  #250 (line in Coconut source)


        if not _coconut_match_check_2:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lazily', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #243 (line in Coconut source)




@_coconut_tco  #254 (line in Coconut source)
def _updated(xs: T.Any, i: T.Any, x: T.Any) -> T.Any:  #254 (line in Coconut source)
    if i >= len(xs):  #255 (line in Coconut source)
        raise ArrayIdxOutofBounds(int(i), len(xs))  #256 (line in Coconut source)
    return _coconut_tail_call_of(arrayUpdate)(xs, int(i), x)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #254 (line in Coconut source)


def _sampled(tp: T.Any, name: str, values: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]) -> _Evaluator:  #260 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def found(k: int, _names: T.Any) -> T.Any:  #261 (line in Coconut source)
        if values is None:  #262 (line in Coconut source)
            raise NoExtsInterp(name)  #263 (line in Coconut source)
        if k >= len(values):  #264 (line in Coconut source)
            raise NotEnoughValues(name, k)  #265 (line in Coconut source)
        return _coconut_tail_call_of(_C.conformed)(tp, values[k])  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"int": lambda: int, "T": lambda: T})  #261 (line in Coconut source)


    return found  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sampled)  #260 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #271 (line in Coconut source)
if TYPE_CHECKING:  #271 (line in Coconut source)
    class _coconut_data_fields_ExecTrace(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Maybe[_coconut.typing.Sequence[_coconut_typevar_A_0]]]])]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_0]])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #271 (line in Coconut source)
        __match_args__ = ('interpTriggers', 'interpObservers')  #271 (line in Coconut source)
        def __new__(cls,  #271 (line in Coconut source)
            interpTriggers: '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Maybe[_coconut.typing.Sequence[_coconut_typevar_A_0]]]])]',  #272 (line in Coconut source)
            interpObservers: '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_0]])]'):  #273 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #271 (line in Coconut source)
        @_coconut.property  #271 (line in Coconut source)
        def interpTriggers(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Maybe[_coconut.typing.Sequence[_coconut_typevar_A_0]]]])]':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
        @_coconut.property  #271 (line in Coconut source)
        def interpObservers(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_0]])]':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    class _coconut_data_fields_ExecTrace(_coconut.NamedTuple("ExecTrace", [("interpTriggers", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Maybe[_coconut.typing.Sequence[_coconut_typevar_A_0]]]])]'), ("interpObservers", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_0]])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #271 (line in Coconut source)
        __slots__ = ()  #271 (line in Coconut source)
class ExecTrace(_coconut_data_fields_ExecTrace[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #271 (line in Coconut source)
    """
    data ExecTrace = ExecTrace
      { interpTriggers :: [(String, [Maybe [Output]])], interpObservers :: [(String, [Output])] }
    -- for each step, a trigger's arguments if it was called, and what an observer saw
    """  #279 (line in Coconut source)


    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('interpTriggers', 'interpObservers')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        interpTriggers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Maybe[_coconut.typing.Sequence[_coconut_typevar_A_0]]]])]  #271 (line in Coconut source)
        interpObservers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_0]])]  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interpTriggers, interpObservers,) = _coconut.data_field_getters(2)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interpTriggers', 'interpObservers'))  #271 (line in Coconut source)

def evaluate(steps: int, spec: Spec) -> ExecTrace[T.Any]:  #282 (line in Coconut source)
    """What a specification does in some steps, as values rather than text."""  #283 (line in Coconut source)
    buffers = {stream.streamId: list(stream.streamBuffer) for stream in spec.specStreams}  #284 (line in Coconut source)
    evaluator = _coconut_partial(_evaluator, steps, buffers)  #285 (line in Coconut source)
    nexts = [  #286 (line in Coconut source)
        (buffers[stream.streamId], evaluator(stream.streamExpr))  #287 (line in Coconut source)
        for stream in spec.specStreams]  #288 (line in Coconut source)

    def advance(k: int) -> None:  #291 (line in Coconut source)
        values = [func(k, {}) for _, func in nexts]  #292 (line in Coconut source)
        consume((buffer.append(value) for (buffer, _), value in zip(nexts, values)))  # NOQA (they grow together)  #293 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(advance, None, lambda: {"int": lambda: int})  #291 (line in Coconut source)


    consume(map(advance, range(steps)))  #295 (line in Coconut source)
    return ExecTrace([  #296 (line in Coconut source)
            (trigger.triggerName, _calls(steps, evaluator, trigger))  #298 (line in Coconut source)
            for trigger in spec.specTriggers], [  #299 (line in Coconut source)
            (observer.observerName, [func(k, {}) for k in range(steps)])  #302 (line in Coconut source)
            for observer in spec.specObservers  #303 (line in Coconut source)
            for func in (evaluator(observer.observerExpr),)])  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate)  #282 (line in Coconut source)


def _calls(steps: int, evaluator: T.Any, trigger: _C.Trigger) -> T.List[Maybe[_coconut.typing.Sequence[T.Any]]]:  #309 (line in Coconut source)
    _coconut_where_guard_0 = evaluator(trigger.triggerGuard)  #314 (line in Coconut source)
    _coconut_where_args_0 = [evaluator(arg.uExprExpr) for arg in trigger.triggerArgs]  #315 (line in Coconut source)


    return [  #310 (line in Coconut source)
        Just([func(k, {}) for func in _coconut_where_args_0]) if _coconut_where_guard_0(k, {}) else nothing  #311 (line in Coconut source)
        for k in range(steps)]  #312 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calls)  #309 (line in Coconut source)


def eval(steps: int, spec: Spec) -> ExecTrace[str]:  #318 (line in Coconut source)
    """
    eval :: ShowType -> Int -> Spec -> ExecTrace
    -- (always with Haskell's true and false, rather than C's 1 and 0)
    """  #322 (line in Coconut source)
    _coconut_where_trace_0 = evaluate(steps, spec)  #343 (line in Coconut source)


    return ExecTrace([(  #323 (line in Coconut source)
                name, [  #326 (line in Coconut source)
                    args.__fmap__(  #328 (line in Coconut source)
                        _coconut_partial(_shown, [arg.uExprType for arg in trigger.triggerArgs]))  #329 (line in Coconut source)
                    for args in calls])  #331 (line in Coconut source)
            for (name, calls), trigger in zip(_coconut_where_trace_0.interpTriggers, spec.specTriggers)], [  #334 (line in Coconut source)
            (name, [showWithType(observer.observerExprType, value) for value in values])  #337 (line in Coconut source)
            for (name, values), observer in zip(  #338 (line in Coconut source)
                _coconut_where_trace_0.interpObservers, spec.specObservers)])  #339 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #318 (line in Coconut source)


def _shown(types: _coconut.typing.Sequence[T.Any], values: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[str]:  #346 (line in Coconut source)
    return [*map(showWithType, types, values),]  #347 (line in Coconut source)


# Showing what happened:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #346 (line in Coconut source)


class _coconut_union_Format(_coconut.union_base):  #354 (line in Coconut source)
    """data Format = Table | CSV"""  #355 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    if TYPE_CHECKING:  #354 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Table], _coconut.typing.Type[CSV]], ...]]'  #354 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Format]]'  #354 (line in Coconut source)
    else:  #354 (line in Coconut source)
        _coconut_union_variants = ('Table', 'CSV')  #354 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Format = _coconut.class_named(_coconut_py_str('Format'))(_coconut_union_Format)  #354 (line in Coconut source)
class Table(_coconut_union_Format, _coconut.collections.namedtuple("Table", ()), _coconut.union_variant):  #356 (line in Coconut source)
    __slots__ = ()  #356 (line in Coconut source)
    _coconut_is_data = True  #356 (line in Coconut source)
    __match_args__ = ()  #356 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #356 (line in Coconut source)
    def __eq__(self, other):  #356 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #356 (line in Coconut source)
    def __hash__(self):  #356 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #356 (line in Coconut source)
    if not TYPE_CHECKING:  #356 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #356 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #356 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #356 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #356 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #356 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #356 (line in Coconut source)

class CSV(_coconut_union_Format, _coconut.collections.namedtuple("CSV", ()), _coconut.union_variant):  #357 (line in Coconut source)
    __slots__ = ()  #357 (line in Coconut source)
    _coconut_is_data = True  #357 (line in Coconut source)
    __match_args__ = ()  #357 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #357 (line in Coconut source)
    def __eq__(self, other):  #357 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #357 (line in Coconut source)
    def __hash__(self):  #357 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #357 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #357 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #357 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #357 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #357 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #357 (line in Coconut source)



if TYPE_CHECKING:  #354 (line in Coconut source)
    Format: _coconut.typing.TypeAlias = Table | CSV  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    _coconut_union_Format.__union_variants__ = (Table, CSV)  #354 (line in Coconut source)
    _coconut_union_Format.__union__ = _coconut_union_Format  #354 (line in Coconut source)
    Format = _coconut_union_Format  #354 (line in Coconut source)

if TYPE_CHECKING:  #360 (line in Coconut source)
    @_coconut_tco  #360 (line in Coconut source)
    def interpret(form: Format, steps: int, spec: Spec) -> str:  #360 (line in Coconut source)
        """
    interpret :: Format -> Int -> Spec -> String
    """  #360 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #360 (line in Coconut source)
            if _coconut.isinstance(form, Table) or _coconut.isinstance(form, CSV):  #360 (line in Coconut source)
                pass  #360 (line in Coconut source)
            else:  #360 (line in Coconut source)
                _coconut.match_must_be_total(form)  #360 (line in Coconut source)
        if _coconut.isinstance(form, Table):  #365 (line in Coconut source)
            return renderAsTable(eval(steps, spec))  #365 (line in Coconut source)
        if _coconut.isinstance(form, CSV):  #366 (line in Coconut source)
            return renderAsCSV(eval(steps, spec))  #366 (line in Coconut source)


        raise _coconut.NotImplementedError  #360 (line in Coconut source)
else:  #360 (line in Coconut source)
    @_coconut_tco  #360 (line in Coconut source)
    @_coconut_match_params('1 form, steps, spec', {"form": 'Format', "steps": 'int', "spec": 'Spec', "return": 'str'})  #360 (line in Coconut source)
    def interpret(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
        """
    interpret :: Format -> Int -> Spec -> String
    """  #360 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #360 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #360 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #360 (line in Coconut source)
        if not _coconut_match_check_3:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("steps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("spec" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("steps")  #365 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("spec")  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Table):  #365 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Table and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, Table, 'Table', 0)  #365 (line in Coconut source)
                    _coconut_match_set_name_steps = _coconut_match_temp_45  #365 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_46  #365 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_3 = True  #365 (line in Coconut source)
            if _coconut_match_check_3:  #365 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #365 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #365 (line in Coconut source)

                return _coconut_tail_call_of(renderAsTable)(eval(steps, spec))  #365 (line in Coconut source)

        if not _coconut_match_check_3:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #366 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("steps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("spec" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #366 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("steps")  #366 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("spec")  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, CSV):  #366 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is CSV and _coconut.len(_coconut_match_temp_48) == 0 else _coconut_match_data_fields(_coconut_match_temp_48, CSV, 'CSV', 0)  #366 (line in Coconut source)
                    _coconut_match_set_name_steps = _coconut_match_temp_49  #366 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_50  #366 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_3 = True  #366 (line in Coconut source)
            if _coconut_match_check_3:  #366 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #366 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #366 (line in Coconut source)

                return _coconut_tail_call_of(renderAsCSV)(eval(steps, spec))  #366 (line in Coconut source)



        if _coconut_match_check_3 is False:  #360 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def interpret', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)




def renderAsTable(trace: ExecTrace[str]) -> str:  #369 (line in Coconut source)
    """
    renderAsTable :: ExecTrace -> String
    """  #372 (line in Coconut source)
    _coconut_where_columns_0 = [  #376 (line in Coconut source)
        *([f"{name}:", *map(_call, calls)] for name, calls in trace.interpTriggers),  #377 (line in Coconut source)
        *([f"{name}:", *values] for name, values in trace.interpObservers)]  #378 (line in Coconut source)
    _coconut_where_rows_0 = list(zip(*_coconut_where_columns_0))  #380 (line in Coconut source)
    _coconut_where_width_0 = max((len(cell) for column in _coconut_where_columns_0 for cell in column), default=0)  #381 (line in Coconut source)


    return "".join(  #373 (line in Coconut source)
        [" ".join([_coconut_comp_cell.ljust(_coconut_where_width_0) + " " for _coconut_comp_cell in row]) + "\n" for row in _coconut_where_rows_0])  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAsTable)  #369 (line in Coconut source)


def _call(args: Maybe[_coconut.typing.Sequence[str]]) -> str:  #384 (line in Coconut source)
    return f"({','.join(args.x)})" if (isinstance)(args, Just) else "--"  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #384 (line in Coconut source)


def renderAsCSV(trace: ExecTrace[str]) -> str:  #388 (line in Coconut source)
    """
    renderAsCSV :: ExecTrace -> String
    -- the triggers that were called at each step, which starts with a #
    """  #392 (line in Coconut source)
    _coconut_where_names_0 = [name for name, _ in trace.interpTriggers]  #397 (line in Coconut source)


    return "".join(  #393 (line in Coconut source)
        ["".join([line + "\n" for line in ["#", *_lines(_coconut_where_names_0, calls)]])  #394 (line in Coconut source)
        for calls in zip(*(calls for _, calls in trace.interpTriggers))])  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAsCSV)  #388 (line in Coconut source)


def _lines(names: _coconut.typing.Sequence[str], calls: _coconut.typing.Sequence[Maybe[_coconut.typing.Sequence[str]]]) -> _coconut.typing.Sequence[str]:  #400 (line in Coconut source)
    return [  #401 (line in Coconut source)
        f"{name},{','.join(args.x)}"  #402 (line in Coconut source)
        for name, args in zip(names, calls)  #403 (line in Coconut source)
        if (isinstance)(args, Just)]  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #400 (line in Coconut source)


__all__ = [  #408 (line in Coconut source)
    "ArrayIdxOutofBounds",  #409 (line in Coconut source)
    "converted",  #410 (line in Coconut source)
    "CSV",  #411 (line in Coconut source)
    "DivideByZero",  #412 (line in Coconut source)
    "evaluate",  #413 (line in Coconut source)
    "ExecTrace",  #414 (line in Coconut source)
    "Format",  #415 (line in Coconut source)
    "InterpException",  #416 (line in Coconut source)
    "interpret",  #417 (line in Coconut source)
    "NoExtsInterp",  #418 (line in Coconut source)
    "NotEnoughValues",  #419 (line in Coconut source)
    "renderAsCSV",  #420 (line in Coconut source)
    "renderAsTable",  #421 (line in Coconut source)
    "Table"]  #422 (line in Coconut source)
