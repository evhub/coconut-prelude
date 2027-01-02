#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10b2ba41

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/FRP/Yampa/EventS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""FRP.Yampa.EventS: signal functions that make events, or take them."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from itertools import repeat as _repeat  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import Maybe  #6 (line in Coconut source)
from prelude import Nothing  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude.Control.Arrow import fanout  #7 (line in Coconut source)
from prelude.Control.Category import andThen  #8 (line in Coconut source)
from prelude.FRP.Yampa.Basic import constant  #9 (line in Coconut source)
from prelude.FRP.Yampa.Basic import identity  #9 (line in Coconut source)
from prelude.FRP.Yampa.Basic import initially  #9 (line in Coconut source)
from prelude.FRP.Yampa.Basic import startingWith  #9 (line in Coconut source)
from prelude.FRP.Yampa.Event import Event  #10 (line in Coconut source)
from prelude.FRP.Yampa.Event import MaybeEvent  #10 (line in Coconut source)
from prelude.FRP.Yampa.Event import maybeToEvent  #10 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEvent  #10 (line in Coconut source)
from prelude.FRP.Yampa.Event import tag  #10 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import AnySF  #11 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import asSF  #11 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import Lazy  #11 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import lazily  #11 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import SF  #11 (line in Coconut source)
from prelude.FRP.Yampa.Scan import stateful  #12 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dSwitch  #13 (line in Coconut source)
from prelude.FRP.Yampa.Switches import switch  #13 (line in Coconut source)

#: never :: SF a (Event b)
never: SF[T.Any, MaybeEvent[T.Any]] = constant(noEvent)  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #19 (line in Coconut source)

@_coconut_tco  #23 (line in Coconut source)
def now(x: _coconut_typevar_B_0) -> SF[T.Any, MaybeEvent[_coconut_typevar_B_0]]:  #19 (line in Coconut source)
    """
    now :: b -> SF a (Event b)
    -- an event at the start
    """  #23 (line in Coconut source)
    return _coconut_tail_call_of(startingWith)(Event(x), never)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(now)  #19 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #27 (line in Coconut source)

