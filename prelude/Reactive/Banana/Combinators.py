#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd14f83d4

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Reactive/Banana/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Reactive.Banana.Combinators: making events and behaviors from others.

In Haskell, events and behaviors that depend on each other are written with
mdo. Here, laterE and laterB stand for one that's defined further down:

    @do
    async def vending(eCoin: Event[int]) -> Moment[Event[str]]:
        bLeft = await accumB(50, unions([
            fmap(const((.-10)), eCoin),
            fmap(const(const(50)), laterE(() => eSold)),
        ]))
        eSold = whenE(fmap((.<=10), bLeft), eCoin)
        return pure(fmap(const("juice"), eSold))

An event can only depend on itself by way of a behavior, whose value at the
moment of an event is still the one from before it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.do_notation import do  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.io import unIO  #24 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Data.These import That  #26 (line in Coconut source)
from prelude.Data.These import These  #26 (line in Coconut source)
from prelude.Data.These import This  #26 (line in Coconut source)
from prelude.Reactive.Banana.Types import Behavior  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Event  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Latch  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Moment  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Network  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Step  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import asMoment  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import atStep  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import liftMoment  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import never  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import newLatch  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import runMoment  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import _both  # NOQA (re-exported)  #27 (line in Coconut source)



# Events and behaviors that are defined further down:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)

@_coconut_tco  #40 (line in Coconut source)
def laterE(event: _coconut.typing.Callable[[], Event[_coconut_typevar_A_0]]) -> Event[_coconut_typevar_A_0]:  #39 (line in Coconut source)
    """An event that's defined further down: laterE(() => e)."""  #40 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event().at(step))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laterE)  #39 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def laterB(behavior: _coconut.typing.Callable[[], Behavior[_coconut_typevar_A_1]]) -> Behavior[_coconut_typevar_A_1]:  #44 (line in Coconut source)
    """A behavior that's defined further down: laterB(() => b)."""  #45 (line in Coconut source)
    return _coconut_tail_call_of(Behavior)(lambda step: behavior().at(step), laterE(lambda: behavior().changed))  #46 (line in Coconut source)


# First-order:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laterB)  #44 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def unionWith(func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], _coconut_typevar_A_2], one: Event[_coconut_typevar_A_2], other: Event[_coconut_typevar_A_2]) -> Event[_coconut_typevar_A_2]:  #52 (line in Coconut source)
    """
    unionWith :: (a -> a -> a) -> Event a -> Event a -> Event a
    -- both events, with func for the values of what happens at the same time
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: _both(func, one.at(step), other.at(step)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #52 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def mergeWith(  #60 (line in Coconut source)
    this: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_C_0],  #61 (line in Coconut source)
    that: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0],  #62 (line in Coconut source)
    these: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_0], _coconut_typevar_C_0],  #63 (line in Coconut source)
    one: Event[_coconut_typevar_A_3],  #64 (line in Coconut source)
    other: Event[_coconut_typevar_B_0]  #65 (line in Coconut source)
    ) -> Event[_coconut_typevar_C_0]:  #66 (line in Coconut source)
    """
    mergeWith :: (a -> c) -> (b -> c) -> (a -> b -> c) -> Event a -> Event b -> Event c
    -- both events, with a function for when only the first occurs, only the second, and both
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: _merging(this, that, these, one.at(step), other.at(step)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeWith)  #60 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #74 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #74 (line in Coconut source)
    _coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _merging(this: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_C_1], that: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_1], these: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_1], _coconut_typevar_C_1], x: Maybe[_coconut_typevar_A_4], y: Maybe[_coconut_typevar_B_1]) -> Maybe[_coconut_typevar_C_1]:  #74 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #82 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #82 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #82 (line in Coconut source)
            return Just(these(_coconut_case_x_0, _coconut_case_y_0))  #82 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #83 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #83 (line in Coconut source)
            return Just(this(_coconut_case_x_1))  #83 (line in Coconut source)
        if _coconut.isinstance(y, Just):  #84 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #84 (line in Coconut source)
            return Just(that(_coconut_case_y_1))  #84 (line in Coconut source)
        return nothing  #85 (line in Coconut source)


