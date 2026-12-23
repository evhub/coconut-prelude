#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a283310

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Progress.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Progress: how far along a build is, and when it
will finish.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import math as _math  #6 (line in Coconut source)
import sys as _sys  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.Control.Applicative import liftA2  #13 (line in Coconut source)
from prelude.Control.Applicative import liftA3  #13 (line in Coconut source)
from prelude.Control.Exception import finally_  #14 (line in Coconut source)
from prelude.Data.Machine.Mealy import Mealy  #15 (line in Coconut source)
from prelude.Data.Machine.Mealy import unfoldMealy  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Progress  #16 (line in Coconut source)
from prelude.System.Time.Extra import offsetTime  #17 (line in Coconut source)
from prelude.System.Time.Extra import showDuration  #17 (line in Coconut source)
from prelude.System.Time.Extra import sleep  #17 (line in Coconut source)


# What's predicted is a function of all of the measurements so far:


if TYPE_CHECKING:  #23 (line in Coconut source)
    _Input = _coconut.TypeAliasType("_Input", '(_coconut.typing.Tuple[float, Progress])')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _Input = _coconut_type_alias('_Input', '(_coconut.typing.Tuple[float, Progress])', _coconut.globals())  #23 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def _of(func: _coconut.typing.Callable[[_Input], _coconut_typevar_A_0]) -> Mealy[_Input, _coconut_typevar_A_0]:  #26 (line in Coconut source)
    return _coconut_tail_call_of(Mealy.__arr__)(func)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _scanned(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], start: T.Any, m: Mealy[_Input, T.Any]) -> Mealy[_Input, T.Any]:  #29 (line in Coconut source)
    return _coconut_tail_call_of(m.__andThen__)(unfoldMealy(lambda state, x: _twice(func(state, x)), start))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanned)  #29 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #33 (line in Coconut source)

