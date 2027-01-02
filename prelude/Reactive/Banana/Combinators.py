#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2017689f

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
from prelude.base.types import fst  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import snd  #25 (line in Coconut source)
from prelude.Data.These import That  #26 (line in Coconut source)
from prelude.Data.These import These  #26 (line in Coconut source)
from prelude.Data.These import This  #26 (line in Coconut source)
from prelude.Reactive.Banana.Types import Behavior  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Event  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Latch  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Moment  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Network  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Step  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import asMoment  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import atStep  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import liftMoment  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import never  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import newLatch  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import runMoment  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import _both  #27 (line in Coconut source)



# Events and behaviors that are defined further down:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def laterE(event: _coconut.typing.Callable[[], Event[_coconut_typevar_A_0]]) -> Event[_coconut_typevar_A_0]:  #51 (line in Coconut source)
    """An event that's defined further down: laterE(() => e)."""  #52 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event().at(step))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laterE)  #51 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def laterB(behavior: _coconut.typing.Callable[[], Behavior[_coconut_typevar_A_1]]) -> Behavior[_coconut_typevar_A_1]:  #56 (line in Coconut source)
    """A behavior that's defined further down: laterB(() => b)."""  #57 (line in Coconut source)
    return _coconut_tail_call_of(Behavior)(lambda step: behavior().at(step), laterE(lambda: behavior().changed))  #58 (line in Coconut source)


# First-order:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laterB)  #56 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def unionWith(func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], _coconut_typevar_A_2], one: Event[_coconut_typevar_A_2], other: Event[_coconut_typevar_A_2]) -> Event[_coconut_typevar_A_2]:  #64 (line in Coconut source)
    """
    unionWith :: (a -> a -> a) -> Event a -> Event a -> Event a
    -- both events, with func for the values of what happens at the same time
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: _both(func, one.at(step), other.at(step)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #64 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def mergeWith(  #72 (line in Coconut source)
    this: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_C_0],  #73 (line in Coconut source)
    that: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0],  #74 (line in Coconut source)
    these: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_0], _coconut_typevar_C_0],  #75 (line in Coconut source)
    one: Event[_coconut_typevar_A_3],  #76 (line in Coconut source)
    other: Event[_coconut_typevar_B_0]  #77 (line in Coconut source)
    ) -> Event[_coconut_typevar_C_0]:  #78 (line in Coconut source)
    """
    mergeWith :: (a -> c) -> (b -> c) -> (a -> b -> c) -> Event a -> Event b -> Event c
    -- both events, with a function for when only the first occurs, only the second, and both
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: _merging(this, that, these, one.at(step), other.at(step)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeWith)  #72 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #86 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #86 (line in Coconut source)
    _coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _merging(this: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_C_1], that: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_1], these: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_1], _coconut_typevar_C_1], x: Maybe[_coconut_typevar_A_4], y: Maybe[_coconut_typevar_B_1]) -> Maybe[_coconut_typevar_C_1]:  #86 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #94 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #94 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #94 (line in Coconut source)
            return Just(these(_coconut_case_x_0, _coconut_case_y_0))  #94 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #95 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #95 (line in Coconut source)
            return Just(this(_coconut_case_x_1))  #95 (line in Coconut source)
        if _coconut.isinstance(y, Just):  #96 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #96 (line in Coconut source)
            return Just(that(_coconut_case_y_1))  #96 (line in Coconut source)
        return nothing  #97 (line in Coconut source)