else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('5 this, that, these, x, y')  #74 (line in Coconut source)
    def _merging(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("these" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_set_name_these = _coconut_match_args[2]  #82 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #82 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[4]  #82 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.isinstance(_coconut_match_temp_1, Just)):  #82 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #82 (line in Coconut source)
                        _coconut_match_check_0 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                these = _coconut_match_set_name_these  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                y = _coconut_match_set_name_y  #82 (line in Coconut source)

                return _coconut_tail_call_of(Just)(these(x, y))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("this" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_set_name_this = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just):  #83 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                this = _coconut_match_set_name_this  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return _coconut_tail_call_of(Just)(this(x))  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("that" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                _coconut_match_set_name_that = _coconut_match_args[1]  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #84 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #84 (line in Coconut source)
                        _coconut_match_check_0 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                that = _coconut_match_set_name_that  #84 (line in Coconut source)
                y = _coconut_match_set_name_y  #84 (line in Coconut source)

                return _coconut_tail_call_of(Just)(that(y))  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 5:  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)

                return nothing  #85 (line in Coconut source)



        if not _coconut_match_check_0:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merging[A, B, C]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #74 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def merge(one: Event[_coconut_typevar_A_5], other: Event[_coconut_typevar_B_2]) -> Event[These[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #88 (line in Coconut source)
    """
    merge :: Event a -> Event b -> Event (These a b)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(mergeWith)(This, That, These, one, other)  # type: ignore  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #88 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def filterJust(event: Event[Maybe[_coconut_typevar_A_6]]) -> Event[_coconut_typevar_A_6]:  #95 (line in Coconut source)
    """
    filterJust :: Event (Maybe a) -> Event a
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event.at(step).__bind__(ident))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterJust)  #95 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def filterE(keep: _coconut.typing.Callable[[_coconut_typevar_A_7], bool], event: Event[_coconut_typevar_A_7]) -> Event[_coconut_typevar_A_7]:  #102 (line in Coconut source)
    """
    filterE :: (a -> Bool) -> Event a -> Event a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(filterJust)(event.__fmap__(lambda x: Just(x) if keep(x) else nothing))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterE)  #102 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def apply(behavior: Behavior[_coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_3]], event: Event[_coconut_typevar_A_8]) -> Event[_coconut_typevar_B_3]:  #109 (line in Coconut source)
    """
    apply :: Behavior (a -> b) -> Event a -> Event b
    -- the event's values, changed by the function that the behavior is then
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event.at(step).__fmap__(lambda x: behavior.at(step)(x)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _coconut_op_U3c_U40_U3e(behavior: Behavior[T.Any], event: Event[T.Any]) -> Event[T.Any]:  #117 (line in Coconut source)
    """
    (<@>) :: Behavior (a -> b) -> Event a -> Event b
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(apply)(behavior, event)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U40_U3e)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _coconut_op_U3c_U40(behavior: Behavior[T.Any], event: Event[T.Any]) -> Event[T.Any]:  #124 (line in Coconut source)
    """
    (<@) :: Behavior b -> Event a -> Event b
    -- what the behavior is, whenever the event occurs
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event.at(step).__fmap__(lambda _: behavior.at(step)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U40)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _coconut_op_U40_U3e(event: Event[T.Any], behavior: Behavior[T.Any]) -> Event[T.Any]:  #132 (line in Coconut source)
    """
    (@>) :: Event a -> Behavior b -> Event b
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U40))(behavior, event)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3e)  #132 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def filterApply(keep: Behavior[_coconut.typing.Callable[[_coconut_typevar_A_9], bool]], event: Event[_coconut_typevar_A_9]) -> Event[_coconut_typevar_A_9]:  #139 (line in Coconut source)
    """
    filterApply :: Behavior (a -> Bool) -> Event a -> Event a
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(filterJust)(apply(keep.__fmap__(lambda ok: lambda x: Just(x) if ok(x) else nothing), event))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterApply)  #139 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def whenE(on: Behavior[bool], event: Event[_coconut_typevar_A_10]) -> Event[_coconut_typevar_A_10]:  #146 (line in Coconut source)
    """
    whenE :: Behavior Bool -> Event a -> Event a
    -- the event, but only while the behavior is True
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(filterApply)(on.__fmap__(const), event)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenE)  #146 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #154 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #154 (line in Coconut source)

def split(event: Event[Either[_coconut_typevar_A_11, _coconut_typevar_B_4]]) -> (_coconut.typing.Tuple[Event[_coconut_typevar_A_11], Event[_coconut_typevar_B_4]]):  #154 (line in Coconut source)
    """
    split :: Event (Either a b) -> (Event a, Event b)
    """  #157 (line in Coconut source)
    return (  #158 (line in Coconut source)
        filterJust(event.__fmap__(lambda x: Just(x.x) if (isinstance)(x, Left) else nothing)),  #159 (line in Coconut source)
        filterJust(event.__fmap__(lambda x: Just(x.x) if (isinstance)(x, Right) else nothing)))  #160 (line in Coconut source)


# Accumulation:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #154 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def stepper(initial: _coconut_typevar_A_12, event: Event[_coconut_typevar_A_12]) -> Moment[Behavior[_coconut_typevar_A_12]]:  #167 (line in Coconut source)
    """
    stepper :: MonadMoment m => a -> Event a -> m (Behavior a)
    -- the last value of the event; when it occurs, the behavior is still the value from before
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda latch: Behavior(lambda _: latch.value, event), newLatch(initial, event.at))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepper)  #167 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def accumE(initial: _coconut_typevar_A_13, event: Event[_coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_A_13]]) -> Moment[Event[_coconut_typevar_A_13]]:  #175 (line in Coconut source)
    """
    accumE :: MonadMoment m => a -> Event (a -> a) -> m (Event a)
    -- the event's functions, applied to the value from the last time
    """  #179 (line in Coconut source)

    def accumulating(step: Step) -> Event[_coconut_typevar_A_13]:  #181 (line in Coconut source)
        accumulated: Event[_coconut_typevar_A_13] = Event(  #182 (line in Coconut source)
            lambda now: event.at(now).__fmap__(lambda func: func(latch.value)))  #183 (line in Coconut source)
        latch = Latch(initial, accumulated.at)  #185 (line in Coconut source)
        step.network.remember(latch)  #186 (line in Coconut source)
        return accumulated  #187 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumulating, None, lambda: {"Step": lambda: Step, "Event": lambda: Event, "_coconut_typevar_A_13": lambda: _coconut_typevar_A_13})  #181 (line in Coconut source)


    return _coconut_tail_call_of(atStep)(accumulating)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumE)  #175 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #193 (line in Coconut source)

