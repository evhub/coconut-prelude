#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6fa3a0e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/FRP/Yampa/Switches.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
FRP.Yampa.Switches: changing from one signal function to another.

switch runs a signal function until its event happens, and then the one that
it makes from what's in the event, starting with the same input:

    # falls until it hits the ground, and then bounces up again
    def bouncing(height, speed) =
        switch(falling(height, speed) &&& hits, ((h, v)) => bouncing(0, -0.8 * v))

The names say what's different: a function that starts with d is delayed (its
output at the moment of the event is still the old one's), r is recurring
(new signal functions come in with the input), k gets the old signal function
too, as it was then, and p is for a whole collection of them, which can each
get the same input (B, for broadcast), an element of a list (Z, for zip), or
what a function gives them.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.FRP.Yampa.Basic import changingFirstInput  #22 (line in Coconut source)
from prelude.FRP.Yampa.Event import Event  #23 (line in Coconut source)
from prelude.FRP.Yampa.Event import MaybeEvent  #23 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEventSnd  #23 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import AnySF  #24 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import asSF  #24 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import frozen  #24 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import SF  #24 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import Step  #24 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #27 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def switch(  #27 (line in Coconut source)
    sf: AnySF[_coconut_typevar_A_0, (_coconut.typing.Tuple[_coconut_typevar_B_0, MaybeEvent[_coconut_typevar_C_0]])],  #28 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_C_0], AnySF[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #29 (line in Coconut source)
    ) -> SF[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #30 (line in Coconut source)
    """
    switch :: SF a (b, Event c) -> (c -> SF a b) -> SF a b
    -- sf until its event, and then func's
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(SF)(_coconut_partial(_switching, False, _starting(sf), func, 0))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch)  #27 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def dSwitch(  #38 (line in Coconut source)
    sf: AnySF[_coconut_typevar_A_1, (_coconut.typing.Tuple[_coconut_typevar_B_1, MaybeEvent[_coconut_typevar_C_1]])],  #39 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_C_1], AnySF[_coconut_typevar_A_1, _coconut_typevar_B_1]]  #40 (line in Coconut source)
    ) -> SF[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #41 (line in Coconut source)
    """
    dSwitch :: SF a (b, Event c) -> (c -> SF a b) -> SF a b
    -- switch, whose output at the event is still sf's
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(SF)(_coconut_partial(_switching, True, _starting(sf), func, 0))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dSwitch)  #38 (line in Coconut source)


def _starting(sf: T.Any) -> Step:  #49 (line in Coconut source)
    """Starting a signal function, as a step."""  #50 (line in Coconut source)
    return lambda _, x: asSF(sf).sfTF(x)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting)  #49 (line in Coconut source)


def _switching(  #54 (line in Coconut source)
    delayed: bool,  #55 (line in Coconut source)
    step: Step,  #56 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #57 (line in Coconut source)
    dt: float,  #58 (line in Coconut source)
    x: T.Any  #59 (line in Coconut source)
    ) -> T.Any:  #60 (line in Coconut source)
    (y, happened), after = step(dt, x)  #61 (line in Coconut source)
    if not (isinstance)(happened, Event):  #62 (line in Coconut source)
        return (y, _coconut_partial(_switching, delayed, after, func))  #63 (line in Coconut source)
    started = asSF(func(happened.x)).sfTF(x)  #64 (line in Coconut source)
    return (y, started[1]) if delayed else started  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_switching)  #54 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _first(sf: T.Any) -> T.Any:  #68 (line in Coconut source)
    return _coconut_tail_call_of(asSF(sf).__first__)()  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #68 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def rSwitch(sf: AnySF[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> SF[(_coconut.typing.Tuple[_coconut_typevar_A_2, MaybeEvent[SF[_coconut_typevar_A_2, _coconut_typevar_B_2]]]), _coconut_typevar_B_2]:  #71 (line in Coconut source)
    """
    rSwitch :: SF a b -> SF (a, Event (SF a b)) b
    -- a signal function that can be replaced by one from an event
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(switch)(_first(sf), lambda new: changingFirstInput(noEventSnd, rSwitch(new)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rSwitch)  #71 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def drSwitch(sf: AnySF[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> SF[(_coconut.typing.Tuple[_coconut_typevar_A_3, MaybeEvent[SF[_coconut_typevar_A_3, _coconut_typevar_B_3]]]), _coconut_typevar_B_3]:  #79 (line in Coconut source)
    """
    drSwitch :: SF a b -> SF (a, Event (SF a b)) b
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(dSwitch)(_first(sf), lambda new: changingFirstInput(noEventSnd, drSwitch(new)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drSwitch)  #79 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def kSwitch(  #86 (line in Coconut source)
    sf: AnySF[_coconut_typevar_A_4, _coconut_typevar_B_4],  #87 (line in Coconut source)
    events: AnySF[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_4]), MaybeEvent[_coconut_typevar_C_2]],  #88 (line in Coconut source)
    func: _coconut.typing.Callable[[SF[_coconut_typevar_A_4, _coconut_typevar_B_4], _coconut_typevar_C_2], SF[_coconut_typevar_A_4, _coconut_typevar_B_4]]  #89 (line in Coconut source)
    ) -> SF[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #90 (line in Coconut source)
    """
    kSwitch :: SF a b -> SF (a, b) (Event c) -> (SF a b -> c -> SF a b) -> SF a b
    -- events sees sf's input and output, and func gets sf as it is by then,
    --  to go on with
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(SF)(_coconut_partial(_continuing, False, _starting(sf), _starting(events), func, 0))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kSwitch)  #86 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def dkSwitch(  #99 (line in Coconut source)
    sf: AnySF[_coconut_typevar_A_5, _coconut_typevar_B_5],  #100 (line in Coconut source)
    events: AnySF[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_5]), MaybeEvent[_coconut_typevar_C_3]],  #101 (line in Coconut source)
    func: _coconut.typing.Callable[[SF[_coconut_typevar_A_5, _coconut_typevar_B_5], _coconut_typevar_C_3], SF[_coconut_typevar_A_5, _coconut_typevar_B_5]]  #102 (line in Coconut source)
    ) -> SF[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #103 (line in Coconut source)
    """
    dkSwitch :: SF a b -> SF (a, b) (Event c) -> (SF a b -> c -> SF a b) -> SF a b
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(SF)(_coconut_partial(_continuing, True, _starting(sf), _starting(events), func, 0))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dkSwitch)  #99 (line in Coconut source)


