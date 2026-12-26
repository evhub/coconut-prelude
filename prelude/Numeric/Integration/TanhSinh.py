#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f2cda08

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Numeric/Integration/TanhSinh.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Integration.TanhSinh (the integration package): numerical integration
by tanh-sinh quadrature, which works well for most functions, even those that
are infinite at an end of the interval.

    absolute(1e-6, trap(math.sin, math.pi / 2, math.pi))
        # Result {result = 1.0000000000000002, errorEstimate = 2.72...e-10, evaluations = 49}
    relative(1e-9, everywhere(trap, x => math.exp(-x * x))).result    # the square root of pi

trap and simpson give a lazy list of better and better results, each from
about twice as many values of the function, for absolute or relative to
choose one from.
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



import functools as _functools  #15 (line in Coconut source)
import math as _math  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.deriving import Read  #19 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    _Nodes = _coconut.TypeAliasType("_Nodes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _Nodes = _coconut_type_alias('_Nodes', '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', _coconut.globals())  #21 (line in Coconut source)



@deriving(Read)  #24 (line in Coconut source)
class Result(_coconut.NamedTuple("Result", [("result", 'float'), ("errorEstimate", 'float'), ("evaluations", 'int')])):  #25 (line in Coconut source)
    """
    data Result = Result { result :: Double, errorEstimate :: Double, evaluations :: Int }
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('result', 'errorEstimate', 'evaluations')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        result: float  #25 (line in Coconut source)
        errorEstimate: float  #25 (line in Coconut source)
        evaluations: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, errorEstimate, evaluations,) = _coconut.data_field_getters(3)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    __record_syntax__ = True  #29 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'errorEstimate', 'evaluations'))  #29 (line in Coconut source)

def _nodes(step: float, start: float) -> _Nodes:  #32 (line in Coconut source)
    """
    Where the function's needed, between -1 and 1, and how much each value
    counts for, for every step from start to about 3
    (after which there's nothing left to see).
    """  #37 (line in Coconut source)
    times_ = [start + step * i for i in range(round(3 / step))]  #38 (line in Coconut source)
    return [  #39 (line in Coconut source)
        (_math.tanh(u), _math.pi / 4 * _math.cosh(t) / _math.cosh(u)**2)  #40 (line in Coconut source)
        for t in times_  #41 (line in Coconut source)
        for u in (_math.pi / 2 * _math.sinh(t),)]  #42 (line in Coconut source)


#: the middle's weight, and the two halves of the first estimate
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nodes)  #32 (line in Coconut source)


_middle: float = _math.pi / 4  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
_first: _Nodes = _nodes(1, 1)  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
_second: _Nodes = _nodes(1, 0.5)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


@_functools.lru_cache(None)  #52 (line in Coconut source)
def _refined(level: int) -> _Nodes:  #53 (line in Coconut source)
    """The values that are halfway between all of the ones before."""  #54 (line in Coconut source)
    _coconut_where_step_0 = 0.5**(level + 1)  #56 (line in Coconut source)


    return [(x, w * _coconut_where_step_0) for x, w in _nodes(_coconut_where_step_0, _coconut_where_step_0 / 2)]  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refined)  #52 (line in Coconut source)


_levels = 6  #59 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    def _error(before: float, change: float, err: float) -> float:  #62 (line in Coconut source)
        """How far off an estimate might be, from how much the last one and this one changed."""  #62 (line in Coconut source)

        if not before or not change:  #65 (line in Coconut source)
            return err  #65 (line in Coconut source)
        # (once each step has twice as many digits as the last)
        if before < 1 and 1.99 < _math.log(change, before) < 2.01:  #70 (line in Coconut source)
            return change**2  #71 (line in Coconut source)
        return change  #72 (line in Coconut source)


else:  #62 (line in Coconut source)
    @_coconut_match_params('0 before, change, err', {"before": 'float', "change": 'float', "err": 'float', "return": 'float'})  #62 (line in Coconut source)
    def _error(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)
        """How far off an estimate might be, from how much the last one and this one changed."""  #62 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("change" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("err" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("change")  #65 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("err")  #65 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_0  #65 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_temp_1  #65 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                before = _coconut_match_set_name_before  #65 (line in Coconut source)
                change = _coconut_match_set_name_change  #65 (line in Coconut source)
                err = _coconut_match_set_name_err  #65 (line in Coconut source)
                if not before or not change:  #65 (line in Coconut source)

                    return err  #65 (line in Coconut source)

                else:  #65 (line in Coconut source)
                    _coconut_match_check_0 = False  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs) and ("change" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_args[1]  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                before = _coconut_match_set_name_before  #67 (line in Coconut source)
                change = _coconut_match_set_name_change  #67 (line in Coconut source)
                if before < 1 and 1.99 < _math.log(change, before) < 2.01:  #70 (line in Coconut source)

                    return change**2  #71 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_0 = False  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("change" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_args[1]  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                change = _coconut_match_set_name_change  #72 (line in Coconut source)

                return change  #72 (line in Coconut source)



        if _coconut_match_check_0 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _error', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




def _integrated(simpsons: bool, func: _coconut.typing.Callable[[float], float], a: float, b: float) -> _coconut.typing.Iterable[Result]:  #75 (line in Coconut source)
    scale, middle = (b - a) / 2, (a + b) / 2  #76 (line in Coconut source)

    @_coconut_tco  #78 (line in Coconut source)
    def weighed(nodes: _Nodes) -> float:  #78 (line in Coconut source)
        return _coconut_tail_call_of(_math.fsum)(  #79 (line in Coconut source)
            (w * (func(middle + scale * x) + func(middle - scale * x)) for x, w in nodes))  #80 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighed, None, lambda: {"_Nodes": lambda: _Nodes, "float": lambda: float})  #78 (line in Coconut source)


    first = _middle * func(middle) + weighed(_first)  #83 (line in Coconut source)
    second = weighed(_second)  #84 (line in Coconut source)

    def refine(state: T.Any, level: int) -> (_coconut.typing.Tuple[float, float, float, float]):  #86 (line in Coconut source)
        total, estimate, delta, err = state  #87 (line in Coconut source)
        half = weighed(_refined(level))  #88 (line in Coconut source)
        both = half + total / 2  #89 (line in Coconut source)
        better = (4 * both - total) / 3 if simpsons else both  #90 (line in Coconut source)
        change = abs(better - estimate) if simpsons else abs(half - total / 2)  #91 (line in Coconut source)
        return (both, better, change, _error(delta, change, err))  #92 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(refine, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut, "float": lambda: float})  #86 (line in Coconut source)


    whole = first + second  #94 (line in Coconut source)
    begin = (whole, whole * 4 / 3 if simpsons else whole, abs(second - first), _math.inf)  #95 (line in Coconut source)
    return (  #96 (line in Coconut source)
        Result(estimate * scale, err * abs(scale), 1 + 12 * 2**level)  #97 (line in Coconut source)
        for level,  #98 (line in Coconut source)
        (_, estimate, _, err) in enumerate(scan(refine, range(_levels), begin)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integrated)  #75 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def trap(func: _coconut.typing.Callable[[float], float], a: float, b: float) -> _coconut.typing.Iterable[Result]:  #103 (line in Coconut source)
    """
    trap :: (Double -> Double) -> Double -> Double -> [Result]
    -- integrates a function from a to b, by the trapezoid rule
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(_integrated)(False, func, a, b)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trap)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def simpson(func: _coconut.typing.Callable[[float], float], a: float, b: float) -> _coconut.typing.Iterable[Result]:  #111 (line in Coconut source)
    """
    simpson :: (Double -> Double) -> Double -> Double -> [Result]
    -- the same by Simpson's rule
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_integrated)(True, func, a, b)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpson)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def absolute(target: float, results: _coconut.typing.Iterable[Result]) -> Result:  #119 (line in Coconut source)
    """
    absolute :: Double -> [Result] -> Result
    -- the first result whose error is probably less than this, or else the last
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_first_that)(lambda r: r.errorEstimate < target * 0.1, results)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absolute)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def relative(target: float, results: _coconut.typing.Iterable[Result]) -> Result:  #127 (line in Coconut source)
    """
    relative :: Double -> [Result] -> Result
    -- the same for the error as a part of the result
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_first_that)(lambda r: r.errorEstimate <= target * abs(r.result), results)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _first_that(good: _coconut.typing.Callable[[Result], bool], results: _coconut.typing.Iterable[Result]) -> Result:  #135 (line in Coconut source)
    rest_ = iter(results)  #136 (line in Coconut source)
    return _coconut_tail_call_of(_choose)(good, next(rest_), rest_)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that)  #135 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _choose(good: _coconut.typing.Callable[[Result], bool], last: Result, rest_: T.Iterator[Result]) -> Result:  #140 (line in Coconut source)
    while True:  #140 (line in Coconut source)
        if good(last):  #141 (line in Coconut source)
            return last  #142 (line in Coconut source)
        _coconut_case_match_to_0 = next(rest_, None)  #143 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #144 (line in Coconut source)
            _coconut_case_match_check_0 = True  #144 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
            return last  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
                try: assert _coconut_case_match_to_0 is not None  #146 (line in Coconut source)
                finally: pass  #146 (line in Coconut source)
            found = _coconut_case_match_to_0  #146 (line in Coconut source)
            try:  #147 (line in Coconut source)
                _coconut_tre_check_0 = _choose is _coconut_recursive_func_0  #147 (line in Coconut source)
            except _coconut.NameError:  #147 (line in Coconut source)
                _coconut_tre_check_0 = False  #147 (line in Coconut source)
            if _coconut_tre_check_0:  #147 (line in Coconut source)
                (good, last, rest_,) = (good, found, rest_,)  #147 (line in Coconut source)
                continue  #147 (line in Coconut source)
            else:  #147 (line in Coconut source)
                return _coconut_tail_call_of(_choose)(good, found, rest_)  #147 (line in Coconut source)

        return None  #140 (line in Coconut source)

_coconut_recursive_func_0 = _choose  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #140 (line in Coconut source)


def confidence(r: Result) -> (_coconut.typing.Tuple[float, float]):  #150 (line in Coconut source)
    """
    confidence :: Result -> (Double, Double)
    -- what the integral is probably between
    """  #154 (line in Coconut source)
    return (r.result - r.errorEstimate, r.result + r.errorEstimate)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidence)  #150 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def nonNegative(  #158 (line in Coconut source)
    method: _coconut.typing.Callable[[_coconut.typing.Callable[[float], float], float, float], _coconut_typevar_R_0],  #159 (line in Coconut source)
    func: _coconut.typing.Callable[[float], float]) -> _coconut_typevar_R_0:  #160 (line in Coconut source)
    """
    nonNegative :: ((Double -> Double) -> Double -> Double -> r) -> (Double -> Double) -> r
    -- integrates a function from 0 to infinity, as in nonNegative(trap, func)
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(method)(lambda t: func(t / (1 - t)) / (1 - t)**2, 0, 1)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonNegative)  #158 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def everywhere(  #169 (line in Coconut source)
    method: _coconut.typing.Callable[[_coconut.typing.Callable[[float], float], float, float], _coconut_typevar_R_1],  #170 (line in Coconut source)
    func: _coconut.typing.Callable[[float], float]) -> _coconut_typevar_R_1:  #171 (line in Coconut source)
    """
    everywhere :: ((Double -> Double) -> Double -> Double -> r) -> (Double -> Double) -> r
    -- integrates a function from minus infinity to infinity
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(method)(  #177 (line in Coconut source)
        lambda t: func(_math.tan(t)) * (1 + _math.tan(t)**2), -_math.pi / 2, _math.pi / 2)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(everywhere)  #169 (line in Coconut source)


__all__ = [  #182 (line in Coconut source)
    "Result",  #183 (line in Coconut source)
    "trap",  #184 (line in Coconut source)
    "simpson",  #185 (line in Coconut source)
    "absolute",  #186 (line in Coconut source)
    "relative",  #187 (line in Coconut source)
    "confidence",  #188 (line in Coconut source)
    "nonNegative",  #189 (line in Coconut source)
    "everywhere"]  #190 (line in Coconut source)