@do  #192 (line in Coconut source)
async def accumB(initial: _coconut_typevar_A_14, event: Event[_coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_A_14]]) -> Moment[Behavior[_coconut_typevar_A_14]]:  #193 (line in Coconut source)
    """
    accumB :: MonadMoment m => a -> Event (a -> a) -> m (Behavior a)
    -- accumB(0, fmap(const((.+1)), e)) is how often e has occurred
    """  #197 (line in Coconut source)
    accumulated = await accumE(initial, event)  #198 (line in Coconut source)
    return stepper(initial, accumulated)  #199 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumB)  #192 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #203 (line in Coconut source)

@do  #202 (line in Coconut source)
async def mapAccum(  #203 (line in Coconut source)
    initial: _coconut_typevar_S_0,  #204 (line in Coconut source)
    event: Event[_coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut_typevar_S_0])]]  #205 (line in Coconut source)
    ) -> Moment[(_coconut.typing.Tuple[Event[_coconut_typevar_A_15], Behavior[_coconut_typevar_S_0]])]:  #206 (line in Coconut source)
    """
    mapAccum :: MonadMoment m => acc -> Event (acc -> (x, acc)) -> m (Event x, Behavior acc)
    """  #209 (line in Coconut source)
    pairs = await accumE(  #210 (line in Coconut source)
        (T.cast(T.Any, None), initial), event.__fmap__(lambda func: lambda pair: func(pair[1])))  #211 (line in Coconut source)
    state = await stepper(initial, pairs.__fmap__(lambda pair: pair[1]))  #213 (line in Coconut source)
    return Moment.__pure__((pairs.__fmap__(lambda pair: pair[0]), state))  #214 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #202 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #217 (line in Coconut source)