else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('5 this, that, these, x, y')  #86 (line in Coconut source)
    def _merging(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if not TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[3], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 5 else False  #94 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #94 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("these" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                    _coconut_match_set_name_these = _coconut_match_args[2]  #94 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3]  #94 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[4]  #94 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #94 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_1 is not None):  #94 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #94 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_1[0]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #94 (line in Coconut source)
                            _coconut_match_check_0 = None  #94 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    these = _coconut_match_set_name_these  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                    y = _coconut_match_set_name_y  #94 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(these(x, y))  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #95 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("this" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                    _coconut_match_set_name_this = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3]  #95 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #95 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #95 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_0 = True  #95 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #95 (line in Coconut source)
                            _coconut_match_check_0 = None  #95 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    this = _coconut_match_set_name_this  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(this(x))  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("that" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_that = _coconut_match_args[1]  #96 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4]  #96 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #96 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #96 (line in Coconut source)
                        _coconut_match_check_0 = None  #96 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                that = _coconut_match_set_name_that  #96 (line in Coconut source)
                y = _coconut_match_set_name_y  #96 (line in Coconut source)

                return _coconut_tail_call_of(Just)(that(y))  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 5:  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)

                return nothing  #97 (line in Coconut source)



        if not _coconut_match_check_0:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merging[A, B, C]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #86 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def merge(one: Event[_coconut_typevar_A_5], other: Event[_coconut_typevar_B_2]) -> Event[These[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #100 (line in Coconut source)
    """
    merge :: Event a -> Event b -> Event (These a b)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(mergeWith)(This, That, These, one, other)  # type: ignore  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #100 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def filterJust(event: Event[Maybe[_coconut_typevar_A_6]]) -> Event[_coconut_typevar_A_6]:  #107 (line in Coconut source)
    """
    filterJust :: Event (Maybe a) -> Event a
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event.at(step).__bind__(ident))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterJust)  #107 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def filterE(keep: _coconut.typing.Callable[[_coconut_typevar_A_7], bool], event: Event[_coconut_typevar_A_7]) -> Event[_coconut_typevar_A_7]:  #114 (line in Coconut source)
    """
    filterE :: (a -> Bool) -> Event a -> Event a
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(filterJust)(event.__fmap__(lambda x: Just(x) if keep(x) else nothing))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterE)  #114 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def apply(behavior: Behavior[_coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_3]], event: Event[_coconut_typevar_A_8]) -> Event[_coconut_typevar_B_3]:  #121 (line in Coconut source)
    """
    apply :: Behavior (a -> b) -> Event a -> Event b
    -- the event's values, changed by the function that the behavior is then
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event.at(step).__fmap__(lambda x: behavior.at(step)(x)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _coconut_op_U3c_U40_U3e(behavior: Behavior[T.Any], event: Event[T.Any]) -> Event[T.Any]:  #129 (line in Coconut source)
    """
    (<@>) :: Behavior (a -> b) -> Event a -> Event b
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(apply)(behavior, event)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U40_U3e)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _coconut_op_U3c_U40(behavior: Behavior[T.Any], event: Event[T.Any]) -> Event[T.Any]:  #136 (line in Coconut source)
    """
    (<@) :: Behavior b -> Event a -> Event b
    -- what the behavior is, whenever the event occurs
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event.at(step).__fmap__(lambda _: behavior.at(step)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U40)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _coconut_op_U40_U3e(event: Event[T.Any], behavior: Behavior[T.Any]) -> Event[T.Any]:  #144 (line in Coconut source)
    """
    (@>) :: Event a -> Behavior b -> Event b
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U40))(behavior, event)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3e)  #144 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def filterApply(keep: Behavior[_coconut.typing.Callable[[_coconut_typevar_A_9], bool]], event: Event[_coconut_typevar_A_9]) -> Event[_coconut_typevar_A_9]:  #151 (line in Coconut source)
    """
    filterApply :: Behavior (a -> Bool) -> Event a -> Event a
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(filterJust)(apply(keep.__fmap__(lambda ok: lambda x: Just(x) if ok(x) else nothing), event))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterApply)  #151 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def whenE(on: Behavior[bool], event: Event[_coconut_typevar_A_10]) -> Event[_coconut_typevar_A_10]:  #158 (line in Coconut source)
    """
    whenE :: Behavior Bool -> Event a -> Event a
    -- the event, but only while the behavior is True
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(filterApply)(on.__fmap__(const), event)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenE)  #158 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #166 (line in Coconut source)

def split(event: Event[Either[_coconut_typevar_A_11, _coconut_typevar_B_4]]) -> (_coconut.typing.Tuple[Event[_coconut_typevar_A_11], Event[_coconut_typevar_B_4]]):  #166 (line in Coconut source)
    """
    split :: Event (Either a b) -> (Event a, Event b)
    """  #169 (line in Coconut source)
    return (  #170 (line in Coconut source)
        filterJust(event.__fmap__(lambda x: Just(x.x) if (isinstance)(x, Left) else nothing)),  #171 (line in Coconut source)
        filterJust(event.__fmap__(lambda x: Just(x.x) if (isinstance)(x, Right) else nothing)))  #172 (line in Coconut source)


# Accumulation:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #166 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def stepper(initial: _coconut_typevar_A_12, event: Event[_coconut_typevar_A_12]) -> Moment[Behavior[_coconut_typevar_A_12]]:  #179 (line in Coconut source)
    """
    stepper :: MonadMoment m => a -> Event a -> m (Behavior a)
    -- the last value of the event; when it occurs, the behavior is still the value from before
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda latch: Behavior(lambda _: latch.value, event), newLatch(initial, event.at))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepper)  #179 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def accumE(initial: _coconut_typevar_A_13, event: Event[_coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_A_13]]) -> Moment[Event[_coconut_typevar_A_13]]:  #187 (line in Coconut source)
    """
    accumE :: MonadMoment m => a -> Event (a -> a) -> m (Event a)
    -- the event's functions, applied to the value from the last time
    """  #191 (line in Coconut source)

    def accumulating(step: Step) -> Event[_coconut_typevar_A_13]:  #193 (line in Coconut source)
        accumulated: Event[_coconut_typevar_A_13] = Event(  #194 (line in Coconut source)
            lambda now: event.at(now).__fmap__(lambda func: func(latch.value)))  #195 (line in Coconut source)
        latch = Latch(initial, accumulated.at)  #197 (line in Coconut source)
        step.network.remember(latch)  #198 (line in Coconut source)
        return accumulated  #199 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumulating, None, lambda: {"Step": lambda: Step, "Event": lambda: Event, "_coconut_typevar_A_13": lambda: _coconut_typevar_A_13})  #193 (line in Coconut source)


    return _coconut_tail_call_of(atStep)(accumulating)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumE)  #187 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #205 (line in Coconut source)