def _continuing(  #110 (line in Coconut source)
    delayed: bool,  #111 (line in Coconut source)
    step: Step,  #112 (line in Coconut source)
    events: Step,  #113 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #114 (line in Coconut source)
    dt: float,  #115 (line in Coconut source)
    x: T.Any  #116 (line in Coconut source)
    ) -> T.Any:  #117 (line in Coconut source)
    y, after = step(dt, x)  #118 (line in Coconut source)
    happened, events_after = events(dt, (x, y))  #119 (line in Coconut source)
    if not (isinstance)(happened, Event):  #120 (line in Coconut source)
        return (y, _coconut_partial(_continuing, delayed, after, events_after, func))  #121 (line in Coconut source)
    started = asSF(func(frozen(step, dt), happened.x)).sfTF(x)  #122 (line in Coconut source)
    return (y, started[1]) if delayed else started  #123 (line in Coconut source)


# many at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continuing)  #110 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _broadcast(x: T.Any, sfs: T.Any) -> T.Any:  #129 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda sf: (x, sf), sfs)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_broadcast)  #129 (line in Coconut source)


def _zipped(xs: T.Any, sfs: T.Any) -> T.Any:  #132 (line in Coconut source)
    if len(xs) < len(sfs):  #133 (line in Coconut source)
        raise ValueError(  #134 (line in Coconut source)
            f"Input list too short: {len(sfs)} signal functions, but {len(xs)} inputs.")  #135 (line in Coconut source)
    return list(zip(xs, sfs))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zipped)  #132 (line in Coconut source)