def unions(events: _coconut.typing.Sequence[Event[_coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_A_16]]]) -> Event[_coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_A_16]]:  #217 (line in Coconut source)
    """
    unions :: [Event (a -> a)] -> Event (a -> a)
    -- for accumE and accumB; of those that occur at once, the last one's function is applied first
    """  #221 (line in Coconut source)
    return reduce(_coconut_lambda_partial(unionWith, lambda f, g: _coconut_forward_compose(g, f)), events) if events else never  #222 (line in Coconut source)


# Higher-order:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #217 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def valueB(behavior: Behavior[_coconut_typevar_A_17]) -> Moment[_coconut_typevar_A_17]:  #228 (line in Coconut source)
    """
    valueB :: MonadMoment m => Behavior a -> m a
    -- what the behavior is right now
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(behavior.at)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueB)  #228 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def valueBLater(behavior: Behavior[_coconut_typevar_A_18]) -> Moment[_coconut.typing.Callable[[], _coconut_typevar_A_18]]:  #236 (line in Coconut source)
    """
    valueBLater :: MonadMoment m => Behavior a -> m a
    -- what the behavior is right now, but only worked out when it's called,
    --  for behaviors that aren't defined yet
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: lambda: behavior.at(step))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueBLater)  #236 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def observeE(event: Event[Moment[_coconut_typevar_A_19]]) -> Event[_coconut_typevar_A_19]:  #245 (line in Coconut source)
    """
    observeE :: Event (Moment a) -> Event a
    -- the results of doing the event's values when they occur
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event.at(step).__fmap__(lambda m: unIO(runMoment(m, step))))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeE)  #245 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def switchE(event: Event[_coconut_typevar_A_20], events: Event[Event[_coconut_typevar_A_20]]) -> Moment[Event[_coconut_typevar_A_20]]:  #253 (line in Coconut source)
    """
    switchE :: MonadMoment m => Event a -> Event (Event a) -> m (Event a)
    -- event until events first occurs, and from then on the last of its values
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda latch: Event(lambda step: latch.value.at(step)), newLatch(event, events.at))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switchE)  #253 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #261 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def switchB(behavior: Behavior[_coconut_typevar_A_21], event: Event[Behavior[_coconut_typevar_A_21]]) -> Moment[Behavior[_coconut_typevar_A_21]]:  #261 (line in Coconut source)
    """
    switchB :: MonadMoment m => Behavior a -> Event (Behavior a) -> m (Behavior a)
    -- behavior until event first occurs, and from then on the last of its values
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda latch: Behavior(  #266 (line in Coconut source)
        lambda step: latch.value.at(step),  #267 (line in Coconut source)
        unionWith(lambda new, _: new, event, Event(lambda step: latch.value.changed.at(step)))),  #268 (line in Coconut source)
        newLatch(behavior, event.at))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switchB)  #261 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #273 (line in Coconut source)

@do  #272 (line in Coconut source)
async def once(event: Event[_coconut_typevar_A_22]) -> Moment[Event[_coconut_typevar_A_22]]:  #273 (line in Coconut source)
    """
    once :: MonadMoment m => Event a -> m (Event a)
    -- only the next time that the event occurs
    """  #277 (line in Coconut source)
    waiting = await stepper(True, event.__fmap__(const(False)))  #278 (line in Coconut source)
    return Moment.__pure__(whenE(waiting, event))  #279 (line in Coconut source)


# Running:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #272 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #285 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def interpret(  #285 (line in Coconut source)
    func: _coconut.typing.Callable[[Event[_coconut_typevar_A_23]], Moment[Event[_coconut_typevar_B_5]]],  #286 (line in Coconut source)
    inputs: _coconut.typing.Sequence[Maybe[_coconut_typevar_A_23]]  #287 (line in Coconut source)
    ) -> IO[T.List[Maybe[_coconut_typevar_B_5]]]:  #288 (line in Coconut source)
    """
    interpret :: (Event a -> Moment (Event b)) -> [Maybe a] -> IO [Maybe b]
    -- what comes out of an event for each thing that comes in (or doesn't), for testing
    """  #292 (line in Coconut source)

    def interpreting() -> T.List[Maybe[_coconut_typevar_B_5]]:  #294 (line in Coconut source)
        network = Network()  #295 (line in Coconut source)
        source = object()  #296 (line in Coconut source)
        incoming: Event[_coconut_typevar_A_23] = Event(  #297 (line in Coconut source)
            lambda step: Just(step.inputs[source]) if source in step.inputs else nothing)  #298 (line in Coconut source)
        result, _ = network.advance(  #300 (line in Coconut source)
            {}, lambda step: unIO(runMoment(asMoment(func(incoming)), step)))  #301 (line in Coconut source)
        return [  #303 (line in Coconut source)
            network.advance({source: x.x}, result.at)[0]  #304 (line in Coconut source)
            if (isinstance)(x, Just)  #305 (line in Coconut source)
            else nothing  #306 (line in Coconut source)
            for x in inputs]  #307 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpreting, None, lambda: {"T": lambda: T, "Maybe": lambda: Maybe, "_coconut_typevar_B_5": lambda: _coconut_typevar_B_5})  #294 (line in Coconut source)


    return _coconut_tail_call_of(IO)(interpreting)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpret)  #285 (line in Coconut source)


__all__ = [  #313 (line in Coconut source)
    "Event",  #314 (line in Coconut source)
    "Behavior",  #315 (line in Coconut source)
    "Moment",  #316 (line in Coconut source)
    "liftMoment",  #317 (line in Coconut source)
    "never", "_coconut_op_U3c_U40_U3e", "_coconut_op_U3c_U40", "_coconut_op_U40_U3e",  #318 (line in Coconut source)
    "laterE",  #322 (line in Coconut source)
    "laterB",  #323 (line in Coconut source)
    "unionWith",  #324 (line in Coconut source)
    "mergeWith",  #325 (line in Coconut source)
    "merge",  #326 (line in Coconut source)
    "filterJust",  #327 (line in Coconut source)
    "filterE",  #328 (line in Coconut source)
    "apply",  #329 (line in Coconut source)
    "filterApply",  #330 (line in Coconut source)
    "whenE",  #331 (line in Coconut source)
    "split",  #332 (line in Coconut source)
    "stepper",  #333 (line in Coconut source)
    "accumE",  #334 (line in Coconut source)
    "accumB",  #335 (line in Coconut source)
    "mapAccum",  #336 (line in Coconut source)
    "unions",  #337 (line in Coconut source)
    "valueB",  #338 (line in Coconut source)
    "valueBLater",  #339 (line in Coconut source)
    "observeE",  #340 (line in Coconut source)
    "switchE",  #341 (line in Coconut source)
    "switchB",  #342 (line in Coconut source)
    "once",  #343 (line in Coconut source)
    "interpret"]  #344 (line in Coconut source)