@_coconut_tco  #31 (line in Coconut source)
def after(wait: float, x: _coconut_typevar_B_1) -> SF[T.Any, MaybeEvent[_coconut_typevar_B_1]]:  #27 (line in Coconut source)
    """
    after :: Time -> b -> SF a (Event b)
    -- one event, that long after the start
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(afterEach)([(wait, x),])  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #27 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def repeatedly(period: float, x: _coconut_typevar_B_2) -> SF[T.Any, MaybeEvent[_coconut_typevar_B_2]]:  #35 (line in Coconut source)
    """
    repeatedly :: Time -> b -> SF a (Event b)
    """  #38 (line in Coconut source)
    if period <= 0:  #39 (line in Coconut source)
        raise ValueError(f"repeatedly: Non-positive period ({period}).")  #40 (line in Coconut source)
    return _coconut_tail_call_of(afterEach)(_repeat((period, x)))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedly)  #35 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def afterEach(events: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, _coconut_typevar_B_3])]) -> SF[T.Any, MaybeEvent[_coconut_typevar_B_3]]:  #44 (line in Coconut source)
    """
    afterEach :: [(Time, b)] -> SF a (Event b)
    -- an event for each element (there can be infinitely many), at the given
    --  time after the one before. Only the first one in each sample
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(afterEachCat(events), (lambda e: e.__fmap__(_coconut.operator.itemgetter((0)))))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterEach)  #44 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def afterEachCat(events: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, _coconut_typevar_B_4])]) -> SF[T.Any, MaybeEvent[T.List[_coconut_typevar_B_4]]]:  #53 (line in Coconut source)
    """
    afterEachCat :: [(Time, b)] -> SF a (Event [b])
    -- afterEach, with all of the events in each sample
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(SF)(_coconut_partial(_awaited, 0, lazily(iter(events)), 0))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterEachCat)  #53 (line in Coconut source)


def _awaited(past: float, events: Lazy, dt: float, _: T.Any) -> T.Any:  #61 (line in Coconut source)
    """past is how long ago the last event was."""  #62 (line in Coconut source)
    found, left, rest = _due(past + dt, events, ())  #63 (line in Coconut source)
    return (Event([*found,]) if found else noEvent, _coconut_partial(_awaited, left, rest))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_awaited)  #61 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _due(  #67 (line in Coconut source)
    past: float,  #68 (line in Coconut source)
    events: Lazy,  #69 (line in Coconut source)
    found: T.Tuple[T.Any, ...]) -> (  #70 (line in Coconut source)
    _coconut.typing.Tuple[T.Tuple[T.Any, ...], float, Lazy]):  #71 (line in Coconut source)
    while True:  #67 (line in Coconut source)
        _coconut_case_match_to_0 = events()  #72 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #73 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #73 (line in Coconut source)
            _coconut_case_match_check_0 = True  #73 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
            return (found, 0, events)  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #75 (line in Coconut source)
                _coconut_match_set_name_wait = _coconut.unmatched  #75 (line in Coconut source)
                wait = _coconut.unmatched  #75 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #75 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #75 (line in Coconut source)
                    _coconut_match_set_name_wait = _coconut_match_temp_0[0]  #75 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_case_match_check_0:  #75 (line in Coconut source)
                wait = _coconut_match_set_name_wait  #75 (line in Coconut source)
            if _coconut_case_match_check_0 and not (wait < 0):  #75 (line in Coconut source)
                _coconut_case_match_check_0 = False  #75 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((wait, _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
                if TYPE_CHECKING:  #75 (line in Coconut source)
                    assert wait < 0  #75 (line in Coconut source)
                raise ValueError(f"afterEachCat: Negative period ({wait}).")  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #77 (line in Coconut source)
                _coconut_match_set_name_wait = _coconut.unmatched  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #77 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #77 (line in Coconut source)
                wait = _coconut.unmatched  #77 (line in Coconut source)
                x = _coconut.unmatched  #77 (line in Coconut source)
                rest = _coconut.unmatched  #77 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #77 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #77 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #77 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #77 (line in Coconut source)
                    _coconut_match_set_name_wait = _coconut_match_temp_1[0]  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[1]  #77 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_case_match_check_0:  #77 (line in Coconut source)
                wait = _coconut_match_set_name_wait  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #77 (line in Coconut source)
            if _coconut_case_match_check_0 and not (wait <= past):  #77 (line in Coconut source)
                _coconut_case_match_check_0 = False  #77 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #77 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((wait, x), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
                if TYPE_CHECKING:  #77 (line in Coconut source)
                    assert wait <= past  #77 (line in Coconut source)
                try:  #78 (line in Coconut source)
                    _coconut_tre_check_0 = _due is _coconut_recursive_func_0  #78 (line in Coconut source)
                except _coconut.NameError:  #78 (line in Coconut source)
                    _coconut_tre_check_0 = False  #78 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #78 (line in Coconut source)
                    (past, events, found,) = (past - wait, rest, (*found, x),)  #78 (line in Coconut source)
                    continue  #78 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    return _coconut_tail_call_of(_due)(past - wait, rest, (*found, x))  #78 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                wait = _coconut_sentinel  #79 (line in Coconut source)
            return (found, past, events)  #80 (line in Coconut source)
        return None  #67 (line in Coconut source)

_coconut_recursive_func_0 = _due  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_due)  #67 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def delayEvent(wait: float) -> SF[MaybeEvent[_coconut_typevar_A_0], MaybeEvent[_coconut_typevar_A_0]]:  #83 (line in Coconut source)
    """
    delayEvent :: Time -> SF (Event a) (Event a)
    -- each event, that much later
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(delayEventCat(wait), (lambda e: e.__fmap__(_coconut.operator.itemgetter((0)))))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayEvent)  #83 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def delayEventCat(wait: float) -> SF[MaybeEvent[T.Any], MaybeEvent[T.List[T.Any]]]:  #91 (line in Coconut source)
        """
    delayEventCat :: Time -> SF (Event a) (Event [a])
    -- delayEvent, with all of the events that are due in each sample
    """  #91 (line in Coconut source)

        if wait == 0:  #97 (line in Coconut source)
            return SF.__arr__(lambda e: e.__fmap__(lambda x: [x,]))  #97 (line in Coconut source)
        if wait > 0:  #98 (line in Coconut source)
            return SF(_coconut_partial(_delaying, wait, (), 0))  #98 (line in Coconut source)
        raise ValueError(f"delayEventCat: Negative delay ({wait}).")  #100 (line in Coconut source)