@do  #204 (line in Coconut source)
@_coconut_lazy_annotated  #205 (line in Coconut source)
async def accumB(initial: _coconut_typevar_A_14, event: Event[_coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_A_14]]) -> Moment[Behavior[_coconut_typevar_A_14]]:  #205 (line in Coconut source)
    """
    accumB :: MonadMoment m => a -> Event (a -> a) -> m (Behavior a)
    -- accumB(0, fmap(const((.+1)), e)) is how often e has occurred
    """  #209 (line in Coconut source)
    accumulated = await accumE(initial, event)  #210 (line in Coconut source)
    return stepper(initial, accumulated)  #211 (line in Coconut source)



_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #215 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #215 (line in Coconut source)

@do  #214 (line in Coconut source)
@_coconut_lazy_annotated  #215 (line in Coconut source)
async def mapAccum(  #215 (line in Coconut source)
    initial: _coconut_typevar_S_0,  #216 (line in Coconut source)
    event: Event[_coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut_typevar_S_0])]]  #217 (line in Coconut source)
    ) -> Moment[(_coconut.typing.Tuple[Event[_coconut_typevar_A_15], Behavior[_coconut_typevar_S_0]])]:  #218 (line in Coconut source)
    """
    mapAccum :: MonadMoment m => acc -> Event (acc -> (x, acc)) -> m (Event x, Behavior acc)
    """  #221 (line in Coconut source)
    pairs = await accumE(  #222 (line in Coconut source)
        (T.cast(T.Any, None), initial), event.__fmap__(lambda func: lambda pair: func(pair[1])))  #223 (line in Coconut source)
    state = await stepper(initial, pairs.__fmap__(snd))  #225 (line in Coconut source)
    return Moment.__pure__((pairs.__fmap__(fst), state))  #226 (line in Coconut source)



_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #229 (line in Coconut source)

def unions(events: _coconut.typing.Sequence[Event[_coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_A_16]]]) -> Event[_coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_A_16]]:  #229 (line in Coconut source)
    """
    unions :: [Event (a -> a)] -> Event (a -> a)
    -- for accumE and accumB; of those that occur at once, the last one's function is applied first
    """  #233 (line in Coconut source)
    return reduce(_coconut_lambda_partial(unionWith, lambda f, g: _coconut_forward_compose(g, f)), events) if events else never  #234 (line in Coconut source)


