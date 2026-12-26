#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa9f092cf

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Numeric/Log/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Log (the log-domain package): numbers that are kept as their
logarithms, so that the product of a great many probabilities doesn't
become 0.

    p = toLog(0.5) ** 5000      # as a float, it's 0
    p.ln                        # -3465.7359027997266
    p / p * 0.25                # 0.25, since a float beside a Log is turned into one

Exp(x) is the number whose logarithm is x, toLog(x) is x itself, and float(p)
gives it back. Only numbers that aren't negative have a Log.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import functools as _functools  #14 (line in Coconut source)
import math as _math  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.num import FloatingNumber  #18 (line in Coconut source)
from prelude.base.num import Rational  #18 (line in Coconut source)
from prelude.base.read import readsPrec  #19 (line in Coconut source)


@_functools.total_ordering  #22 (line in Coconut source)
class Log(FloatingNumber):  #23 (line in Coconut source)
    """
    newtype Log a = Exp { ln :: a }
    """  #26 (line in Coconut source)
    __slots__ = ("ln",)  #27 (line in Coconut source)
    ln: float  #28 (line in Coconut source)

    def __init__(self, ln: float) -> None:  #30 (line in Coconut source)
        self.ln = ln  # NOQA (setting up the new object)  #31 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #33 (line in Coconut source)
        that = _asLog(other)  #34 (line in Coconut source)
        return that is not None and self.ln == that.ln  #35 (line in Coconut source)


    def __lt__(self, other: _coconut.typing.Union[Log, float]) -> bool:  #37 (line in Coconut source)
        return self.ln < toLog(other).ln  #37 (line in Coconut source)


    def __hash__(self) -> int:  #39 (line in Coconut source)
        return hash(self.ln)  #39 (line in Coconut source)


    def __bool__(self) -> bool:  #41 (line in Coconut source)
        return self.ln != -_math.inf  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __float__(self) -> float:  #43 (line in Coconut source)
        return _coconut_tail_call_of(_exp)(self.ln)  #43 (line in Coconut source)


    def __int__(self) -> int:  #45 (line in Coconut source)
        return int(float(self))  #45 (line in Coconut source)


    def __round__(self, digits: _coconut.typing.Optional[int]=None) -> T.Any:  #47 (line in Coconut source)
        return round(float(self), digits)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __floor__(self) -> int:  #49 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(float(self))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __ceil__(self) -> int:  #51 (line in Coconut source)
        return _coconut_tail_call_of(_math.ceil)(float(self))  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __toRational__(self) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(Rational)(float(self))  #53 (line in Coconut source)


    def __repr__(self) -> str:  #55 (line in Coconut source)
        return f"Exp({self.ln!r})"  #55 (line in Coconut source)


    def __show__(self) -> str:  #57 (line in Coconut source)
        return str(float(self))  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Log, str])]:  #60 (line in Coconut source)
        return [  #61 (line in Coconut source)
            (toLog(x), rest)  #62 (line in Coconut source)
            for x, rest in readsPrec(d, s)  #63 (line in Coconut source)
            if (isinstance)(x, (int, float)) and x >= 0]  #64 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[float], float]) -> Log:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Log)(func(self.ln))  #67 (line in Coconut source)

    # Arithmetic:


    @_coconut_tco  #71 (line in Coconut source)
    def __mul__(self, other: _coconut.typing.Union[Log, float]) -> Log:  #71 (line in Coconut source)
        return _coconut_tail_call_of(Log)(self.ln + toLog(other).ln)  #71 (line in Coconut source)


    def __rmul__(self, other: float) -> Log:  #73 (line in Coconut source)
        return self * other  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __truediv__(self, other: _coconut.typing.Union[Log, float]) -> Log:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Log)(self.ln - toLog(other).ln)  #75 (line in Coconut source)


    def __rtruediv__(self, other: float) -> Log:  #77 (line in Coconut source)
        return toLog(other) / self  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[Log, float]) -> Log:  #79 (line in Coconut source)
        x, y = self.ln, toLog(other).ln  #80 (line in Coconut source)
        more, less = (x, y) if x >= y else (y, x)  #81 (line in Coconut source)
        return _coconut_tail_call_of(Log)(  #82 (line in Coconut source)
            more  #83 (line in Coconut source)
            if less == more and _math.isinf(more)  #84 (line in Coconut source)
            else more + _math.log1p(_math.exp(less - more)))  #85 (line in Coconut source)


    def __radd__(self, other: float) -> Log:  #88 (line in Coconut source)
        return self + other  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __sub__(self, other: _coconut.typing.Union[Log, float]) -> Log:  #90 (line in Coconut source)
        x, y = self.ln, toLog(other).ln  #91 (line in Coconut source)
        return _coconut_tail_call_of(Log)(  #92 (line in Coconut source)
            x if y == -_math.inf  #93 (line in Coconut source)
            else -_math.inf if x == y  #94 (line in Coconut source)
            else x + _math.log(-_math.expm1(y - x)) if x > y  #95 (line in Coconut source)
            else _math.nan)  #96 (line in Coconut source)


    def __rsub__(self, other: float) -> Log:  #99 (line in Coconut source)
        return toLog(other) - self  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __pow__(self, other: _coconut.typing.Union[Log, float]) -> Log:  #101 (line in Coconut source)
        return _coconut_tail_call_of(Log)(  #101 (line in Coconut source)
            self.ln * float(other) if float(other) else 0.0)  #102 (line in Coconut source)


    def __rpow__(self, other: float) -> Log:  #105 (line in Coconut source)
        return toLog(other)**self  #105 (line in Coconut source)


    def __abs__(self) -> Log:  #107 (line in Coconut source)
        return self  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __signum__(self) -> Log:  #109 (line in Coconut source)
        if self:  #109 (line in Coconut source)
            return _coconut_tail_call_of(Log)(0.0)  #109 (line in Coconut source)
        return self  #109 (line in Coconut source)

    # Floating's functions:


    @_coconut_tco  #113 (line in Coconut source)
    def __sqrt__(self) -> Log:  #113 (line in Coconut source)
        return _coconut_tail_call_of(Log)(self.ln / 2)  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __exp__(self) -> Log:  #115 (line in Coconut source)
        return _coconut_tail_call_of(Log)(float(self))  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __log__(self) -> Log:  #117 (line in Coconut source)
        return _coconut_tail_call_of(toLog)(self.ln)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __isNaN__(self) -> bool:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_math.isnan)(self.ln)  #119 (line in Coconut source)


    def __isInfinite__(self) -> bool:  #121 (line in Coconut source)
        return self.ln == _math.inf  #121 (line in Coconut source)

    # As a Monoid, it's a sum:


    def __mappend__(self, other: Log) -> Log:  #125 (line in Coconut source)
        return self + other  #125 (line in Coconut source)


    @staticmethod  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __mempty__() -> Log:  #128 (line in Coconut source)
        return _coconut_tail_call_of(Log)(-_math.inf)  #128 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #128 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def Exp(ln: float) -> Log:  #131 (line in Coconut source)
    """
    Exp :: a -> Log a
    -- the number whose logarithm is this
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(Log)(ln)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Exp)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _exp(x: float) -> float:  #139 (line in Coconut source)
    if x > 709.78:  #139 (line in Coconut source)
        return _math.inf  #139 (line in Coconut source)
    return _coconut_tail_call_of(_math.exp)(x)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exp)  #139 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def _asLog(x: T.Any) -> _coconut.typing.Optional[Log]:  #142 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Log, _coconut.typing.cast(Log, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #144 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #144 (line in Coconut source)
            _coconut_case_x_0 = x  #144 (line in Coconut source)
            return _coconut_case_x_0  #144 (line in Coconut source)
        _coconut_case_x_1 = x  # type: ignore  #145 (line in Coconut source)
        if (isinstance)(_coconut_case_x_1, (int, float, Rational)) and _coconut_case_x_1 >= 0:  # type: ignore  #145 (line in Coconut source)
            return toLog(_coconut_case_x_1)  # type: ignore  #145 (line in Coconut source)
        return None  #146 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Optional[Log]'})  #142 (line in Coconut source)
    def _asLog(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #142 (line in Coconut source)
        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Log):  #144 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                x = _coconut_match_set_name_x  #144 (line in Coconut source)

                return x  #144 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #145 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #145 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #145 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  # type: ignore  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #145 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #145 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #145 (line in Coconut source)
                if (isinstance)(x, (int, float, Rational)) and x >= 0:  # type: ignore  #145 (line in Coconut source)

                    return _coconut_tail_call_of(toLog)(x)  # type: ignore  #145 (line in Coconut source)
                else:  # type: ignore  #145 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)

                return None  #146 (line in Coconut source)



        if _coconut_match_check_0 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _asLog', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def toLog(x: _coconut.typing.Union[Log, float]) -> Log:  #149 (line in Coconut source)
        """
    toLog :: Real a => a -> Log Double
    -- the same number as a Log (Haskell's realToFrac, or a number that's
    --  written where there should be a Log)
    """  #149 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Log, _coconut.typing.cast(Log, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #156 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #156 (line in Coconut source)
            _coconut_case_x_2 = x  #156 (line in Coconut source)
            return _coconut_case_x_2  #156 (line in Coconut source)
        if x == 0:  #157 (line in Coconut source)
            return Log(-_math.inf)  #157 (line in Coconut source)
        if x > 0:  #158 (line in Coconut source)
            return Log(_math.log(x) if x < _math.inf else _math.inf)  #158 (line in Coconut source)
        if x != x:  #159 (line in Coconut source)
            return Log(_math.nan)  #159 (line in Coconut source)
        raise ValueError(  #161 (line in Coconut source)
            f"toLog: {x} is negative, and only the numbers from 0 up have a logarithm")  #162 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Log, float]', "return": 'Log'})  #149 (line in Coconut source)
    def toLog(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """
    toLog :: Real a => a -> Log Double
    -- the same number as a Log (Haskell's realToFrac, or a number that's
    --  written where there should be a Log)
    """  #149 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Log):  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)

                return x  #156 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)

                return _coconut_tail_call_of(Log)(-_math.inf)  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)
                if x > 0:  #158 (line in Coconut source)

                    return _coconut_tail_call_of(Log)(_math.log(x) if x < _math.inf else _math.inf)  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_1 = False  #158 (line in Coconut source)

        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  #159 (line in Coconut source)
                if x != x:  #159 (line in Coconut source)

                    return _coconut_tail_call_of(Log)(_math.nan)  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut_match_check_1 = False  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)

                raise ValueError(  #161 (line in Coconut source)
                    f"toLog: {x} is negative, and only the numbers from 0 up have a logarithm")  #162 (line in Coconut source)



        if _coconut_match_check_1 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toLog', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)




@_coconut_tco  #166 (line in Coconut source)
def sum(xs: _coconut.typing.Iterable[(_coconut.typing.Union[Log, float])]) -> Log:  #166 (line in Coconut source)
    """
    sum :: (RealFloat a, Foldable f) => f (Log a) -> Log a
    -- more precise, and faster, than adding them one by one
    """  #170 (line in Coconut source)
    lns = [toLog(x).ln for x in xs]  #171 (line in Coconut source)
    most = max(lns, default=-_math.inf)  #172 (line in Coconut source)
    return _coconut_tail_call_of(Log)(  #173 (line in Coconut source)
        most if _math.isinf(most) or _math.isnan(most)  #174 (line in Coconut source)
        else most + _math.log(_math.fsum((_math.exp(ln - most) for ln in lns))))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #166 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def product(xs: _coconut.typing.Iterable[(_coconut.typing.Union[Log, float])]) -> Log:  #179 (line in Coconut source)
    """
    product :: (RealFloat a, Foldable f) => f (Log a) -> Log a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(Log)(_math.fsum((toLog(x).ln for x in xs)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #179 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "Log",  #187 (line in Coconut source)
    "Exp",  #188 (line in Coconut source)
    "toLog",  #189 (line in Coconut source)
    "sum",  #190 (line in Coconut source)
    "product"]  #191 (line in Coconut source)