else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('0 wait', {"wait": 'float', "return": 'SF[MaybeEvent[T.Any], MaybeEvent[T.List[T.Any]]]'})  #91 (line in Coconut source)
    def delayEventCat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    delayEventCat :: Time -> SF (Event a) (Event [a])
    -- delayEvent, with all of the events that are due in each sample
    """  #91 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #91 (line in Coconut source)
        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)

                return _coconut_tail_call_of(SF.__arr__)(lambda e: e.__fmap__(lambda x: [x,]))  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("wait" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wait")  #98 (line in Coconut source)
                _coconut_match_set_name_wait = _coconut_match_temp_2  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                wait = _coconut_match_set_name_wait  #98 (line in Coconut source)
                if wait > 0:  #98 (line in Coconut source)

                    return _coconut_tail_call_of(SF)(_coconut_partial(_delaying, wait, (), 0))  #98 (line in Coconut source)
                else:  #98 (line in Coconut source)
                    _coconut_match_check_0 = False  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("wait" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wait")  #99 (line in Coconut source)
                _coconut_match_set_name_wait = _coconut_match_temp_3  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                wait = _coconut_match_set_name_wait  #99 (line in Coconut source)

                raise ValueError(f"delayEventCat: Negative delay ({wait}).")  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def delayEventCat', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




def _delaying(  #103 (line in Coconut source)
    wait: float,  #104 (line in Coconut source)
    waiting: T.Tuple[(_coconut.typing.Tuple[float, T.Any]), ...],  #105 (line in Coconut source)
    dt: float,  #106 (line in Coconut source)
    e: MaybeEvent[T.Any]  #107 (line in Coconut source)
    ) -> T.Any:  #108 (line in Coconut source)
    nearer = [(left - dt, x) for left, x in waiting]  #109 (line in Coconut source)
    found = [x for left, x in nearer if left <= 0]  #110 (line in Coconut source)
    after_ = (*_coconut_iter_getitem(nearer, _coconut.slice(len(found), None)), *([(wait, e.x),] if (isinstance)(e, Event) else []))  #111 (line in Coconut source)
    return (Event(found) if found else noEvent, _coconut_partial(_delaying, wait, after_))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delaying)  #103 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def iEdge(before: bool) -> SF[bool, MaybeEvent[(_coconut.typing.Tuple[()])]]:  #115 (line in Coconut source)
    """
    iEdge :: Bool -> SF Bool (Event ())
    -- an event whenever the input turns True, where it was before to begin with
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(stateful)(lambda last, x: (x, Event(()) if x and not last else noEvent), before)  #120 (line in Coconut source)


#: edge :: SF Bool (Event ())
#: -- an event whenever the input turns True (which it can't have done at the start)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(iEdge)  #115 (line in Coconut source)


edge: SF[bool, MaybeEvent[(_coconut.typing.Tuple[()])]] = iEdge(True)  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def edgeTag(x: _coconut_typevar_A_1) -> SF[bool, MaybeEvent[_coconut_typevar_A_1]]:  #128 (line in Coconut source)
    """
    edgeTag :: a -> SF Bool (Event a)
    -- edge, with x in the event
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(edge, (lambda e: (tag)(e, x)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeTag)  #128 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def edgeBy(isEdge: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], Maybe[_coconut_typevar_B_5]], before: _coconut_typevar_A_2) -> SF[_coconut_typevar_A_2, MaybeEvent[_coconut_typevar_B_5]]:  #136 (line in Coconut source)
    """
    edgeBy :: (a -> a -> Maybe b) -> a -> SF a (Event b)
    -- an event when isEdge gives one, for the last input and this one
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(stateful)(lambda last, x: (x, maybeToEvent(isEdge(last, x))), before)  #141 (line in Coconut source)