# Higher-order:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #229 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def valueB(behavior: Behavior[_coconut_typevar_A_17]) -> Moment[_coconut_typevar_A_17]:  #240 (line in Coconut source)
    """
    valueB :: MonadMoment m => Behavior a -> m a
    -- what the behavior is right now
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(behavior.at)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueB)  #240 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def valueBLater(behavior: Behavior[_coconut_typevar_A_18]) -> Moment[_coconut.typing.Callable[[], _coconut_typevar_A_18]]:  #248 (line in Coconut source)
    """
    valueBLater :: MonadMoment m => Behavior a -> m a
    -- what the behavior is right now, but only worked out when it's called,
    --  for behaviors that aren't defined yet
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: lambda: behavior.at(step))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueBLater)  #248 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def observeE(event: Event[Moment[_coconut_typevar_A_19]]) -> Event[_coconut_typevar_A_19]:  #257 (line in Coconut source)
    """
    observeE :: Event (Moment a) -> Event a
    -- the results of doing the event's values when they occur
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(Event)(lambda step: event.at(step).__fmap__(lambda m: unIO(runMoment(m, step))))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeE)  #257 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #265 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def switchE(event: Event[_coconut_typevar_A_20], events: Event[Event[_coconut_typevar_A_20]]) -> Moment[Event[_coconut_typevar_A_20]]:  #265 (line in Coconut source)
    """
    switchE :: MonadMoment m => Event a -> Event (Event a) -> m (Event a)
    -- event until events first occurs, and from then on the last of its values
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda latch: Event(lambda step: latch.value.at(step)), newLatch(event, events.at))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switchE)  #265 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def switchB(behavior: Behavior[_coconut_typevar_A_21], event: Event[Behavior[_coconut_typevar_A_21]]) -> Moment[Behavior[_coconut_typevar_A_21]]:  #273 (line in Coconut source)
    """
    switchB :: MonadMoment m => Behavior a -> Event (Behavior a) -> m (Behavior a)
    -- behavior until event first occurs, and from then on the last of its values
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda latch: Behavior(  #278 (line in Coconut source)
        lambda step: latch.value.at(step),  #279 (line in Coconut source)
        unionWith(lambda new, _: new, event, Event(lambda step: latch.value.changed.at(step)))),  #280 (line in Coconut source)
        newLatch(behavior, event.at))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switchB)  #273 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #285 (line in Coconut source)

@do  #284 (line in Coconut source)
@_coconut_lazy_annotated  #285 (line in Coconut source)
async def once(event: Event[_coconut_typevar_A_22]) -> Moment[Event[_coconut_typevar_A_22]]:  #285 (line in Coconut source)
    """
    once :: MonadMoment m => Event a -> m (Event a)
    -- only the next time that the event occurs
    """  #289 (line in Coconut source)
    waiting = await stepper(True, event.__fmap__(const(False)))  #290 (line in Coconut source)
    return Moment.__pure__(whenE(waiting, event))  #291 (line in Coconut source)


# Running:



_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def interpret(  #297 (line in Coconut source)
    func: _coconut.typing.Callable[[Event[_coconut_typevar_A_23]], Moment[Event[_coconut_typevar_B_5]]],  #298 (line in Coconut source)
    inputs: _coconut.typing.Sequence[Maybe[_coconut_typevar_A_23]]  #299 (line in Coconut source)
    ) -> IO[T.List[Maybe[_coconut_typevar_B_5]]]:  #300 (line in Coconut source)
    """
    interpret :: (Event a -> Moment (Event b)) -> [Maybe a] -> IO [Maybe b]
    -- what comes out of an event for each thing that comes in (or doesn't), for testing
    """  #304 (line in Coconut source)

    def interpreting() -> T.List[Maybe[_coconut_typevar_B_5]]:  #306 (line in Coconut source)
        network = Network()  #307 (line in Coconut source)
        source = object()  #308 (line in Coconut source)
        incoming: Event[_coconut_typevar_A_23] = Event(  #309 (line in Coconut source)
            lambda step: Just(step.inputs[source]) if source in step.inputs else nothing)  #310 (line in Coconut source)
        result, _ = network.advance(  #312 (line in Coconut source)
            {}, lambda step: unIO(runMoment(asMoment(func(incoming)), step)))  #313 (line in Coconut source)
        return [  #315 (line in Coconut source)
            network.advance({source: x.x}, result.at)[0]  #316 (line in Coconut source)
            if (isinstance)(x, Just)  #317 (line in Coconut source)
            else nothing  #318 (line in Coconut source)
            for x in inputs]  #319 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpreting, None, lambda: {"T": lambda: T, "Maybe": lambda: Maybe, "_coconut_typevar_B_5": lambda: _coconut_typevar_B_5})  #306 (line in Coconut source)


    return _coconut_tail_call_of(IO)(interpreting)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpret)  #297 (line in Coconut source)


__all__ = [  #325 (line in Coconut source)
    "Event",  #326 (line in Coconut source)
    "Behavior",  #327 (line in Coconut source)
    "Moment",  #328 (line in Coconut source)
    "liftMoment",  #329 (line in Coconut source)
    "never", "_coconut_op_U3c_U40_U3e", "_coconut_op_U3c_U40", "_coconut_op_U40_U3e",  #330 (line in Coconut source)
    "laterE",  #334 (line in Coconut source)
    "laterB",  #335 (line in Coconut source)
    "unionWith",  #336 (line in Coconut source)
    "mergeWith",  #337 (line in Coconut source)
    "merge",  #338 (line in Coconut source)
    "filterJust",  #339 (line in Coconut source)
    "filterE",  #340 (line in Coconut source)
    "apply",  #341 (line in Coconut source)
    "filterApply",  #342 (line in Coconut source)
    "whenE",  #343 (line in Coconut source)
    "split",  #344 (line in Coconut source)
    "stepper",  #345 (line in Coconut source)
    "accumE",  #346 (line in Coconut source)
    "accumB",  #347 (line in Coconut source)
    "mapAccum",  #348 (line in Coconut source)
    "unions",  #349 (line in Coconut source)
    "valueB",  #350 (line in Coconut source)
    "valueBLater",  #351 (line in Coconut source)
    "observeE",  #352 (line in Coconut source)
    "switchE",  #353 (line in Coconut source)
    "switchB",  #354 (line in Coconut source)
    "once",  #355 (line in Coconut source)
    "interpret"]  #356 (line in Coconut source)