def _twice(x: _coconut_typevar_A_1) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_A_1]):  #33 (line in Coconut source)
    return (x, x)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_twice)  #33 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _with_last(start: T.Any, m: Mealy[_Input, T.Any]) -> Mealy[_Input, T.Any]:  #36 (line in Coconut source)
    """m's values, each with the one before it."""  #37 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, new: ([((last, new)) for [_coconut_wildcard, last] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, new')  #38 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
            _coconut_match_check_0 = False  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #38 (line in Coconut source)
                last = _coconut_sentinel  #38 (line in Coconut source)
                new = _coconut_sentinel  #38 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #38 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #38 (line in Coconut source)
                    _coconut_match_set_name_last = _coconut_match_temp_0[1]  #38 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_1  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                last = _coconut_match_set_name_last  #38 (line in Coconut source)
                new = _coconut_match_set_name_new  #38 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #38 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_scanned((def ((_, last), new) => (last, new)), (start, start), m)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #38 (line in Coconut source)
            if _coconut_match_check_0 is False:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('_scanned((def ((_, last), new) => (last, new)), (start, start), m)', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)
            return (last, new)  #38 (line in Coconut source)

    return _coconut_tail_call_of(_scanned)((((lambda _coconut_lambda_arg_0, new: ([((last, new)) for [_coconut_wildcard, last] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (start, start), m)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_last)  #36 (line in Coconut source)


def _ratio(a: float, b: float) -> float:  #41 (line in Coconut source)
    return a / b if b else _math.nan if not a else _math.inf  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _decay(factor: float, a: Mealy[_Input, float], b: Mealy[_Input, float]) -> Mealy[_Input, float]:  #44 (line in Coconut source)
    """a / b, with what's recent counting for more."""  #45 (line in Coconut source)
    return _coconut_tail_call_of(_scanned)(_coconut_partial(_decay_step, factor), 0.0, liftA2(lambda x, y: (x, y), _with_last(0.0, a), _with_last(0.0, b)))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decay)  #44 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def _decay_step(factor: float, rate: float, x: (_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[float, float])])) -> float:  #49 (line in Coconut source)

        _coconut_case_item_0 = x  #51 (line in Coconut source)
        if _coconut.bool():  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #51 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #51 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #51 (line in Coconut source)
            _coconut_case_a_0 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            _coconut_case_b_0 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            if _math.isnan(rate):  #51 (line in Coconut source)
                return _ratio(_coconut_case_a_0, _coconut_case_b_0)  #51 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and _coconut.len(x) == 2 and _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_item_3 = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #52 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #52 (line in Coconut source)
            _coconut_case_item_4 = x[1]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #52 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #52 (line in Coconut source)
            old_a = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            _coconut_case_a_1 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            old_b = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            _coconut_case_b_1 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            return _ratio(  #52 (line in Coconut source)
                rate * old_b + factor * (_coconut_case_a_1 - old_a), old_b + factor * (_coconut_case_b_1 - old_b))  #53 (line in Coconut source)


        raise _coconut.NotImplementedError  #49 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(factor: float, rate: float, x: (_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[float, float])])) -> None:  #49 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.tuple) and _coconut.len(x) == 2:  #49 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = x[0]  #49 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = x[1]  #49 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #49 (line in Coconut source)
                    pass  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #49 (line in Coconut source)
        else:  #49 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(x, x if not _coconut.isinstance(x, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #49 (line in Coconut source)

else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('3 factor, rate, x', {"factor": 'float', "rate": 'float', "x": '(_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[float, float])])', "return": 'float'})  #50 (line in Coconut source)
    def _decay_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_1:  #51 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("rate" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_rate = _coconut_match_args[1]  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #51 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #51 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[0]  #51 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2[1]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2) and ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #51 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_3[1]  #51 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                rate = _coconut_match_set_name_rate  #51 (line in Coconut source)
                a = _coconut_match_set_name_a  #51 (line in Coconut source)
                b = _coconut_match_set_name_b  #51 (line in Coconut source)
                if _math.isnan(rate):  #51 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #51 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _decay_step:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                    return _coconut_tail_call_of(_ratio)(a, b)  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_1 = False  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("factor" not in _coconut_match_kwargs) and ("rate" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_factor = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_set_name_rate = _coconut_match_args[1]  #52 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #52 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #52 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5[0]  #52 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5[1]  #52 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #52 (line in Coconut source)
                        _coconut_match_set_name_old_a = _coconut_match_temp_6[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_6[1]  #52 (line in Coconut source)
                        _coconut_match_set_name_old_b = _coconut_match_temp_7[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_7[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                factor = _coconut_match_set_name_factor  #52 (line in Coconut source)
                rate = _coconut_match_set_name_rate  #52 (line in Coconut source)
                old_a = _coconut_match_set_name_old_a  #52 (line in Coconut source)
                a = _coconut_match_set_name_a  #52 (line in Coconut source)
                old_b = _coconut_match_set_name_old_b  #52 (line in Coconut source)
                b = _coconut_match_set_name_b  #52 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #52 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _decay_step:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)

                return _coconut_tail_call_of(_ratio)(  #52 (line in Coconut source)
                    rate * old_b + factor * (a - old_a), old_b + factor * (b - old_b))  #53 (line in Coconut source)



        if _coconut_match_check_1 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decay_step:', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




_seconds: Mealy[_Input, float] = _of(_coconut.operator.itemgetter((0)))  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
_progress: Mealy[_Input, Progress] = _of(_coconut.operator.itemgetter((1)))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(progress.timeBuilt) for [_coconut_wildcard, progress] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #59 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
        _coconut_match_check_2 = False  #59 (line in Coconut source)
        if TYPE_CHECKING:  #59 (line in Coconut source)
            _coconut_match_set_name_progress = _coconut_sentinel  #59 (line in Coconut source)
            progress = _coconut_sentinel  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        if _coconut_match_args_len == 1:  #59 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #59 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #59 (line in Coconut source)
                _coconut_match_set_name_progress = _coconut_match_temp_8[1]  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_2 = True  #59 (line in Coconut source)
        if _coconut_match_check_2:  #59 (line in Coconut source)
            progress = _coconut_match_set_name_progress  #59 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #59 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_built: Mealy[_Input, float] = _of(def ((_, progress)) => progress.timeBuilt)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)
        if _coconut_match_check_2 is False:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('_built: Mealy[_Input, float] = _of(def ((_, progress)) => progress.timeBuilt)', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
        return progress.timeBuilt  #59 (line in Coconut source)

_built: Mealy[_Input, float] = _of(((lambda _coconut_lambda_arg_0: ([(progress.timeBuilt) for [_coconut_wildcard, progress] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


# (seconds of rules done per second, which only changes when something has finished)
if TYPE_CHECKING:  #63 (line in Coconut source)
    _coconut_lambda_2 = (lambda old, _coconut_lambda_arg_1: ([(old if old is not None and before == now else new) for [_coconut_lambda_arg_1_0, new] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [before, now] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0]))  #64 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_match_params('2 old, _coconut_match_arg_1')  #63 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        _coconut_match_check_3 = False  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_match_set_name_now = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_match_set_name_new = _coconut_sentinel  #63 (line in Coconut source)
            old = _coconut_sentinel  #63 (line in Coconut source)
            before = _coconut_sentinel  #63 (line in Coconut source)
            now = _coconut_sentinel  #63 (line in Coconut source)
            new = _coconut_sentinel  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #63 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_match_args[0]  #63 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[1]  #63 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #63 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_temp_9[0]  #63 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_9[1]  #63 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #63 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_10[0]  #63 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_10[1]  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_3 = True  #63 (line in Coconut source)
        if _coconut_match_check_3:  #63 (line in Coconut source)
            old = _coconut_match_set_name_old  #63 (line in Coconut source)
            before = _coconut_match_set_name_before  #63 (line in Coconut source)
            now = _coconut_match_set_name_now  #63 (line in Coconut source)
            new = _coconut_match_set_name_new  #63 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #63 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (old, ((before, now), new)) => old if old is not None and before == now else new),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
        if _coconut_match_check_3 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def (old, ((before, now), new)) => old if old is not None and before == now else new),', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
        return old if old is not None and before == now else new  #64 (line in Coconut source)

_rate: Mealy[_Input, float] = (liftA2)(lambda done, rate: rate if done else 1.0, _built, _scanned(  #63 (line in Coconut source)
    (((lambda old, _coconut_lambda_arg_1: ([(old if old is not None and before == now else new) for [_coconut_lambda_arg_1_0, new] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [before, now] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #64 (line in Coconut source)
    None,  #65 (line in Coconut source)
    liftA2(lambda x, y: (x, y), _with_last(0.0, _built), _decay(1.2, _built, _seconds))))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


def _average(progress: Progress, recent: float) -> float:  #70 (line in Coconut source)
    """How long a rule that has never run will take, from those that have."""  #71 (line in Coconut source)
    _coconut_where_known_0 = progress.countTodo - progress.timeTodo[1]  #75 (line in Coconut source)


    return (  #72 (line in Coconut source)
        lambda total: total / (progress.countBuilt + _coconut_where_known_0) if progress.countBuilt + _coconut_where_known_0 else 0.0)(  #74 (line in Coconut source)
        (progress.countBuilt * recent if progress.countBuilt else 0.0) + (  #72 (line in Coconut source)
        progress.timeTodo[0] if _coconut_where_known_0 else 0.0))  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_average)  #70 (line in Coconut source)


def _todo_time(progress: Progress, recent: float) -> float:  #78 (line in Coconut source)
    return progress.timeTodo[0] + progress.timeTodo[1] * _average(progress, recent)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_todo_time)  #78 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(float(progress.countBuilt)) for [_coconut_wildcard, progress] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #85 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #82 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        _coconut_match_check_4 = False  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_match_set_name_progress = _coconut_sentinel  #82 (line in Coconut source)
            progress = _coconut_sentinel  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if _coconut_match_args_len == 1:  #82 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #82 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #82 (line in Coconut source)
                _coconut_match_set_name_progress = _coconut_match_temp_11[1]  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_4 = True  #82 (line in Coconut source)
        if _coconut_match_check_4:  #82 (line in Coconut source)
            progress = _coconut_match_set_name_progress  #82 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #82 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_decay(10.0, _built, _of(def ((_, progress)) => float(progress.countBuilt))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)
        if _coconut_match_check_4 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('_decay(10.0, _built, _of(def ((_, progress)) => float(progress.countBuilt))),', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
        return float(progress.countBuilt)  #85 (line in Coconut source)

_todo: Mealy[_Input, float] = liftA2(  #82 (line in Coconut source)
    _todo_time,  #83 (line in Coconut source)
    _progress,  #84 (line in Coconut source)
    _decay(10.0, _built, _of(((lambda _coconut_lambda_arg_0: ([(float(progress.countBuilt)) for [_coconut_wildcard, progress] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


def _prediction(done: float, todo: float, rate: float) -> (_coconut.typing.Tuple[float, float]):  #89 (line in Coconut source)
    return (_ratio(todo, rate), 100 * _ratio(done, done + todo) if done else 0.0)  #90 (line in Coconut source)


#: how many seconds are left, and what percentage is done
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prediction)  #89 (line in Coconut source)


predicted: Mealy[_Input, (_coconut.typing.Tuple[float, float])] = liftA3(_prediction, _built, _todo, _rate)  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


def _minutes(seconds: int) -> str:  #97 (line in Coconut source)
    return f"{seconds // 60}m{seconds % 60:02}s" if seconds >= 60 else f"{seconds}s"  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_minutes)  #97 (line in Coconut source)


def formatMessage(seconds: float, percent: float) -> str:  #100 (line in Coconut source)
    """
    formatMessage :: Double -> Double -> String
    """  #103 (line in Coconut source)
    _coconut_where_left_0 = _minutes(_math.ceil(seconds)) if _math.isfinite(seconds) and seconds >= 0 else "??s"  #105 (line in Coconut source)
    _coconut_where_done_0 = _math.floor(percent) if 0 <= percent <= 100 else "??"  #106 (line in Coconut source)


    return f"{_coconut_where_left_0} ({_coconut_where_done_0}%)"  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatMessage)  #100 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def progressDisplay(period: float, display: _coconut.typing.Callable[[str], IO[Unit]], progress: IO[Progress]) -> IO[Unit]:  #109 (line in Coconut source)
    """
    progressDisplay :: Double -> (String -> IO ()) -> IO Progress -> IO ()
    -- for shakeProgress: displays a message every period seconds, such as
    --  "Running for 12s [40/90], predicted 15s (44%)"
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of((bind))((seqM)(display("Starting..."), offsetTime), (lambda time:  #115 (line in Coconut source)
        ((finally_)(  #117 (line in Coconut source)
        _display_all(period, display, progress, time, predicted),  #116 (line in Coconut source)
        ((bind)(time, (lambda total: display(f"Finished in {showDuration(total)}"))))))))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progressDisplay)  #109 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _display_all(  #121 (line in Coconut source)
    period: float,  #122 (line in Coconut source)
    display: _coconut.typing.Callable[[str], IO[Unit]],  #123 (line in Coconut source)
    progress: IO[Progress],  #124 (line in Coconut source)
    time: IO[float],  #125 (line in Coconut source)
    prediction: Mealy[_Input, (_coconut.typing.Tuple[float, float])],  #126 (line in Coconut source)
    ) -> IO[Unit]:  #127 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)((seqM)(sleep(period), progress), (lambda now: (bind)(time, (lambda seconds: _display_one(  #128 (line in Coconut source)
        display, now, seconds, prediction.runMealy((seconds, now))))))),  #129 (line in Coconut source)
        (lambda rest: _display_all(period, display, progress, time, rest)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_display_all)  #121 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _display_one(  #133 (line in Coconut source)
    display: _coconut.typing.Callable[[str], IO[Unit]], now: Progress, seconds: float, prediction: (_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), T.Any])  #134 (line in Coconut source)
    ) -> IO[T.Any]:  #135 (line in Coconut source)
    _coconut_where_done_1 = now.countSkipped + now.countBuilt  #140 (line in Coconut source)
    _coconut_where_total_0 = _coconut_where_done_1 + now.countUnknown + now.countTodo  #141 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda _: prediction[1], display(  #136 (line in Coconut source)
        f"Running for {_minutes(int(seconds))} [{_coconut_where_done_1}/{_coconut_where_total_0}], predicted {formatMessage(*prediction[0])}"  #137 (line in Coconut source)
        + maybe("", (_coconut_left_section(_coconut.operator.add, ", Failure! ")), now.isFailure)))  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_display_one)  #133 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def progressTitlebar(title: str) -> IO[Unit]:  #144 (line in Coconut source)
    """
    progressTitlebar :: String -> IO ()
    -- sets the terminal's title, if there is one
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), IO(lambda: _sys.stdout.write(f"\x1b]0;{title}\x07") if _sys.stdout.isatty() else 0))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progressTitlebar)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def progressSimple(progress: IO[Progress]) -> IO[Unit]:  #152 (line in Coconut source)
    """
    progressSimple :: IO Progress -> IO ()
    -- for shakeProgress: shows the progress in the terminal's title
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(progressDisplay)(5.0, progressTitlebar, progress)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progressSimple)  #152 (line in Coconut source)


__all__ = [  #160 (line in Coconut source)
    "predicted",  #161 (line in Coconut source)
    "formatMessage",  #162 (line in Coconut source)
    "progressDisplay",  #163 (line in Coconut source)
    "progressTitlebar",  #164 (line in Coconut source)
    "progressSimple"]  #165 (line in Coconut source)
