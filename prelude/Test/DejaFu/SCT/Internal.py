#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28b5bc1c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/DejaFu/SCT/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DejaFu.SCT.Internal: which schedules to try, so that every result is found
without trying all of them.

This is dynamic partial-order reduction. After an execution, each pair of steps
of two threads that depend on each other, so that they might have gone
differently in the other order, gives a point to come back to, where the thread
of the later step should go on instead. What's been explored is a tuple of
_Points, one for each step of the last execution. (In Haskell it's a tree, of
which only one path is left at any time.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_1 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_2 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_3 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_4 = None  # type: _coconut.typing.Any


if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Data.List import partition  #15 (line in Coconut source)
from prelude.System.Random import randomR  #16 (line in Coconut source)
from prelude.Test.DejaFu.Internal import ConcurrencyState  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import commitThreadId  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import decisionOf  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import dependent  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import dependent_  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import didYield  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import independent  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import isBlock  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import simplifyAction  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import simplifyLookahead  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import tidOf  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import tidsOf  #17 (line in Coconut source)
from prelude.Test.DejaFu.Internal import willYield  #17 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import Prior  #32 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import Runnable  #32 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import Scheduler  #32 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.DejaFu.Types")  # NOQA (all of the actions)  #33 (line in Coconut source)
from prelude.Test.DejaFu.Types import *  # NOQA (all of the actions)  #33 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of the actions)  #33 (line in Coconut source)


#: threads that have been explored from a point, or shouldn't be, with what each did
if TYPE_CHECKING:  #37 (line in Coconut source)
    _Sleep = _coconut.TypeAliasType("_Sleep", 'T.Mapping[int, ThreadAction]')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _Sleep = _coconut_type_alias('_Sleep', 'T.Mapping[int, ThreadAction]', _coconut.globals())  #37 (line in Coconut source)



# Bounds:


class _Bounded(_coconut.NamedTuple("_Bounded", [("interrupted", 'int'), ("last", '_coconut.typing.Optional[int]'), ("yields", 'T.Mapping[int, int]'), ("length", 'int')])):  #43 (line in Coconut source)
    """
    What a schedule has used of its bounds: how many times it has interrupted
    a thread, the last thread before those that commit writes, how many times
    each thread has yielded, and how many steps there have been.
    """  #53 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('interrupted', 'last', 'yields', 'length')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        interrupted: int  #43 (line in Coconut source)
        last: _coconut.typing.Optional[int]  #43 (line in Coconut source)
        yields: T.Mapping[int, int]  #43 (line in Coconut source)
        length: int  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interrupted, last, yields, length,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    def __new__(cls,  #43 (line in Coconut source)
        interrupted: int=0,  #44 (line in Coconut source)
        last: _coconut.typing.Optional[int]=None,  #45 (line in Coconut source)
        yields: T.Mapping[int, int]={},  #46 (line in Coconut source)
        length: int=1):  #47 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (interrupted, last, yields, length))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #43 (line in Coconut source)
        _field_defaults = {"interrupted": __new__.__defaults__[0], "last": __new__.__defaults__[1], "yields": __new__.__defaults__[2], "length": __new__.__defaults__[3]}  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interrupted', 'last', 'yields', 'length'))  #43 (line in Coconut source)

def _isCommitThread(tid: int) -> bool:  #56 (line in Coconut source)
    return tid < initialThread  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isCommitThread)  #56 (line in Coconut source)


def _interruptions(  #59 (line in Coconut source)
    bounded: _Bounded,  #60 (line in Coconut source)
    prior: Prior,  #61 (line in Coconut source)
    decision: Decision) -> (  #62 (line in Coconut source)
    _coconut.typing.Tuple[int, _coconut.typing.Optional[int]]):  #63 (line in Coconut source)
    """How many interruptions there have been after a decision (which commits don't count as)."""  #64 (line in Coconut source)
    if prior is None or (isinstance)(decision, Continue):  #65 (line in Coconut source)
        return bounded[:2]  #66 (line in Coconut source)
    tid, action = prior  #67 (line in Coconut source)
    tnext = tidOf(tid, decision)  #68 (line in Coconut source)
    if _isCommitThread(tnext):  #69 (line in Coconut source)
        return (bounded.interrupted, bounded.last if _isCommitThread(tid) else tid)  #70 (line in Coconut source)
    elif _isCommitThread(tid):  #71 (line in Coconut source)
        return (bounded.interrupted + (0 if bounded.last == tnext else 1), None)  #72 (line in Coconut source)
    preempts = (isinstance)(decision, SwitchTo) and not didYield(action)  #73 (line in Coconut source)
    return (bounded.interrupted + (1 if preempts else 0), None)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptions)  #59 (line in Coconut source)


def _within(  #77 (line in Coconut source)
    bounds: Bounds,  #78 (line in Coconut source)
    length_bound: _coconut.typing.Optional[int],  #79 (line in Coconut source)
    bounded: _Bounded,  #80 (line in Coconut source)
    prior: Prior,  #81 (line in Coconut source)
    decision: Decision,  #82 (line in Coconut source)
    actions: T.Mapping[int, Lookahead]) -> _coconut.typing.Optional[_Bounded]:  #83 (line in Coconut source)
    """What's been used of the bounds after a decision, or None if it's too much."""  #85 (line in Coconut source)
    if prior is None:  #86 (line in Coconut source)
        return bounded  #87 (line in Coconut source)
    interrupted, last = _interruptions(bounded, prior, decision)  #88 (line in Coconut source)
    tnext = tidOf(prior[0], decision)  #89 (line in Coconut source)
    yielding = willYield(actions[tnext])  #90 (line in Coconut source)
    yields = {  #91 (line in Coconut source)
        **bounded.yields,  #92 (line in Coconut source)
        tnext: bounded.yields.get(tnext, 0) + (1 if yielding else 0)}  #93 (line in Coconut source)
    if (  #95 (line in Coconut source)
        bounds.boundPreemp is not None  #96 (line in Coconut source)
        and interrupted > bounds.boundPreemp  #97 (line in Coconut source)
        or bounds.boundFair is not None  #98 (line in Coconut source)
        and yielding  #99 (line in Coconut source)
        and any(  #100 (line in Coconut source)
            (yields[tnext] - yields.get(t, 0) > bounds.boundFair  #101 (line in Coconut source)
            for t in actions  #102 (line in Coconut source)
            if not _isCommitThread(t)))  #103 (line in Coconut source)
        or length_bound is not None  #105 (line in Coconut source)
        and bounded.length + 1 >= length_bound):  #106 (line in Coconut source)
        return None  #108 (line in Coconut source)
    return _Bounded(interrupted, last, yields, bounded.length + 1)  #109 (line in Coconut source)


# What's been explored:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #77 (line in Coconut source)


class _Point(_coconut.NamedTuple("_Point", [("runnable", 'frozenset[int]'), ("todo", 'T.Mapping[int, bool]'), ("chosen", '_coconut.typing.Optional[int]'), ("done", 'frozenset[int]'), ("sleep", '_Sleep'), ("taken", '_Sleep')])):  #115 (line in Coconut source)
    """
    A step at which other threads could have been chosen: those that should be
    (and whether that's only because of a bound), the one that was, those that
    have been, those that don't need to be, and what's been done by those that
    have been.
    """  #128 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('runnable', 'todo', 'chosen', 'done', 'sleep', 'taken')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        runnable: frozenset[int]  #115 (line in Coconut source)
        todo: T.Mapping[int, bool]  #115 (line in Coconut source)
        chosen: _coconut.typing.Optional[int]  #115 (line in Coconut source)
        done: frozenset[int]  #115 (line in Coconut source)
        sleep: _Sleep  #115 (line in Coconut source)
        taken: _Sleep  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runnable, todo, chosen, done, sleep, taken,) = _coconut.data_field_getters(6)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runnable', 'todo', 'chosen', 'done', 'sleep', 'taken'))  #115 (line in Coconut source)

def _first_point(runnable: _coconut.typing.Iterable[int]) -> _Point:  #131 (line in Coconut source)
    return _Point(frozenset(runnable), {initialThread: False}, None, frozenset(), {}, {})  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_point)  #131 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _next_prefix(points: _coconut.typing.Sequence[_Point]) -> _coconut.typing.Optional[((_coconut.typing.Tuple[int, T.Tuple[int, ...], bool, _Sleep]))]:  #135 (line in Coconut source)
    """
    What to explore next, from the last point that has something: its index, the
    threads up to and including it, and what's asleep there.
    """  #139 (line in Coconut source)
    found = next(((i, p) for i, p in reversed(tuple(enumerate(points))) if p.todo), None)  #140 (line in Coconut source)
    if found is None:  #141 (line in Coconut source)
        return None  #141 (line in Coconut source)
    return _coconut_tail_call_of(_prefix_to)(points, *found)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_prefix)  #135 (line in Coconut source)


def _prefix_to(  #144 (line in Coconut source)
    points: _coconut.typing.Sequence[_Point],  #145 (line in Coconut source)
    i: int,  #146 (line in Coconut source)
    point: _Point) -> (  #147 (line in Coconut source)
    _coconut.typing.Tuple[int, T.Tuple[int, ...], bool, _Sleep]):  #148 (line in Coconut source)
    # (the threads that commit writes are last)

    tid = min(point.todo, key=(lambda t: (_isCommitThread(t), t)))  #150 (line in Coconut source)
    return (  #151 (line in Coconut source)
        i,  #152 (line in Coconut source)
        (*(T.cast(int, p.chosen) for p in points[:i]), tid),  #153 (line in Coconut source)
        point.todo[tid],  #154 (line in Coconut source)
        {**point.taken, **point.sleep})  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix_to)  #144 (line in Coconut source)