#: edgeJust :: SF (Maybe a) (Event a)
#: -- an event whenever the input turns from Nothing into a Just
if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeBy)  #136 (line in Coconut source)


edgeJust: SF[Maybe[T.Any], MaybeEvent[T.Any]] = (  #146 (line in Coconut source)
    edgeBy(lambda last, x: x if (isinstance)(last, Nothing) else nothing, Just(())))  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

#: notYet :: SF (Event a) (Event a)
#: -- all but an event at the very start
notYet: SF[MaybeEvent[T.Any], MaybeEvent[T.Any]] = initially(noEvent)  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def takeEvents(n: int) -> SF[MaybeEvent[_coconut_typevar_A_3], MaybeEvent[_coconut_typevar_A_3]]:  #155 (line in Coconut source)
    """
    takeEvents :: Int -> SF (Event a) (Event a)
    -- only the first n
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(stateful)(lambda left, e: (left - (1 if e else 0), e if left > 0 else noEvent), n)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeEvents)  #155 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def dropEvents(n: int) -> SF[MaybeEvent[_coconut_typevar_A_4], MaybeEvent[_coconut_typevar_A_4]]:  #163 (line in Coconut source)
    """
    dropEvents :: Int -> SF (Event a) (Event a)
    -- all but the first n
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(stateful)(lambda left, e: (left - (1 if e else 0), e if left <= 0 else noEvent), n)  #168 (line in Coconut source)


#: once :: SF (Event a) (Event a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEvents)  #163 (line in Coconut source)


once: SF[MaybeEvent[T.Any], MaybeEvent[T.Any]] = takeEvents(1)  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)