def _run_all(  #140 (line in Coconut source)
    route: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #141 (line in Coconut source)
    steps: T.Any,  #142 (line in Coconut source)
    dt: float,  #143 (line in Coconut source)
    x: T.Any) -> (  #144 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #145 (line in Coconut source)
    """The outputs, and the next steps, of a collection of steps, each with the input that route gives it."""  #146 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(step(dt, y)) for [y, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #147 (line in Coconut source)
    else:  #147 (line in Coconut source)
        @_coconut_tco  #147 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #147 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #147 (line in Coconut source)
                y = _coconut_sentinel  #147 (line in Coconut source)
                step = _coconut_sentinel  #147 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #147 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, step),)', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #147 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #147 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, step),)', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[0]  #147 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_match_temp_0[1]  #147 (line in Coconut source)
            if _coconut_match_kwargs:  #147 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, step),)', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
            y = _coconut_match_set_name_y  #147 (line in Coconut source)
            step = _coconut_match_set_name_step  #147 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #147 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, step),)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
            return _coconut_tail_call_of(step)(dt, y)  #147 (line in Coconut source)

    results = fmap((((lambda _coconut_lambda_arg_0: ([(step(dt, y)) for [y, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), route(x, steps))  #147 (line in Coconut source)
    return (fmap(_coconut.operator.itemgetter((0)), results), fmap(_coconut.operator.itemgetter((1)), results))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #140 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def par(route: _coconut.typing.Callable[[T.Any, T.Any], T.Any], sfs: T.Any) -> SF[T.Any, T.Any]:  #151 (line in Coconut source)
    """
    par :: Functor col => (forall sf. a -> col sf -> col (b, sf)) -> col (SF b c) -> SF a (col c)
    -- all of the signal functions in a collection, where route puts an input
    --  beside each one
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(SF)(_coconut_partial(_all_of, route, fmap(_starting, sfs), 0))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(par)  #151 (line in Coconut source)


def _all_of(route: _coconut.typing.Callable[[T.Any, T.Any], T.Any], steps: T.Any, dt: float, x: T.Any) -> T.Any:  #160 (line in Coconut source)
    ys, after = _run_all(route, steps, dt, x)  #161 (line in Coconut source)
    return (ys, _coconut_partial(_all_of, route, after))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def pSwitch(  #165 (line in Coconut source)
    route: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #166 (line in Coconut source)
    sfs: T.Any,  #167 (line in Coconut source)
    events: AnySF[T.Any, T.Any],  #168 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], SF[T.Any, T.Any]]  #169 (line in Coconut source)
    ) -> SF[T.Any, T.Any]:  #170 (line in Coconut source)
    """
    pSwitch
        :: Functor col => (forall sf. a -> col sf -> col (b, sf)) -> col (SF b c) -> SF (a, col c) (Event d)
        -> (col (SF b c) -> d -> SF a (col c)) -> SF a (col c)
    -- par, until an event. func gets the signal functions as they are by
    --  then, so it can add some, or take some out
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(SF)(_coconut_partial(_all_until, False, route, fmap(_starting, sfs), _starting(events), func, 0))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pSwitch)  #165 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def dpSwitch(  #181 (line in Coconut source)
    route: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #182 (line in Coconut source)
    sfs: T.Any,  #183 (line in Coconut source)
    events: AnySF[T.Any, T.Any],  #184 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], SF[T.Any, T.Any]]  #185 (line in Coconut source)
    ) -> SF[T.Any, T.Any]:  #186 (line in Coconut source)
    """
    dpSwitch
        :: Functor col => (forall sf. a -> col sf -> col (b, sf)) -> col (SF b c) -> SF (a, col c) (Event d)
        -> (col (SF b c) -> d -> SF a (col c)) -> SF a (col c)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(SF)(_coconut_partial(_all_until, True, route, fmap(_starting, sfs), _starting(events), func, 0))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dpSwitch)  #181 (line in Coconut source)


def _all_until(  #195 (line in Coconut source)
    delayed: bool,  #196 (line in Coconut source)
    route: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #197 (line in Coconut source)
    steps: T.Any,  #198 (line in Coconut source)
    events: Step,  #199 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #200 (line in Coconut source)
    dt: float,  #201 (line in Coconut source)
    x: T.Any  #202 (line in Coconut source)
    ) -> T.Any:  #203 (line in Coconut source)
    ys, after = _run_all(route, steps, dt, x)  #204 (line in Coconut source)
    happened, events_after = events(dt, (x, ys))  #205 (line in Coconut source)
    if not (isinstance)(happened, Event):  #206 (line in Coconut source)
        return (ys, _coconut_partial(_all_until, delayed, route, after, events_after, func))  #207 (line in Coconut source)
    started = asSF(func(fmap(_coconut_complex_partial(frozen, {1: dt}, 2, ()), steps), happened.x)).sfTF(x)  #208 (line in Coconut source)
    return (ys, started[1]) if delayed else started  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_until)  #195 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def rpSwitch(route: _coconut.typing.Callable[[T.Any, T.Any], T.Any], sfs: T.Any) -> SF[T.Any, T.Any]:  #212 (line in Coconut source)
    """
    rpSwitch
        :: Functor col => (forall sf. a -> col sf -> col (b, sf)) -> col (SF b c)
        -> SF (a, Event (col (SF b c) -> col (SF b c))) (col c)
    -- par, where the input can have an event with a function that changes
    --  the collection
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(pSwitch)((lambda pair, now: route(pair[0], now)), sfs, _changes, lambda now, change:  #220 (line in Coconut source)
        changingFirstInput(noEventSnd, rpSwitch(route, change(now))))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpSwitch)  #212 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def drpSwitch(route: _coconut.typing.Callable[[T.Any, T.Any], T.Any], sfs: T.Any) -> SF[T.Any, T.Any]:  #224 (line in Coconut source)
    """
    drpSwitch
        :: Functor col => (forall sf. a -> col sf -> col (b, sf)) -> col (SF b c)
        -> SF (a, Event (col (SF b c) -> col (SF b c))) (col c)
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(dpSwitch)((lambda pair, now: route(pair[0], now)), sfs, _changes, lambda now, change:  #230 (line in Coconut source)
        changingFirstInput(noEventSnd, drpSwitch(route, change(now))))  #231 (line in Coconut source)


# (the event in the input, from the input and the output)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(drpSwitch)  #224 (line in Coconut source)


_changes: SF[T.Any, T.Any] = SF.__arr__(lambda pair: pair[0][1])  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)


#: parB :: Functor col => col (SF a b) -> SF a (col b)
#: -- all of them, with the same input
parB: _coconut.typing.Callable[[T.Any], SF[T.Any, T.Any]] = _coconut_partial(par, _broadcast)  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)

#: pSwitchB :: Functor col => col (SF a b) -> SF (a, col b) (Event c) -> (col (SF a b) -> c -> SF a (col b)) -> SF a (col b)
pSwitchB = _coconut_partial(pSwitch, _broadcast)  #243 (line in Coconut source)

#: dpSwitchB :: Functor col => col (SF a b) -> SF (a, col b) (Event c) -> (col (SF a b) -> c -> SF a (col b)) -> SF a (col b)
dpSwitchB = _coconut_partial(dpSwitch, _broadcast)  #246 (line in Coconut source)

#: rpSwitchB :: Functor col => col (SF a b) -> SF (a, Event (col (SF a b) -> col (SF a b))) (col b)
rpSwitchB = _coconut_partial(rpSwitch, _broadcast)  #249 (line in Coconut source)

#: drpSwitchB :: Functor col => col (SF a b) -> SF (a, Event (col (SF a b) -> col (SF a b))) (col b)
drpSwitchB = _coconut_partial(drpSwitch, _broadcast)  #252 (line in Coconut source)

#: parZ :: [SF a b] -> SF [a] [b]
#: -- each with its own input
parZ: _coconut.typing.Callable[[T.Any], SF[T.Any, T.Any]] = _coconut_partial(par, _zipped)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)

#: pSwitchZ :: [SF a b] -> SF ([a], [b]) (Event c) -> ([SF a b] -> c -> SF [a] [b]) -> SF [a] [b]
pSwitchZ = _coconut_partial(pSwitch, _zipped)  #259 (line in Coconut source)

#: dpSwitchZ :: [SF a b] -> SF ([a], [b]) (Event c) -> ([SF a b] -> c -> SF [a] [b]) -> SF [a] [b]
dpSwitchZ = _coconut_partial(dpSwitch, _zipped)  #262 (line in Coconut source)

#: rpSwitchZ :: [SF a b] -> SF ([a], Event ([SF a b] -> [SF a b])) [b]
rpSwitchZ = _coconut_partial(rpSwitch, _zipped)  #265 (line in Coconut source)

#: drpSwitchZ :: [SF a b] -> SF ([a], Event ([SF a b] -> [SF a b])) [b]
drpSwitchZ = _coconut_partial(drpSwitch, _zipped)  #268 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #271 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def parC(sf: AnySF[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> SF[_coconut.typing.Sequence[_coconut_typevar_A_6], T.List[_coconut_typevar_B_6]]:  #271 (line in Coconut source)
    """
    parC :: SF a b -> SF [a] [b]
    -- a copy of sf for each element of the first input
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(SF)(lambda xs: parZ([sf,] * len(xs)).sfTF(xs))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parC)  #271 (line in Coconut source)


__all__ = [  #279 (line in Coconut source)
    "switch",  #280 (line in Coconut source)
    "dSwitch",  #281 (line in Coconut source)
    "rSwitch",  #282 (line in Coconut source)
    "drSwitch",  #283 (line in Coconut source)
    "kSwitch",  #284 (line in Coconut source)
    "dkSwitch",  #285 (line in Coconut source)
    "par",  #286 (line in Coconut source)
    "pSwitch",  #287 (line in Coconut source)
    "dpSwitch",  #288 (line in Coconut source)
    "rpSwitch",  #289 (line in Coconut source)
    "drpSwitch",  #290 (line in Coconut source)
    "parB",  #291 (line in Coconut source)
    "pSwitchB",  #292 (line in Coconut source)
    "dpSwitchB",  #293 (line in Coconut source)
    "rpSwitchB",  #294 (line in Coconut source)
    "drpSwitchB",  #295 (line in Coconut source)
    "parZ",  #296 (line in Coconut source)
    "pSwitchZ",  #297 (line in Coconut source)
    "dpSwitchZ",  #298 (line in Coconut source)
    "rpSwitchZ",  #299 (line in Coconut source)
    "drpSwitchZ",  #300 (line in Coconut source)
    "parC"]  #301 (line in Coconut source)