class _Step(_coconut.NamedTuple("_Step", [("thread", 'int'), ("action", 'ThreadAction'), ("before", 'ConcurrencyState'), ("after", 'ConcurrencyState'), ("others", 'T.Tuple[int, ...]')])):  #159 (line in Coconut source)
    """A step of an execution, with the state before and after, and who else could have had it."""  #166 (line in Coconut source)


    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('thread', 'action', 'before', 'after', 'others')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        thread: int  #159 (line in Coconut source)
        action: ThreadAction  #159 (line in Coconut source)
        before: ConcurrencyState  #159 (line in Coconut source)
        after: ConcurrencyState  #159 (line in Coconut source)
        others: T.Tuple[int, ...]  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thread, action, before, after, others,) = _coconut.data_field_getters(5)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thread', 'action', 'before', 'after', 'others'))  #159 (line in Coconut source)

def _steps(memtype: MemType, cstate: ConcurrencyState, trace: Trace) -> _coconut.typing.Sequence[_Step]:  #169 (line in Coconut source)
    tids = tidsOf(trace)  #170 (line in Coconut source)
    actions = [action for _, _, action in trace]  #171 (line in Coconut source)
    if TYPE_CHECKING:  #172 (line in Coconut source)
        _coconut_lambda_0 = (lambda state, _coconut_lambda_arg_1: ([(state.after(memtype, tid, action)) for [tid, action] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #173 (line in Coconut source)
    else:  #172 (line in Coconut source)
        @_coconut_tco  #172 (line in Coconut source)
        @_coconut_match_params('2 state, _coconut_match_arg_1')  #172 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_set_name_state = _coconut.unmatched  #172 (line in Coconut source)
                _coconut_match_set_name_tid = _coconut.unmatched  #172 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #172 (line in Coconut source)
                state = _coconut.unmatched  #173 (line in Coconut source)
                tid = _coconut.unmatched  #173 (line in Coconut source)
                action = _coconut.unmatched  #173 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs)):  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (state, (tid, action))', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_match_args[0]  #172 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #172 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (state, (tid, action))', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            _coconut_match_set_name_tid = _coconut_match_temp_0[0]  #172 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_0[1]  #172 (line in Coconut source)
            if _coconut_match_kwargs:  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (state, (tid, action))', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            state = _coconut_match_set_name_state  #172 (line in Coconut source)
            tid = _coconut_match_set_name_tid  #172 (line in Coconut source)
            action = _coconut_match_set_name_action  #172 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #172 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (state, (tid, action))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)
            return _coconut_tail_call_of(state.after)(memtype, tid, action)  #173 (line in Coconut source)

    states = list(scan(  #172 (line in Coconut source)
        (((lambda state, _coconut_lambda_arg_1: ([(state.after(memtype, tid, action)) for [tid, action] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #173 (line in Coconut source)
        zip(tids, actions),  #174 (line in Coconut source)
        cstate))  #175 (line in Coconut source)
    return [  #177 (line in Coconut source)
        _Step(tid, action, before, after, tuple((t for t, _ in others)))  #178 (line in Coconut source)
        for tid, action, before, after, (_, others, _) in zip(  #179 (line in Coconut source)
            tids, actions, states, states[1:], trace)]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_steps)  #169 (line in Coconut source)


def _out_of_bounds(points: _coconut.typing.Sequence[_Point], i: int, tid: int) -> _coconut.typing.Sequence[_Point]:  #185 (line in Coconut source)
    """The points without a thread that would have gone over a bound at the i-th of them."""  #186 (line in Coconut source)
    return [  #187 (line in Coconut source)
        *points[:i],  #188 (line in Coconut source)
        points[i]._replace(  #189 (line in Coconut source)
            todo={t: c for t, c in points[i].todo.items() if t != tid},  #190 (line in Coconut source)
            done=points[i].done | {tid}),  #191 (line in Coconut source)
        *points[i + 1:]]  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_out_of_bounds)  #185 (line in Coconut source)


def _awake(safe_io: bool, step: _Step, sleep: _Sleep) -> _Sleep:  #197 (line in Coconut source)
    """What's still asleep after a step: whatever doesn't depend on it."""  #198 (line in Coconut source)
    return {  #199 (line in Coconut source)
        t: action  #200 (line in Coconut source)
        for t, action in sleep.items()  #201 (line in Coconut source)
        if not dependent(safe_io, step.after, step.thread, step.action, t, action)}  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_awake)  #197 (line in Coconut source)


def _incorporate(  #206 (line in Coconut source)
    safe_io: bool,  #207 (line in Coconut source)
    conservative: bool,  #208 (line in Coconut source)
    steps: _coconut.typing.Sequence[_Step],  #209 (line in Coconut source)
    points: _coconut.typing.Sequence[_Point],  #210 (line in Coconut source)
    i: int) -> _coconut.typing.Sequence[_Point]:  #211 (line in Coconut source)
    """
    incorporateTrace: the points after an execution that did something new at
    the i-th of them.
    """  #216 (line in Coconut source)
    step = steps[i]  #217 (line in Coconut source)
    point = points[i]  #218 (line in Coconut source)
    sleep = {**point.taken, **point.sleep}  #219 (line in Coconut source)
    sleeps = _coconut_iter_getitem(scan(lambda asleep, s: _awake(safe_io, s, asleep), steps[i:-1], sleep), _coconut.slice(1, None))  #220 (line in Coconut source)
    return [  #221 (line in Coconut source)
        *points[:i],  #222 (line in Coconut source)
        point._replace(  #223 (line in Coconut source)
            taken=point.taken if conservative else {  #224 (line in Coconut source)
                **point.taken,  #225 (line in Coconut source)
                step.thread: step.action},  #226 (line in Coconut source)
            todo={t: c for t, c in point.todo.items() if t != step.thread},  #228 (line in Coconut source)
            chosen=step.thread,  #229 (line in Coconut source)
            done=point.done | {step.thread}), *(  #230 (line in Coconut source)
            _Point(  #233 (line in Coconut source)
                frozenset([s.thread, *s.others]), {},  #234 (line in Coconut source)
                s.thread,  #236 (line in Coconut source)
                frozenset([s.thread,]),  #237 (line in Coconut source)
                asleep,  #238 (line in Coconut source)
                {s.thread: s.action})  #239 (line in Coconut source)
            for s, asleep in zip(steps[i + 1:], sleeps))]  #241 (line in Coconut source)


# Points to come back to:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_incorporate)  #206 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _depends_on(safe_io: bool, step: _Step, tid: int, lookahead: Lookahead) -> bool:  #249 (line in Coconut source)
    """Whether what a thread is about to do could have mattered to a step."""  #250 (line in Coconut source)
    if (isBlock(step.action) and simplifyLookahead(lookahead).isBarrier):  #251 (line in Coconut source)
        return False  #251 (line in Coconut source)
    return _coconut_tail_call_of(dependent_)(  #251 (line in Coconut source)
        safe_io, step.before, step.thread, step.action, tid, lookahead)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_depends_on)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _last_of_each(steps: _coconut.typing.Iterable[((_coconut.typing.Tuple[int, _Step]))], tid: int, pred: _coconut.typing.Callable[[_Step], bool]) -> _coconut.typing.Iterable[int]:  #256 (line in Coconut source)
    """The index of the last step of each other thread that fits pred, given steps from the last one."""  #257 (line in Coconut source)
    nothing_yet: T.Mapping[int, int] = {}  #258 (line in Coconut source)
    if TYPE_CHECKING:  #259 (line in Coconut source)
        _coconut_lambda_1 = (lambda found,  #260 (line in Coconut source)
                _coconut_lambda_arg_1: ([({**found, step.thread: i}  #261 (line in Coconut source)
                if step.thread != tid and step.thread not in found and pred(step)  #262 (line in Coconut source)
                else found) for  #263 (line in Coconut source)
            [i, step] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #260 (line in Coconut source)
    else:  #259 (line in Coconut source)
        @_coconut_match_params('2 found, _coconut_match_arg_1')  #259 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #259 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #259 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #259 (line in Coconut source)
                found = _coconut.unmatched  #259 (line in Coconut source)
                i = _coconut.unmatched  #259 (line in Coconut source)
                step = _coconut.unmatched  #259 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #259 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs)):  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (found, (i, step))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_args[0]  #259 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1]  #259 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (found, (i, step))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_1[0]  #259 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_match_temp_1[1]  #259 (line in Coconut source)
            if _coconut_match_kwargs:  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (found, (i, step))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            found = _coconut_match_set_name_found  #259 (line in Coconut source)
            i = _coconut_match_set_name_i  #259 (line in Coconut source)
            step = _coconut_match_set_name_step  #259 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #259 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (found, (i, step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)
            return {**found, step.thread: i} if step.thread != tid and step.thread not in found and pred(step) else found  #261 (line in Coconut source)

    return _coconut_tail_call_of(reduce(  #259 (line in Coconut source)
        (((lambda found,  #260 (line in Coconut source)
            _coconut_lambda_arg_1: ([({**found, step.thread: i}  #261 (line in Coconut source)
            if step.thread != tid and step.thread not in found and pred(step)  #262 (line in Coconut source)
            else found) for  #263 (line in Coconut source)
        [i, step] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #260 (line in Coconut source)
        steps,  #265 (line in Coconut source)
        nothing_yet  #266 (line in Coconut source)
        ).values)()  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_of_each)  #256 (line in Coconut source)


def _races(  #270 (line in Coconut source)
    safe_io: bool,  #271 (line in Coconut source)
    steps: _coconut.typing.Sequence[_Step],  #272 (line in Coconut source)
    choices: _coconut.typing.Sequence[Runnable],  #273 (line in Coconut source)
    killed: bool) -> _coconut.typing.Iterable[((_coconut.typing.Tuple[int, int]))]:  #274 (line in Coconut source)
    """
    The points to come back to, as the index of a step and the thread that
    could have gone on there instead: for everything that a thread was about to
    do, the last step of each other thread that it depends on. If the execution
    was ended by a bound, then its last point counts for everything, since
    nobody knows what would have come after.
    """  #282 (line in Coconut source)

    def look(  #284 (line in Coconut source)
        seen: T.Mapping[int, int],  #285 (line in Coconut source)
        k: int) -> (  #286 (line in Coconut source)
        _coconut.typing.Tuple[T.Mapping[int, int], T.List[(_coconut.typing.Tuple[int, int])]]):  #287 (line in Coconut source)
        # (what a thread is about to do stays the same until it does it, so only
        #  the steps since the last look, which seen has for each thread, are new)
        found = [  #290 (line in Coconut source)
            (i, tid)  #291 (line in Coconut source)
            for tid, lookahead in choices[k]  #292 (line in Coconut source)
            for i in _last_of_each(  #293 (line in Coconut source)
                zip(  #294 (line in Coconut source)
                    range(k, seen.get(tid, 0) - 1, -1),  #295 (line in Coconut source)
                    steps[seen.get(tid, 0):k + 1][::-1]),  #296 (line in Coconut source)
                tid,  #298 (line in Coconut source)
                lambda step: _depends_on(safe_io, step, tid, lookahead))]  #299 (line in Coconut source)
        looked = {tid: k + 1 for tid, _ in choices[k]}  #302 (line in Coconut source)
        return (  #303 (line in Coconut source)
            {t: at for t, at in {**seen, **looked}.items() if t != steps[k].thread},  #304 (line in Coconut source)
            found)  #305 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut})  #284 (line in Coconut source)


    if TYPE_CHECKING:  #308 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, k: ([(look(seen, k)) for [seen, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #311 (line in Coconut source)
    else:  #308 (line in Coconut source)
        @_coconut_tco  #308 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, k')  #308 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut.unmatched  #308 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #308 (line in Coconut source)
                seen = _coconut.unmatched  #311 (line in Coconut source)
                k = _coconut.unmatched  #311 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs))):  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seen, _), k)', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #308 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #308 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seen, _), k)', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_match_temp_2[0]  #308 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_3  #308 (line in Coconut source)
            if _coconut_match_kwargs:  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seen, _), k)', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #308 (line in Coconut source)
            k = _coconut_match_set_name_k  #308 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #308 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((seen, _), k)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
            return _coconut_tail_call_of(look)(seen, k)  #311 (line in Coconut source)

    dependencies = (  #308 (line in Coconut source)
        pair  #309 (line in Coconut source)
        for _, pairs in scan(  #310 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, k: ([(look(seen, k)) for [seen, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), range(len(steps)), ({}, []))  #311 (line in Coconut source)
        for pair in pairs)  #313 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: dependencies), lambda: (  #315 (line in Coconut source)
        (i, tid)  #316 (line in Coconut source)
        for tid, _ in (choices[len(steps) - 1] if killed and steps else ())  #317 (line in Coconut source)
        for i in _last_of_each(reversed([*enumerate(steps),]), tid, const(True))))))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_races)  #270 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def _before_interruption(steps: _coconut.typing.Sequence[_Step], i: int) -> _coconut.typing.Optional[int]:  #322 (line in Coconut source)
    """The start of the run of steps of one thread before a step, not counting commits."""  #323 (line in Coconut source)
    return _coconut_tail_call_of(next)((  #324 (line in Coconut source)
            j  #326 (line in Coconut source)
            for j in range(i - 1, 0, -1)  #327 (line in Coconut source)
            if steps[j].thread != steps[j - 1].thread  #328 (line in Coconut source)
            and not (isinstance)(steps[j].action, CommitIORef) and  #329 (line in Coconut source)
            not (isinstance)(steps[j - 1].action, CommitIORef)),  #330 (line in Coconut source)
        None)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before_interruption)  #322 (line in Coconut source)


def _conservatively(steps: _coconut.typing.Sequence[_Step], race: (_coconut.typing.Tuple[int, int])) -> _coconut.typing.Iterable[((_coconut.typing.Tuple[int, int, bool]))]:  #336 (line in Coconut source)
    """
    The points to come back to when interruptions are bounded: also where the
    thread before one started, since coming back there might not interrupt any.
    """  #340 (line in Coconut source)
    i, tid = race  #341 (line in Coconut source)
    j = _before_interruption(steps, i)  #342 (line in Coconut source)
    return [(i, tid, False),] if j is None else [(i, tid, False), (j, tid, True)]  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conservatively)  #336 (line in Coconut source)


def _with_todo(  #346 (line in Coconut source)
    points: _coconut.typing.Sequence[_Point],  #347 (line in Coconut source)
    todo: _coconut.typing.Iterable[((_coconut.typing.Tuple[int, int, bool]))],  #348 (line in Coconut source)
    untried: _coconut.typing.Sequence[T.Tuple[int, ...]]) -> _coconut.typing.Sequence[_Point]:  #349 (line in Coconut source)
    """
    incorporateBacktrackSteps: the points with the threads that should also go
    on at each, where that isn't already known to be of no use. If a thread
    couldn't have gone on there, then any other might lead to it.
    """  #355 (line in Coconut source)
    if TYPE_CHECKING:  #356 (line in Coconut source)
        _coconut_lambda_3 = (lambda found, _coconut_lambda_arg_1: ([({  #357 (line in Coconut source)
                **found,  #358 (line in Coconut source)
                i: {  #359 (line in Coconut source)
                    **found.get(i, {}), **{  #360 (line in Coconut source)
                        t: conservative or found.get(i, {}).get(t, False)  #362 (line in Coconut source)
                        for t in ([tid,] if tid in points[i].runnable else points[i].runnable)}}}) for  #363 (line in Coconut source)
            [i, tid, conservative] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #357 (line in Coconut source)
    else:  #356 (line in Coconut source)
        @_coconut_match_params('2 found, _coconut_match_arg_1')  #356 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)
            if TYPE_CHECKING:  #356 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #356 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #356 (line in Coconut source)
                _coconut_match_set_name_tid = _coconut.unmatched  #356 (line in Coconut source)
                _coconut_match_set_name_conservative = _coconut.unmatched  #356 (line in Coconut source)
                found = _coconut.unmatched  #356 (line in Coconut source)
                i = _coconut.unmatched  #356 (line in Coconut source)
                tid = _coconut.unmatched  #356 (line in Coconut source)
                conservative = _coconut.unmatched  #356 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs)):  #356 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (found, (i, tid, conservative))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_args[0]  #356 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[1]  #356 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #356 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (found, (i, tid, conservative))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_4[0]  #356 (line in Coconut source)
            _coconut_match_set_name_tid = _coconut_match_temp_4[1]  #356 (line in Coconut source)
            _coconut_match_set_name_conservative = _coconut_match_temp_4[2]  #356 (line in Coconut source)
            if _coconut_match_kwargs:  #356 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (found, (i, tid, conservative))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
            found = _coconut_match_set_name_found  #356 (line in Coconut source)
            i = _coconut_match_set_name_i  #356 (line in Coconut source)
            tid = _coconut_match_set_name_tid  #356 (line in Coconut source)
            conservative = _coconut_match_set_name_conservative  #356 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #356 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (found, (i, tid, conservative))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #356 (line in Coconut source)
            return {**found,  #358 (line in Coconut source)
                    i: {  #359 (line in Coconut source)
                        **found.get(i, {}), **{  #360 (line in Coconut source)
                            t: conservative or found.get(i, {}).get(t, False)  #362 (line in Coconut source)
                            for t in ([tid,] if tid in points[i].runnable else points[i].runnable)}}}  #363 (line in Coconut source)

    wanted = reduce(  #356 (line in Coconut source)
        (((lambda found, _coconut_lambda_arg_1: ([({  #357 (line in Coconut source)
            **found,  #358 (line in Coconut source)
            i: {  #359 (line in Coconut source)
                **found.get(i, {}), **{  #360 (line in Coconut source)
                    t: conservative or found.get(i, {}).get(t, False)  #362 (line in Coconut source)
                    for t in ([tid,] if tid in points[i].runnable else points[i].runnable)}}}) for  #363 (line in Coconut source)
        [i, tid, conservative] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #357 (line in Coconut source)
        todo,  #367 (line in Coconut source)
        {i: {t: False for t in tids} for i, tids in enumerate(untried) if tids})  #368 (line in Coconut source)
    return [  #370 (line in Coconut source)
        point._replace(todo={**{  #371 (line in Coconut source)
                t: conservative  #373 (line in Coconut source)
                for t, conservative in wanted.get(i, {}).items()  #374 (line in Coconut source)
                if t not in point.done and (conservative or t not in point.sleep)},  #375 (line in Coconut source)
            **point.todo})  #377 (line in Coconut source)
        if i in wanted  #379 (line in Coconut source)
        else point  #380 (line in Coconut source)
        for i, point in enumerate(points)]  #381 (line in Coconut source)


# Schedulers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_todo)  #346 (line in Coconut source)


class _Exploring(_coconut.NamedTuple("_Exploring", [("sleep", '_Sleep'), ("prefix", 'T.Tuple[int, ...]'), ("cstate", 'ConcurrencyState'), ("bounded", '_Bounded'), ("choices", 'T.Any'), ("ignore", 'bool'), ("bound_kill", 'bool')])):  #388 (line in Coconut source)
    """
    data DPORSchedState k
    -- the state of a scheduler that follows a prefix and then explores: what's
    --  asleep, the choices so far (as a linked list of the threads that could go
    --  on, and those that were left for later), and whether it ended because
    --  everything was asleep, or over a bound
    """  #403 (line in Coconut source)


    __slots__ = ()  #388 (line in Coconut source)
    _coconut_is_data = True  #388 (line in Coconut source)
    __match_args__ = ('sleep', 'prefix', 'cstate', 'bounded', 'choices', 'ignore', 'bound_kill')  #388 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #388 (line in Coconut source)
    def __eq__(self, other):  #388 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #388 (line in Coconut source)
    def __hash__(self):  #388 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #388 (line in Coconut source)
    if not TYPE_CHECKING:  #388 (line in Coconut source)
        sleep: _Sleep  #388 (line in Coconut source)
        prefix: T.Tuple[int, ...]  #388 (line in Coconut source)
        cstate: ConcurrencyState  #388 (line in Coconut source)
        bounded: _Bounded  #388 (line in Coconut source)
        choices: T.Any  #388 (line in Coconut source)
        ignore: bool  #388 (line in Coconut source)
        bound_kill: bool  #388 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #388 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #388 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #388 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #388 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #388 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sleep, prefix, cstate, bounded, choices, ignore, bound_kill,) = _coconut.data_field_getters(7)  #388 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #388 (line in Coconut source)
    def __new__(cls,  #388 (line in Coconut source)
        sleep: _Sleep,  #389 (line in Coconut source)
        prefix: T.Tuple[int, ...],  #390 (line in Coconut source)
        cstate: ConcurrencyState,  #391 (line in Coconut source)
        bounded: _Bounded=_Bounded(),  #392 (line in Coconut source)
        choices: T.Any=(),  #393 (line in Coconut source)
        ignore: bool=False,  #394 (line in Coconut source)
        bound_kill: bool=False):  #395 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sleep, prefix, cstate, bounded, choices, ignore, bound_kill))  #388 (line in Coconut source)
    if not TYPE_CHECKING:  #388 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3]}  #388 (line in Coconut source)
        _field_defaults = {"bounded": __new__.__defaults__[0], "choices": __new__.__defaults__[1], "ignore": __new__.__defaults__[2], "bound_kill": __new__.__defaults__[3]}  #388 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sleep', 'prefix', 'cstate', 'bounded', 'choices', 'ignore', 'bound_kill'))  #388 (line in Coconut source)

def _kills_others(tid: int, lookahead: Lookahead) -> bool:  #406 (line in Coconut source)
    return tid == initialThread and lookahead == WillStop()  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kills_others)  #406 (line in Coconut source)


def _last_if(pred: _coconut.typing.Callable[[int], bool], tids: _coconut.typing.Iterable[int]) -> T.List[int]:  #410 (line in Coconut source)
    """Some threads, with those that fit pred at the end."""  #411 (line in Coconut source)
    chosen, others = partition(pred, tids)  #412 (line in Coconut source)
    return [*others, *chosen]  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_if)  #410 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def _first_choices(  #416 (line in Coconut source)
    prior: Prior,  #417 (line in Coconut source)
    actions: T.Mapping[int, Lookahead],  #418 (line in Coconut source)
    possible: T.List[int]  #419 (line in Coconut source)
    ) -> T.List[int]:  #420 (line in Coconut source)
    """
    Which threads to try, in order: only the last one, if it can go on, or else
    all of them, with those that yield (or just did) last, and with the end of
    the main thread, which ends the others, after everything else.
    """  #425 (line in Coconut source)
    going_on = (  #426 (line in Coconut source)
        prior is not None and not didYield(prior[1]) and prior[0] in possible)  #427 (line in Coconut source)
    yielding = lambda tid: willYield(actions[tid]) or prior is not None and prior[0] == tid  #429 (line in Coconut source)
    first = (  #430 (line in Coconut source)
        [prior[0],] if prior is not None and going_on  #431 (line in Coconut source)
        else _last_if(yielding, list(actions)))  #432 (line in Coconut source)
    if any((_kills_others(tid, actions[tid]) for tid in first)):  #434 (line in Coconut source)
        return _coconut_tail_call_of(_last_if)(lambda tid: _kills_others(tid, actions[tid]), list(actions))  #435 (line in Coconut source)
    return first  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_choices)  #416 (line in Coconut source)


def _explore(  #439 (line in Coconut source)
    safe_io: bool,  #440 (line in Coconut source)
    bounds: Bounds,  #441 (line in Coconut source)
    length_bound: _coconut.typing.Optional[int],  #442 (line in Coconut source)
    prior: Prior,  #443 (line in Coconut source)
    threads: Runnable,  #444 (line in Coconut source)
    cstate: ConcurrencyState,  #445 (line in Coconut source)
    state: _Exploring) -> (  #446 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Optional[int], _Exploring]):  #447 (line in Coconut source)
    """dporSched: the next step of an execution that explores something new."""  #448 (line in Coconut source)
    actions = dict(threads)  #449 (line in Coconut source)
    after = lambda tid: _within(  #450 (line in Coconut source)
        bounds,  #451 (line in Coconut source)
        length_bound,  #452 (line in Coconut source)
        state.bounded,  #453 (line in Coconut source)
        prior,  #454 (line in Coconut source)
        decisionOf(None if prior is None else prior[0], actions, tid),  #455 (line in Coconut source)
        actions)  #456 (line in Coconut source)
    possible = [tid for tid in actions if after(tid) is not None]  #458 (line in Coconut source)
    choosing = lambda left: state._replace(  #459 (line in Coconut source)
        cstate=cstate,  #460 (line in Coconut source)
        choices=((tuple(((t, actions[t]) for t in possible)), tuple(left)), state.choices))  #461 (line in Coconut source)
    if state.prefix:  #463 (line in Coconut source)
        tid = state.prefix[0]  #464 (line in Coconut source)
        bounded = after(tid) if tid in actions else state.bounded  #465 (line in Coconut source)
        if bounded is None:  #466 (line in Coconut source)
            return (None, state._replace(bound_kill=True))  #467 (line in Coconut source)
        return (tid, choosing(())._replace(prefix=state.prefix[1:], bounded=bounded))  #468 (line in Coconut source)
    wanted = _first_choices(prior, actions, possible)  #469 (line in Coconut source)
    choices = [tid for tid in wanted if tid in possible]  #470 (line in Coconut source)
    sleep = {  #471 (line in Coconut source)
        t: action  #472 (line in Coconut source)
        for t, action in state.sleep.items()  #473 (line in Coconut source)
        if prior is None or not dependent(safe_io, state.cstate, *prior, t, action)}  #474 (line in Coconut source)
    awake = [tid for tid in choices if tid not in sleep]  #476 (line in Coconut source)
    if not awake:  #477 (line in Coconut source)
        return (  #478 (line in Coconut source)
            None,  #479 (line in Coconut source)
            choosing(())._replace(ignore=bool(choices), bound_kill=not choices))  #480 (line in Coconut source)
    chosen, *left = awake  #482 (line in Coconut source)
    return (chosen, choosing(left)._replace(  #483 (line in Coconut source)
        sleep=sleep, bounded=T.cast(_Bounded, after(chosen))))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explore)  #439 (line in Coconut source)


def _listed(linked: T.Any) -> T.List[T.Any]:  #488 (line in Coconut source)
    return [*unfold(lambda xs: xs or None, linked),][::-1]  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #488 (line in Coconut source)


class _Weighted(_coconut.NamedTuple("_Weighted", [("weights", 'T.Mapping[int, int]'), ("length_bound", '_coconut.typing.Optional[int]'), ("gen", 'T.Any')])):  #492 (line in Coconut source)
    """
    data RandSchedState g
    """  #495 (line in Coconut source)


    __slots__ = ()  #492 (line in Coconut source)
    _coconut_is_data = True  #492 (line in Coconut source)
    __match_args__ = ('weights', 'length_bound', 'gen')  #492 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #492 (line in Coconut source)
    def __eq__(self, other):  #492 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #492 (line in Coconut source)
    def __hash__(self):  #492 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #492 (line in Coconut source)
    if not TYPE_CHECKING:  #492 (line in Coconut source)
        weights: T.Mapping[int, int]  #492 (line in Coconut source)
        length_bound: _coconut.typing.Optional[int]  #492 (line in Coconut source)
        gen: T.Any  #492 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #492 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #492 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #492 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #492 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #492 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weights, length_bound, gen,) = _coconut.data_field_getters(3)  #492 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #492 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weights', 'length_bound', 'gen'))  #492 (line in Coconut source)

@_coconut_tco  #498 (line in Coconut source)
def _pick(weighted: _coconut.typing.Iterable[((_coconut.typing.Tuple[int, int]))], n: int) -> int:  #498 (line in Coconut source)
    """The thread whose weight is the one that covers n."""  #499 (line in Coconut source)
    tids, weights = zip(*weighted)  #500 (line in Coconut source)
    return _coconut_tail_call_of(next)((tid for tid, total in zip(tids, scan((_coconut.operator.add), weights)) if n < total))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pick)  #498 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def _weigh(weigh: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[int, T.Any])], state: _Weighted, tid: int) -> _Weighted:  #504 (line in Coconut source)
    """Gives a thread a weight, if it's new."""  #505 (line in Coconut source)
    if tid in state.weights:  #506 (line in Coconut source)
        return state  #507 (line in Coconut source)
    weight, gen = weigh(state.gen)  #508 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(weights={**state.weights, tid: weight}, gen=gen)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weigh)  #504 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def _random_scheduler(weigh: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[int, T.Any])]) -> Scheduler[_Weighted]:  #512 (line in Coconut source)
    """
    randSched :: RandomGen g => (g -> (Int, g)) -> Scheduler (RandSchedState g)
    -- chooses threads by the weights that they get when they start
    """  #516 (line in Coconut source)

    def choose(  #518 (line in Coconut source)
        _prior: Prior,  #519 (line in Coconut source)
        threads: Runnable,  #520 (line in Coconut source)
        _cstate: T.Any,  #521 (line in Coconut source)
        state: _Weighted) -> (  #522 (line in Coconut source)
        _coconut.typing.Tuple[_coconut.typing.Optional[int], _Weighted]):  #523 (line in Coconut source)
        if state.length_bound == 0:  #524 (line in Coconut source)
            return (None, state)  #525 (line in Coconut source)
        weighted = reduce(lambda s, t: _weigh(weigh, s, t[0]), threads, state)  #526 (line in Coconut source)
        weights = [(tid, weighted.weights[tid]) for tid, _ in threads]  #527 (line in Coconut source)
        n, gen = randomR((0, sum((w for _, w in weights)) - 1), weighted.gen)  #528 (line in Coconut source)
        left = None if state.length_bound is None else state.length_bound - 1  #529 (line in Coconut source)
        return (_pick(weights, n), _Weighted(dict(weights), left, gen))  #530 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose, None,  #518 (line in Coconut source)
        lambda: {"Prior": lambda: Prior,  #519 (line in Coconut source)
        "Runnable": lambda: Runnable,  #520 (line in Coconut source)
        "T": lambda: T, "_Weighted": lambda: _Weighted,  #521 (line in Coconut source)
        "_coconut": lambda: _coconut, "int": lambda: int})  #523 (line in Coconut source)


    return _coconut_tail_call_of(Scheduler)(choose)  #532 (line in Coconut source)


# Simplification:


#: the steps of an execution, as each one's thread and what it did
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_scheduler)  #512 (line in Coconut source)


if TYPE_CHECKING:  #539 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", 'T.Tuple[(_coconut.typing.Tuple[int, ThreadAction]), ...]')  # type: _coconut.typing.TypeAlias  #539 (line in Coconut source)
else:  #539 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', 'T.Tuple[(_coconut.typing.Tuple[int, ThreadAction]), ...]', _coconut.globals())  #539 (line in Coconut source)



class _Simplifier(_coconut.NamedTuple("_Simplifier", [("safe_io", 'bool'), ("memtype", 'MemType'), ("start", 'ConcurrencyState')])):  #542 (line in Coconut source)
    """How to look for a simpler execution with the same result, by changing the order of independent steps."""  #543 (line in Coconut source)

    __slots__ = ()  #542 (line in Coconut source)
    _coconut_is_data = True  #542 (line in Coconut source)
    __match_args__ = ('safe_io', 'memtype', 'start')  #542 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #542 (line in Coconut source)
    def __eq__(self, other):  #542 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #542 (line in Coconut source)
    def __hash__(self):  #542 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #542 (line in Coconut source)
    if not TYPE_CHECKING:  #542 (line in Coconut source)
        safe_io: bool  #542 (line in Coconut source)
        memtype: MemType  #542 (line in Coconut source)
        start: ConcurrencyState  #542 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #542 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #542 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #542 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #542 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #542 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (safe_io, memtype, start,) = _coconut.data_field_getters(3)  #542 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #542 (line in Coconut source)

    @_coconut_tco  #545 (line in Coconut source)
    def after(  #545 (line in Coconut source)
        self,  #546 (line in Coconut source)
        cstate: ConcurrencyState,  #547 (line in Coconut source)
        step: (_coconut.typing.Tuple[int, ThreadAction])  #548 (line in Coconut source)
        ) -> ConcurrencyState:  #549 (line in Coconut source)
        return _coconut_tail_call_of(cstate.after)(self.memtype, *step)  #550 (line in Coconut source)


    @_coconut_tco  #552 (line in Coconut source)
    def can_swap(  #552 (line in Coconut source)
        self,  #553 (line in Coconut source)
        cstate: ConcurrencyState,  #554 (line in Coconut source)
        first: (_coconut.typing.Tuple[int, ThreadAction]),  #555 (line in Coconut source)
        second: (_coconut.typing.Tuple[int, ThreadAction])  #556 (line in Coconut source)
        ) -> bool:  #557 (line in Coconut source)
        return _coconut_tail_call_of(independent)(self.safe_io, cstate, *first, *second)  #558 (line in Coconut source)


    @_coconut_tco  #560 (line in Coconut source)
    def simplified(self, path: _Path) -> _Path:  #560 (line in Coconut source)
        """Until nothing changes, as long as that takes at most as many times as there are steps."""  #561 (line in Coconut source)
        start = self.without_commits(self.sorted(path))  #562 (line in Coconut source)
        return _coconut_tail_call_of(self.improved)(len(start), start)  #563 (line in Coconut source)


    @_coconut_tco  #565 (line in Coconut source)
    def improved(self, n: int, path: _Path) -> _Path:  #565 (line in Coconut source)
        while True:  #565 (line in Coconut source)
            new = self.pushed(self.pulled(path))  #566 (line in Coconut source)
            if n == 0 or new == path:  #567 (line in Coconut source)
                return path  #567 (line in Coconut source)
            _coconut_tre_method_0 = self.improved  #567 (line in Coconut source)
            try:  #567 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #567 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #567 (line in Coconut source)
                _coconut_tre_check_0 = False  #567 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #567 (line in Coconut source)
                (n, path,) = (n - 1, new,)  #567 (line in Coconut source)
                continue  #567 (line in Coconut source)
            else:  #567 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(n - 1, new)  #567 (line in Coconut source)
            return None  #565 (line in Coconut source)

    if not TYPE_CHECKING:  #565 (line in Coconut source)
        global _coconut_recursive_func_0  #565 (line in Coconut source)
        _coconut_recursive_func_0 = improved  #565 (line in Coconut source)


    @_coconut_tco  #569 (line in Coconut source)
    def sorted(self, path: _Path) -> _Path:  #569 (line in Coconut source)
        """lexicoNormalForm: with lower threads first."""  #570 (line in Coconut source)
        while True:  #569 (line in Coconut source)
            new = self._sorted_once(path)  #571 (line in Coconut source)
            if new == path:  #572 (line in Coconut source)
                return path  #572 (line in Coconut source)
            _coconut_tre_method_0 = self.sorted  #572 (line in Coconut source)
            try:  #572 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_1 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #572 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #572 (line in Coconut source)
                _coconut_tre_check_0 = False  #572 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #572 (line in Coconut source)
                (path,) = (new,)  #572 (line in Coconut source)
                continue  #572 (line in Coconut source)
            else:  #572 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(new)  #572 (line in Coconut source)
            return None  #569 (line in Coconut source)

    if not TYPE_CHECKING:  #569 (line in Coconut source)
        global _coconut_recursive_func_1  #569 (line in Coconut source)
        _coconut_recursive_func_1 = sorted  #569 (line in Coconut source)


    def _sorted_once(self, path: _Path) -> _Path:  #574 (line in Coconut source)
        if not path:  #575 (line in Coconut source)
            return path  #576 (line in Coconut source)

        def move(state: T.Any, step: (_coconut.typing.Tuple[int, ThreadAction])) -> T.Any:  #578 (line in Coconut source)
            cstate, held, _ = state  #579 (line in Coconut source)
            first, second = (  #580 (line in Coconut source)
                (step, held)  #581 (line in Coconut source)
                if self.can_swap(cstate, held, step) and held[0] > step[0]  #582 (line in Coconut source)
                else (held, step))  #583 (line in Coconut source)
            return (self.after(cstate, first), second, first)  #585 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(move, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "ThreadAction": lambda: ThreadAction})  #578 (line in Coconut source)


        moves = list(scan(move, path[1:], (self.start, path[0], None)))  #587 (line in Coconut source)
        return (*(first for _, _, first in moves[1:]), moves[-1][1])  #588 (line in Coconut source)


    @_coconut_tco  #590 (line in Coconut source)
    def without_commits(self, path: _Path) -> _Path:  #590 (line in Coconut source)
        """dropCommits: without those that a synchronizing step just after would have made anyway."""  #591 (line in Coconut source)
        if (isinstance)(self.memtype, SequentialConsistency):  #594 (line in Coconut source)
            return path  #594 (line in Coconut source)
        return _coconut_tail_call_of(self._drop_commits)(self.start, path, ())  #595 (line in Coconut source)


    @_coconut_tco  #598 (line in Coconut source)
    def _drop_commits(  #598 (line in Coconut source)
        self,  #599 (line in Coconut source)
        cstate: ConcurrencyState,  #600 (line in Coconut source)
        path: _Path,  #601 (line in Coconut source)
        before: T.Any  #602 (line in Coconut source)
        ) -> _Path:  #603 (line in Coconut source)
        while True:  #598 (line in Coconut source)
            if len(path) < 2:  #604 (line in Coconut source)
                return (*_listed(before), *path)  #605 (line in Coconut source)
            first, second, *rest = path  #606 (line in Coconut source)
            _coconut_case_match_to_0 = first[1]  #607 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #608 (line in Coconut source)
            if TYPE_CHECKING:  #608 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #608 (line in Coconut source)
                r = _coconut.unmatched  #608 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CommitIORef if TYPE_CHECKING or _coconut_type(CommitIORef) is _coconut_type else _coconut_checkable(CommitIORef)):  #608 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, CommitIORef, 'CommitIORef', 2)  # type: _coconut_matched_fields  #608 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #608 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_5[1]  #608 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #608 (line in Coconut source)
            if _coconut_case_match_check_0:  #608 (line in Coconut source)
                r = _coconut_match_set_name_r  #608 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #608 (line in Coconut source)
                if TYPE_CHECKING:  #608 (line in Coconut source)
                    assert _coconut.isinstance(first[1], CommitIORef)  #608 (line in Coconut source)
                if simplifyAction(second[1]).isBarrier and cstate.buffered.get(r) == 1:  #609 (line in Coconut source)
                    _coconut_tre_method_0 = self._drop_commits  #610 (line in Coconut source)
                    try:  #610 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_2 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #610 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #610 (line in Coconut source)
                        _coconut_tre_check_0 = False  #610 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #610 (line in Coconut source)
                        (cstate, path, before,) = (cstate, (second, *rest), before,)  #610 (line in Coconut source)
                        continue  #610 (line in Coconut source)
                    else:  #610 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(cstate, (second, *rest), before)  #610 (line in Coconut source)

                if self.can_swap(cstate, first, second):  #611 (line in Coconut source)
                    _coconut_tre_method_0 = self._drop_commits  #612 (line in Coconut source)
                    try:  #612 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_2 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #612 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #613 (line in Coconut source)
                        _coconut_tre_check_0 = False  #613 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #613 (line in Coconut source)
                        (cstate, path, before,) = (self.after(cstate, second), (first, *rest), (second, before),)  #613 (line in Coconut source)
                        continue  #613 (line in Coconut source)
                    else:  #613 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(self.after(cstate, second), (first, *rest), (second, before))  #613 (line in Coconut source)

            else:  #615 (line in Coconut source)
                pass  #616 (line in Coconut source)
            _coconut_tre_method_0 = self._drop_commits  #617 (line in Coconut source)
            try:  #617 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_2 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #617 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #618 (line in Coconut source)
                _coconut_tre_check_0 = False  #618 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #618 (line in Coconut source)
                (cstate, path, before,) = (self.after(cstate, first), (second, *rest), (first, before),)  #618 (line in Coconut source)
                continue  #618 (line in Coconut source)
            else:  #618 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(self.after(cstate, first), (second, *rest), (first, before))  #618 (line in Coconut source)
            return None  #598 (line in Coconut source)

    if not TYPE_CHECKING:  #598 (line in Coconut source)
        global _coconut_recursive_func_2  #598 (line in Coconut source)
        _coconut_recursive_func_2 = _drop_commits  #598 (line in Coconut source)


    @_coconut_tco  #621 (line in Coconut source)
    def pulled(self, path: _Path) -> _Path:  #621 (line in Coconut source)
        return _coconut_tail_call_of(self._pull)(self.start, path, ())  #621 (line in Coconut source)


    @_coconut_tco  #623 (line in Coconut source)
    def _pull(self, cstate: ConcurrencyState, path: _Path, before: T.Any) -> _Path:  #623 (line in Coconut source)
        """pullBack: with the next step of each thread right after its last, where it can be."""  #624 (line in Coconut source)
        while True:  #623 (line in Coconut source)
            if len(path) < 2:  #625 (line in Coconut source)
                return (*_listed(before), *path)  #626 (line in Coconut source)
            first, *others = path  #627 (line in Coconut source)
            new_cstate = self.after(cstate, first)  #628 (line in Coconut source)
            rest = (  #629 (line in Coconut source)
                tuple(others) if first[0] == others[0][0]  #630 (line in Coconut source)
                else self._earlier(new_cstate, tuple(others), first[0]))  #631 (line in Coconut source)
            _coconut_tre_method_0 = self._pull  #633 (line in Coconut source)
            try:  #633 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_3 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #633 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #633 (line in Coconut source)
                _coconut_tre_check_0 = False  #633 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #633 (line in Coconut source)
                (cstate, path, before,) = (new_cstate, rest, (first, before),)  #633 (line in Coconut source)
                continue  #633 (line in Coconut source)
            else:  #633 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(new_cstate, rest, (first, before))  #633 (line in Coconut source)
            return None  #623 (line in Coconut source)

    if not TYPE_CHECKING:  #623 (line in Coconut source)
        global _coconut_recursive_func_3  #623 (line in Coconut source)
        _coconut_recursive_func_3 = _pull  #623 (line in Coconut source)


    def _earlier(self, cstate: ConcurrencyState, path: _Path, tid: int) -> _Path:  #635 (line in Coconut source)
        """A path with the next step of a thread first, if it can be."""  #636 (line in Coconut source)
        i = next((i for i, (t, _) in enumerate(path) if t == tid), None)  #637 (line in Coconut source)
        if i is None:  #638 (line in Coconut source)
            return path  #639 (line in Coconut source)
        states = list(scan(self.after, path[:i], cstate))  #640 (line in Coconut source)
        if all(  #641 (line in Coconut source)
            (self.can_swap(state, step, path[i]) for state, step in zip(states, path[:i]))):  #642 (line in Coconut source)
            return (path[i], *path[:i], *path[i + 1:])  #644 (line in Coconut source)
        return path  #645 (line in Coconut source)


    @_coconut_tco  #647 (line in Coconut source)
    def pushed(self, path: _Path) -> _Path:  #647 (line in Coconut source)
        return _coconut_tail_call_of(self._push)(self.start, path, ())  #647 (line in Coconut source)


    @_coconut_tco  #649 (line in Coconut source)
    def _push(self, cstate: ConcurrencyState, path: _Path, before: T.Any) -> _Path:  #649 (line in Coconut source)
        """pushForward: with the last step of each thread right before its next, where it can be."""  #650 (line in Coconut source)
        while True:  #649 (line in Coconut source)
            if len(path) < 2:  #651 (line in Coconut source)
                return (*_listed(before), *path)  #652 (line in Coconut source)
            first, *others = path  #653 (line in Coconut source)
            moved = (  #654 (line in Coconut source)
                None  #655 (line in Coconut source)
                if first[0] == others[0][0]  #656 (line in Coconut source)
                else self._later(cstate, tuple(others), first))  #657 (line in Coconut source)
            if moved is None:  #659 (line in Coconut source)
                _coconut_tre_method_0 = self._push  #660 (line in Coconut source)
                try:  #660 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #660 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #660 (line in Coconut source)
                    _coconut_tre_check_0 = False  #660 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #660 (line in Coconut source)
                    (cstate, path, before,) = (self.after(cstate, first), tuple(others), (first, before),)  #660 (line in Coconut source)
                    continue  #660 (line in Coconut source)
                else:  #660 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(self.after(cstate, first), tuple(others), (first, before))  #660 (line in Coconut source)

            _coconut_tre_method_0 = self._push  #661 (line in Coconut source)
            try:  #661 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #661 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #661 (line in Coconut source)
                _coconut_tre_check_0 = False  #661 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #661 (line in Coconut source)
                (cstate, path, before,) = (cstate, moved, before,)  #661 (line in Coconut source)
                continue  #661 (line in Coconut source)
            else:  #661 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(cstate, moved, before)  #661 (line in Coconut source)
            return None  #649 (line in Coconut source)

    if not TYPE_CHECKING:  #649 (line in Coconut source)
        global _coconut_recursive_func_4  #649 (line in Coconut source)
        _coconut_recursive_func_4 = _push  #649 (line in Coconut source)


    def _later(  #663 (line in Coconut source)
        self,  #664 (line in Coconut source)
        cstate: ConcurrencyState,  #665 (line in Coconut source)
        path: _Path,  #666 (line in Coconut source)
        step: (_coconut.typing.Tuple[int, ThreadAction])) -> _coconut.typing.Optional[_Path]:  #667 (line in Coconut source)
        """A path with a step before the next one of its thread, if there is one and it can be."""  #669 (line in Coconut source)
        i = next((i for i, (t, _) in enumerate(path) if t == step[0]), None)  #670 (line in Coconut source)
        if i is None:  #671 (line in Coconut source)
            return None  #672 (line in Coconut source)
        states = scan(self.after, path[:i], cstate)  #673 (line in Coconut source)
        if all(  #674 (line in Coconut source)
            (self.can_swap(state, step, other) for state, other in zip(states, path[:i]))):  #675 (line in Coconut source)
            return (*path[:i], step, *path[i:])  #677 (line in Coconut source)
        return None  #678 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('safe_io', 'memtype', 'start'))  #678 (line in Coconut source)

class _Renumbering(_coconut.NamedTuple("_Renumbering", [("threads", 'T.Mapping[int, int]'), ("next_thread", 'int'), ("iorefs", 'T.Mapping[int, int]'), ("next_ioref", 'int')])):  #681 (line in Coconut source)
    """The new numbers of the threads and the IORefs of a path whose steps are in another order."""  #687 (line in Coconut source)

    __slots__ = ()  #681 (line in Coconut source)
    _coconut_is_data = True  #681 (line in Coconut source)
    __match_args__ = ('threads', 'next_thread', 'iorefs', 'next_ioref')  #681 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #681 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #681 (line in Coconut source)
    def __eq__(self, other):  #681 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #681 (line in Coconut source)
    def __hash__(self):  #681 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #681 (line in Coconut source)
    if not TYPE_CHECKING:  #681 (line in Coconut source)
        threads: T.Mapping[int, int]  #681 (line in Coconut source)
        next_thread: int  #681 (line in Coconut source)
        iorefs: T.Mapping[int, int]  #681 (line in Coconut source)
        next_ioref: int  #681 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #681 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #681 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #681 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #681 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #681 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (threads, next_thread, iorefs, next_ioref,) = _coconut.data_field_getters(4)  #681 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #681 (line in Coconut source)

    @_coconut_tco  #689 (line in Coconut source)
    def thread(self, tid: int) -> int:  #689 (line in Coconut source)
        return _coconut_tail_call_of(self.threads.get)(tid, tid)  #689 (line in Coconut source)


    @_coconut_tco  #691 (line in Coconut source)
    def threads_of(self, tids: T.Tuple[int, ...]) -> T.Tuple[int, ...]:  #691 (line in Coconut source)
        return _coconut_tail_call_of(tuple)(map(self.thread, tids))  #692 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('threads', 'next_thread', 'iorefs', 'next_ioref'))  #692 (line in Coconut source)

if TYPE_CHECKING:  #695 (line in Coconut source)
    def _renumber(numbers: _Renumbering, action: ThreadAction) -> (_coconut.typing.Tuple[_Renumbering, ThreadAction]):  #695 (line in Coconut source)
        """An action with the new numbers, and those after it."""  #695 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Fork, 'Fork', 1)  # type: _coconut_matched_fields  #698 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NewIORef, 'NewIORef', 1)  # type: _coconut_matched_fields  #705 (line in Coconut source)
        if _coconut.isinstance(action, Fork):  #699 (line in Coconut source)
            t = _coconut.data_fields_tuple(_coconut.fields_of(Fork)(action))[0]  #699 (line in Coconut source)
            return (numbers._replace(  #699 (line in Coconut source)
                    threads={**numbers.threads, t: numbers.next_thread},  #700 (line in Coconut source)
                    next_thread=numbers.next_thread + 1),  #701 (line in Coconut source)
                Fork(numbers.next_thread))  #703 (line in Coconut source)
        if _coconut.isinstance(action, NewIORef):  #706 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(NewIORef)(action))[0]  #706 (line in Coconut source)
            return (numbers._replace(  #706 (line in Coconut source)
                    iorefs={**numbers.iorefs, r: numbers.next_ioref},  #707 (line in Coconut source)
                    next_ioref=numbers.next_ioref + 1),  #708 (line in Coconut source)
                NewIORef(numbers.next_ioref))  #710 (line in Coconut source)
        return (numbers, action._replace(**{  #712 (line in Coconut source)
            field: renumber(numbers, value)  #713 (line in Coconut source)
            for field, value in zip(action._fields, tuple.__iter__(action))  #714 (line in Coconut source)
            if (renumber := _RENUMBERED.get(field)) is not None}))  #715 (line in Coconut source)


#: the new value of each field of an action that has the numbers of threads or IORefs
else:  #695 (line in Coconut source)
    @_coconut_match_params('0 numbers, action', {"numbers": '_Renumbering', "action": 'ThreadAction', "return": '(_coconut.typing.Tuple[_Renumbering, ThreadAction])'})  #695 (line in Coconut source)
    def _renumber(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #695 (line in Coconut source)
        """An action with the new numbers, and those after it."""  #695 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #695 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #695 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #695 (line in Coconut source)
        if not _coconut_match_check_0:  #698 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("numbers" not in _coconut_match_kwargs):  #698 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_args[0]  #698 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #698 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Fork if TYPE_CHECKING or _coconut_type(Fork) is _coconut_type else _coconut_checkable(Fork)):  #698 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Fork, 'Fork', 1)  # type: _coconut_matched_fields  #698 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #698 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_7[0]  #698 (line in Coconut source)
                        if not _coconut_match_kwargs:  #698 (line in Coconut source)
                            _coconut_match_check_0 = True  #698 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #698 (line in Coconut source)
                        _coconut_match_check_0 = None  #698 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Fork, 'Fork', 1, ())  #698 (line in Coconut source)
            if _coconut_match_check_0:  #698 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #698 (line in Coconut source)
                t = _coconut_match_set_name_t  #698 (line in Coconut source)

                return (numbers._replace(  #699 (line in Coconut source)
                        threads={**numbers.threads, t: numbers.next_thread},  #700 (line in Coconut source)
                        next_thread=numbers.next_thread + 1),  #701 (line in Coconut source)
                    Fork(numbers.next_thread))  #703 (line in Coconut source)

        if not _coconut_match_check_0:  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("numbers" not in _coconut_match_kwargs):  #705 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_args[0]  #705 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #705 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, NewIORef if TYPE_CHECKING or _coconut_type(NewIORef) is _coconut_type else _coconut_checkable(NewIORef)):  #705 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, NewIORef, 'NewIORef', 1)  # type: _coconut_matched_fields  #705 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #705 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_9[0]  #705 (line in Coconut source)
                        if not _coconut_match_kwargs:  #705 (line in Coconut source)
                            _coconut_match_check_0 = True  #705 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #705 (line in Coconut source)
                        _coconut_match_check_0 = None  #705 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, NewIORef, 'NewIORef', 1, ())  #705 (line in Coconut source)
            if _coconut_match_check_0:  #705 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #705 (line in Coconut source)
                r = _coconut_match_set_name_r  #705 (line in Coconut source)

                return (numbers._replace(  #706 (line in Coconut source)
                        iorefs={**numbers.iorefs, r: numbers.next_ioref},  #707 (line in Coconut source)
                        next_ioref=numbers.next_ioref + 1),  #708 (line in Coconut source)
                    NewIORef(numbers.next_ioref))  #710 (line in Coconut source)

        if not _coconut_match_check_0:  #712 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("numbers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)):  #712 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("numbers")  #712 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #712 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_temp_10  #712 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_11  #712 (line in Coconut source)
                if not _coconut_match_kwargs:  #712 (line in Coconut source)
                    _coconut_match_check_0 = True  #712 (line in Coconut source)
            if _coconut_match_check_0:  #712 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #712 (line in Coconut source)
                action = _coconut_match_set_name_action  #712 (line in Coconut source)

                return (numbers, action._replace(**{  #712 (line in Coconut source)
                    field: renumber(numbers, value)  #713 (line in Coconut source)
                    for field, value in zip(action._fields, tuple.__iter__(action))  #714 (line in Coconut source)
                    if (renumber := _RENUMBERED.get(field)) is not None}))  #715 (line in Coconut source)




        if not _coconut_match_check_0:  #695 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _renumber', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #695 (line in Coconut source)




_RENUMBERED: T.Dict[str, _coconut.typing.Callable[[_Renumbering, T.Any], T.Any]] = {  #720 (line in Coconut source)
    "thread": lambda numbers, t: numbers.thread(t),  #721 (line in Coconut source)
    "ioref": lambda numbers, r: numbers.iorefs.get(r, r),  #722 (line in Coconut source)
    "woken": lambda numbers, tids: numbers.threads_of(tids)}  #723 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #720 (line in Coconut source)


if TYPE_CHECKING:  #727 (line in Coconut source)
    def _renumbered_step(memtype: MemType, numbers: _Renumbering, step: (_coconut.typing.Tuple[int, ThreadAction])) -> (_coconut.typing.Tuple[_Renumbering, (_coconut.typing.Tuple[int, ThreadAction])]):  #727 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #727 (line in Coconut source)
            if _coconut.isinstance(step, _coconut.tuple) and _coconut.len(step) == 2:  #727 (line in Coconut source)
                pass  #727 (line in Coconut source)
            else:  #727 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(step, step if not _coconut.isinstance(step, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #727 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((step,)))  #733 (line in Coconut source)
        if _coconut.isinstance(step, _coconut.abc.Sequence) and _coconut.len(step) == 2:  #733 (line in Coconut source)
            tid = step[0]  # pyright: ignore[reportGeneralTypeIssues]  #733 (line in Coconut source)
            action = step[1]  # pyright: ignore[reportGeneralTypeIssues]  #733 (line in Coconut source)
            new_numbers, new_action = _renumber(numbers, action)  #734 (line in Coconut source)
            return (new_numbers, (_new_thread(memtype, numbers, tid, new_action), new_action))  #735 (line in Coconut source)


        raise _coconut.NotImplementedError  #727 (line in Coconut source)
else:  #727 (line in Coconut source)
    @_coconut_match_params('3 memtype, numbers, step', {"memtype": 'MemType', "numbers": '_Renumbering', "step": '(_coconut.typing.Tuple[int, ThreadAction])', "return": '(_coconut.typing.Tuple[_Renumbering, (_coconut.typing.Tuple[int, ThreadAction])])'})  #727 (line in Coconut source)
    def _renumbered_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #727 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #727 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #727 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #727 (line in Coconut source)
        if not _coconut_match_check_1:  #733 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("memtype" not in _coconut_match_kwargs) and ("numbers" not in _coconut_match_kwargs):  #733 (line in Coconut source)
                _coconut_match_set_name_memtype = _coconut_match_args[0]  #733 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_args[1]  #733 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #733 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2):  #733 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut_match_temp_12[0]  #733 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_12[1]  #733 (line in Coconut source)
                    if not _coconut_match_kwargs:  #733 (line in Coconut source)
                        _coconut_match_check_1 = True  #733 (line in Coconut source)
            if _coconut_match_check_1:  #733 (line in Coconut source)
                memtype = _coconut_match_set_name_memtype  #733 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #733 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #733 (line in Coconut source)
                action = _coconut_match_set_name_action  #733 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #733 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(memtype, numbers, (tid, action))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #733 (line in Coconut source)

                new_numbers, new_action = _renumber(numbers, action)  #734 (line in Coconut source)
                return (new_numbers, (_new_thread(memtype, numbers, tid, new_action), new_action))  #735 (line in Coconut source)



        if _coconut_match_check_1 is False:  #727 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _renumbered_step', _coconut_match_args, _coconut_match_kwargs)  #727 (line in Coconut source)




if TYPE_CHECKING:  #738 (line in Coconut source)
    @_coconut_tco  #738 (line in Coconut source)
    def _new_thread(memtype: MemType, numbers: _Renumbering, tid: int, action: ThreadAction) -> int:  #738 (line in Coconut source)
        """The number of the thread of a step, which for a commit says whose write it is."""  #738 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, PartialStoreOrder, 'PartialStoreOrder', 0)  # type: _coconut_matched_fields  #741 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, CommitIORef, 'CommitIORef', 2)  # type: _coconut_matched_fields  #741 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CommitIORef, 'CommitIORef', 2)  # type: _coconut_matched_fields  #742 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(PartialStoreOrder, _coconut.typing.cast(PartialStoreOrder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #741 (line in Coconut source)
        if _coconut.is_instance(memtype, _coconut_case_instance_0) and _coconut.isinstance(action, CommitIORef):  #741 (line in Coconut source)
            _coconut_case_t_0 = _coconut.data_fields_tuple(_coconut.fields_of(CommitIORef)(action))[0]  #741 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(CommitIORef)(action))[1]  #741 (line in Coconut source)
            return commitThreadId(_coconut_case_t_0, r)  #741 (line in Coconut source)
        if _coconut.isinstance(action, CommitIORef):  #742 (line in Coconut source)
            _coconut_case_t_1 = _coconut.data_fields_tuple(_coconut.fields_of(CommitIORef)(action))[0]  #742 (line in Coconut source)
            return commitThreadId(_coconut_case_t_1, None)  #742 (line in Coconut source)
        return numbers.thread(tid)  #743 (line in Coconut source)


else:  #738 (line in Coconut source)
    @_coconut_tco  #738 (line in Coconut source)
    @_coconut_match_params('4 memtype, numbers, tid, action', {"memtype": 'MemType', "numbers": '_Renumbering', "tid": 'int', "action": 'ThreadAction', "return": 'int'})  #738 (line in Coconut source)
    def _new_thread(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #738 (line in Coconut source)
        """The number of the thread of a step, which for a commit says whose write it is."""  #738 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #738 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #738 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #738 (line in Coconut source)
        if not TYPE_CHECKING:  #738 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_sentinel  #738 (line in Coconut source)
        if not _coconut_match_check_2:  #741 (line in Coconut source)
            if _coconut_match_args_len == 4:  #741 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #741 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3]  #741 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_14, PartialStoreOrder if TYPE_CHECKING or _coconut_type(PartialStoreOrder) is _coconut_type else _coconut_checkable(PartialStoreOrder))) and (_coconut.isinstance(_coconut_match_temp_15, CommitIORef if TYPE_CHECKING or _coconut_type(CommitIORef) is _coconut_type else _coconut_checkable(CommitIORef))):  #741 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, PartialStoreOrder, 'PartialStoreOrder', 0)  # type: _coconut_matched_fields  #741 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_15, CommitIORef, 'CommitIORef', 2)  # type: _coconut_matched_fields  #741 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_13 is not None):  #741 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_13[0]  #741 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_13[1]  #741 (line in Coconut source)
                        if not _coconut_match_kwargs:  #741 (line in Coconut source)
                            _coconut_match_check_2 = True  #741 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #741 (line in Coconut source)
                        _coconut_match_check_2 = None  #741 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, PartialStoreOrder, 'PartialStoreOrder', 0, ())  #741 (line in Coconut source)
            if _coconut_match_check_2:  #741 (line in Coconut source)
                t = _coconut_match_set_name_t  #741 (line in Coconut source)
                r = _coconut_match_set_name_r  #741 (line in Coconut source)

                return _coconut_tail_call_of(commitThreadId)(t, r)  #741 (line in Coconut source)

        if not _coconut_match_check_2:  #742 (line in Coconut source)
            if _coconut_match_args_len == 4:  #742 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3]  #742 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_13 is _coconut_match_temp_17 or _coconut.isinstance(_coconut_match_temp_17, CommitIORef if TYPE_CHECKING or _coconut_type(CommitIORef) is _coconut_type else _coconut_checkable(CommitIORef))):  #742 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, CommitIORef, 'CommitIORef', 2) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #742 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #742 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_18[0]  #742 (line in Coconut source)
                        if not _coconut_match_kwargs:  #742 (line in Coconut source)
                            _coconut_match_check_2 = True  #742 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #742 (line in Coconut source)
                        _coconut_match_check_2 = None  #742 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, CommitIORef, 'CommitIORef', 2, ())  #742 (line in Coconut source)
            if _coconut_match_check_2:  #742 (line in Coconut source)
                t = _coconut_match_set_name_t  #742 (line in Coconut source)

                return _coconut_tail_call_of(commitThreadId)(t, None)  #742 (line in Coconut source)

        if not _coconut_match_check_2:  #743 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("numbers" not in _coconut_match_kwargs) and ("tid" not in _coconut_match_kwargs):  #743 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_args[1]  #743 (line in Coconut source)
                _coconut_match_set_name_tid = _coconut_match_args[2]  #743 (line in Coconut source)
                if not _coconut_match_kwargs:  #743 (line in Coconut source)
                    _coconut_match_check_2 = True  #743 (line in Coconut source)
            if _coconut_match_check_2:  #743 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #743 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #743 (line in Coconut source)

                return _coconut_tail_call_of(numbers.thread)(tid)  #743 (line in Coconut source)



        if not _coconut_match_check_2:  #738 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _new_thread', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #738 (line in Coconut source)




@_coconut_tco  #746 (line in Coconut source)
def _renumbered(  #746 (line in Coconut source)
    memtype: MemType,  #747 (line in Coconut source)
    first_thread: int,  #748 (line in Coconut source)
    first_ioref: int,  #749 (line in Coconut source)
    path: _Path  #750 (line in Coconut source)
    ) -> _Path:  #751 (line in Coconut source)
    start: T.Any = (_Renumbering({}, first_thread, {}, first_ioref), None)  #752 (line in Coconut source)
    if TYPE_CHECKING:  #753 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0, step: ([(_renumbered_step(memtype, numbers, step)) for [numbers, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #756 (line in Coconut source)
    else:  #753 (line in Coconut source)
        @_coconut_tco  #753 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, step')  #753 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #753 (line in Coconut source)
            if TYPE_CHECKING:  #753 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut.unmatched  #753 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #753 (line in Coconut source)
                numbers = _coconut.unmatched  #756 (line in Coconut source)
                step = _coconut.unmatched  #756 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #756 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #753 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs))):  #753 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((numbers, _), step)', _coconut_match_args, _coconut_match_kwargs)  #753 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_args[0]  #753 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #753 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #753 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((numbers, _), step)', _coconut_match_args, _coconut_match_kwargs)  #753 (line in Coconut source)
            _coconut_match_set_name_numbers = _coconut_match_temp_19[0]  #753 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_match_temp_20  #753 (line in Coconut source)
            if _coconut_match_kwargs:  #753 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((numbers, _), step)', _coconut_match_args, _coconut_match_kwargs)  #753 (line in Coconut source)
            numbers = _coconut_match_set_name_numbers  #753 (line in Coconut source)
            step = _coconut_match_set_name_step  #753 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #753 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((numbers, _), step)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #753 (line in Coconut source)
            return _coconut_tail_call_of(_renumbered_step)(memtype, numbers, step)  #756 (line in Coconut source)

    return _coconut_tail_call_of(tuple)(  #753 (line in Coconut source)
        (step  #754 (line in Coconut source)
        for _, step in _coconut_iter_getitem(scan(  #755 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, step: ([(_renumbered_step(memtype, numbers, step)) for [numbers, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #756 (line in Coconut source)
            path,  #757 (line in Coconut source)
            start), _coconut.slice(1, None))))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_renumbered)  #746 (line in Coconut source)


@_coconut_tco  #763 (line in Coconut source)
def _follow(  #763 (line in Coconut source)
    _prior: Prior,  #764 (line in Coconut source)
    threads: Runnable,  #765 (line in Coconut source)
    _cstate: T.Any,  #766 (line in Coconut source)
    path: _Path) -> (  #767 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Optional[int], _Path]):  #768 (line in Coconut source)
    """
    replay: chooses the threads of a path. If one can't go on when it should,
    that's only because it's about to end.
    """  #772 (line in Coconut source)
    if not path:  #773 (line in Coconut source)
        return (None, ())  #774 (line in Coconut source)
    (tid, action), *rest = path  #775 (line in Coconut source)
    if any((t == tid for t, _ in threads)):  #776 (line in Coconut source)
        return (tid, tuple(rest))  #777 (line in Coconut source)
    elif action == Stop():  #778 (line in Coconut source)
        return _coconut_tail_call_of(_follow)(_prior, threads, _cstate, tuple(rest))  #779 (line in Coconut source)
    return (None, ())  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #763 (line in Coconut source)


__all__ = []  #783 (line in Coconut source)