#: snap :: SF a (Event a)
#: -- the first input, in an event at the start
snap: SF[T.Any, MaybeEvent[T.Any]] = SF(lambda x: now(x).sfTF(x))  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def snapAfter(wait: float) -> SF[_coconut_typevar_A_5, MaybeEvent[_coconut_typevar_A_5]]:  #179 (line in Coconut source)
    """
    snapAfter :: Time -> SF a (Event a)
    -- the input after that long, in an event then
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_tagged)(after(wait, ()))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snapAfter)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _tagged(events: AnySF[T.Any, MaybeEvent[T.Any]]) -> SF[T.Any, MaybeEvent[T.Any]]:  #187 (line in Coconut source)
    """events, with the input in each of them."""  #188 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(fanout(events, identity), (lambda pair: (tag)(pair[0], pair[1])))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagged)  #187 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def sample(period: float) -> SF[_coconut_typevar_A_6, MaybeEvent[_coconut_typevar_A_6]]:  #192 (line in Coconut source)
    """
    sample :: Time -> SF a (Event a)
    -- the input, in an event every period
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_tagged)(repeatedly(period, ()))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #192 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def sampleWindow(size: int, period: float) -> SF[_coconut_typevar_A_7, MaybeEvent[T.List[_coconut_typevar_A_7]]]:  #200 (line in Coconut source)
    """
    sampleWindow :: Int -> Time -> SF a (Event [a])
    -- the last inputs, up to size of them, in an event every period
    """  #204 (line in Coconut source)
    if TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_lambda_0 = (lambda window, _coconut_lambda_arg_1: ([(_windowed(size, window, x, e)) for [x, e] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #206 (line in Coconut source)
    else:  #205 (line in Coconut source)
        @_coconut_tco  #205 (line in Coconut source)
        @_coconut_match_params('2 window, _coconut_match_arg_1')  #205 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_set_name_window = _coconut.unmatched  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #205 (line in Coconut source)
                _coconut_match_set_name_e = _coconut.unmatched  #205 (line in Coconut source)
                window = _coconut.unmatched  #206 (line in Coconut source)
                x = _coconut.unmatched  #206 (line in Coconut source)
                e = _coconut.unmatched  #206 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("window" not in _coconut_match_kwargs)):  #205 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (window, (x, e))', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
            _coconut_match_set_name_window = _coconut_match_args[0]  #205 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[1]  #205 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #205 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (window, (x, e))', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #205 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_4[1]  #205 (line in Coconut source)
            if _coconut_match_kwargs:  #205 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (window, (x, e))', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
            window = _coconut_match_set_name_window  #205 (line in Coconut source)
            x = _coconut_match_set_name_x  #205 (line in Coconut source)
            e = _coconut_match_set_name_e  #205 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #205 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (window, (x, e))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)
            return _coconut_tail_call_of(_windowed)(size, window, x, e)  #206 (line in Coconut source)

    return _coconut_tail_call_of((andThen))(fanout(identity, afterEachCat(_repeat((period, ())))), stateful(  #205 (line in Coconut source)
        (((lambda window, _coconut_lambda_arg_1: ([(_windowed(size, window, x, e)) for [x, e] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), ()))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleWindow)  #200 (line in Coconut source)


def _windowed(  #210 (line in Coconut source)
    size: int,  #211 (line in Coconut source)
    window: T.Tuple[T.Any, ...],  #212 (line in Coconut source)
    x: T.Any,  #213 (line in Coconut source)
    e: MaybeEvent[T.List[T.Any]]  #214 (line in Coconut source)
    ) -> T.Any:  #215 (line in Coconut source)
    if not (isinstance)(e, Event):  #216 (line in Coconut source)
        return (window, e)  #217 (line in Coconut source)
    wider = (*window, *([x,] * len(e.x)))  #218 (line in Coconut source)
    new = (tuple)(_coconut_iter_getitem(wider, _coconut.slice(max(len(wider) - size, 0), None)))  #219 (line in Coconut source)
    return (new, Event(list(new)))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_windowed)  #210 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #223 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def recur(sf: AnySF[_coconut_typevar_A_8, MaybeEvent[_coconut_typevar_B_6]]) -> SF[_coconut_typevar_A_8, MaybeEvent[_coconut_typevar_B_6]]:  #223 (line in Coconut source)
    """
    recur :: SF a (Event b) -> SF a (Event b)
    -- starts again whenever its event happens
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(switch)(  #228 (line in Coconut source)
        fanout(never, sf), lambda x: startingWith(Event(x), recur(startingWith(noEvent, sf))))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recur)  #223 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #233 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def andThenE(  #233 (line in Coconut source)
    first: AnySF[_coconut_typevar_A_9, MaybeEvent[_coconut_typevar_B_7]],  #234 (line in Coconut source)
    second: AnySF[_coconut_typevar_A_9, MaybeEvent[_coconut_typevar_B_7]]  #235 (line in Coconut source)
    ) -> SF[_coconut_typevar_A_9, MaybeEvent[_coconut_typevar_B_7]]:  #236 (line in Coconut source)
    """
    andThen :: SF a (Event b) -> SF a (Event b) -> SF a (Event b)
    -- the first event of one, and then the other's (andThen is (>>>) here)
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(dSwitch)((andThen)(asSF(first), (lambda e: (e, e))), const(second))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andThenE)  #233 (line in Coconut source)


__all__ = [  #244 (line in Coconut source)
    "never",  #245 (line in Coconut source)
    "now",  #246 (line in Coconut source)
    "after",  #247 (line in Coconut source)
    "repeatedly",  #248 (line in Coconut source)
    "afterEach",  #249 (line in Coconut source)
    "afterEachCat",  #250 (line in Coconut source)
    "delayEvent",  #251 (line in Coconut source)
    "delayEventCat",  #252 (line in Coconut source)
    "iEdge",  #253 (line in Coconut source)
    "edge",  #254 (line in Coconut source)
    "edgeTag",  #255 (line in Coconut source)
    "edgeBy",  #256 (line in Coconut source)
    "edgeJust",  #257 (line in Coconut source)
    "notYet",  #258 (line in Coconut source)
    "takeEvents",  #259 (line in Coconut source)
    "dropEvents",  #260 (line in Coconut source)
    "once",  #261 (line in Coconut source)
    "snap",  #262 (line in Coconut source)
    "snapAfter",  #263 (line in Coconut source)
    "sample",  #264 (line in Coconut source)
    "sampleWindow",  #265 (line in Coconut source)
    "recur",  #266 (line in Coconut source)
    "andThenE"]  #267 (line in Coconut source)
