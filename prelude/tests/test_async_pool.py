#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa96d4ac6

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_async_pool.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Concurrent.Async.Pool."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import do  #7 (line in Coconut source)
from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Unit  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
import prelude.Control.Concurrent.Async as Async_  #8 (line in Coconut source)
from prelude.base.foldable import mapM  #9 (line in Coconut source)
from prelude.Control.Applicative import alt  #10 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import AsyncCancelled  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import ExceptionInLinkedThread  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Concurrent.Async.Pool")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async.Pool import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #15 (line in Coconut source)
from prelude.Control.Exception import finally_  #16 (line in Coconut source)
from prelude.Control.Exception import throwIO  #16 (line in Coconut source)
from prelude.Control.Exception import try_  #16 (line in Coconut source)
from prelude.Control.Monad.State import modify  #17 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #17 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import isEmpty  #18 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import prettify  #18 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #19 (line in Coconut source)
from prelude.Data.IORef import readIORef  #19 (line in Coconut source)
from prelude.Data.Monoid import Sum  #20 (line in Coconut source)
from prelude.tests.helpers import raised  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def graph_of(group: TaskGroup) -> IO[str]:  #24 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO(group.pool.tasks).__fmap__)(lambda g: "" if isEmpty(g) else prettify(g))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graph_of)  #24 (line in Coconut source)


@do  #28 (line in Coconut source)
@_coconut_lazy_annotated  #29 (line in Coconut source)
async def new_group(slots: int) -> IO[TaskGroup]:  #29 (line in Coconut source)
    pool = await createPool  #30 (line in Coconut source)
    return createTaskGroup(pool, slots)  #31 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #35 (line in Coconut source)
def running(group: TaskGroup, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #34 (line in Coconut source)
    return _coconut_tail_call_of(Async_.withAsync)(runTaskGroup(group), lambda _: action)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(running)  #34 (line in Coconut source)


def test_two_tasks() -> None:  #38 (line in Coconut source)
    @do  #39 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #40 (line in Coconut source)
    async def go() -> IO[T.Any]:  #40 (line in Coconut source)
        group = await new_group(8)  #41 (line in Coconut source)
        one = await async_(group, pure(42))  #42 (line in Coconut source)
        two = await async_(group, pure(43))  #43 (line in Coconut source)
        before = await graph_of(group)  #44 (line in Coconut source)
        early = await poll(one)  #45 (line in Coconut source)
        return running(group, do_rest(group, one, two, before, early))  #46 (line in Coconut source)


    @do  #48 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and  #49 (line in Coconut source)
        str, "IO": lambda: not TYPE_CHECKING and  #53 (line in Coconut source)
        IO})  #55 (line in Coconut source)
    async def do_rest(  #49 (line in Coconut source)
        group: T.Any,  #50 (line in Coconut source)
        one: T.Any,  #51 (line in Coconut source)
        two: T.Any,  #52 (line in Coconut source)
        before: str,  #53 (line in Coconut source)
        early: T.Any  #54 (line in Coconut source)
        ) -> IO[T.Any]:  #55 (line in Coconut source)
        x = await wait(one)  #56 (line in Coconut source)
        y = await wait(two.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #57 (line in Coconut source)
        after = await graph_of(group)  #58 (line in Coconut source)
        avail = await readTVarIO(group.avail)  #59 (line in Coconut source)
        return pure((before, early, x, y, after, avail))  #60 (line in Coconut source)


    assert unIO(go()) == ("0:Task->[]\n1:Task->[]\n", nothing, 42, 44, "", 8)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_two_tasks)  #38 (line in Coconut source)


def test_dependent_tasks() -> None:  #65 (line in Coconut source)
    @do  #66 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #67 (line in Coconut source)
    async def go() -> IO[T.Any]:  #67 (line in Coconut source)
        group = await new_group(8)  #68 (line in Coconut source)
        log = await newIORef([])  #69 (line in Coconut source)
        @_coconut_tco  #70 (line in Coconut source)
        def _coconut_lambda_0(x: str):  #70 (line in Coconut source)
            return _coconut_tail_call_of(atomicModifyIORef)(log, lambda xs: ([*xs, x], x))  #70 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"str": lambda: str})  #70 (line in Coconut source)



        say = _coconut_lambda_0  #70 (line in Coconut source)
        one = await async_(group, threadDelay(20000).__bind__(lambda _: say("one")))  #71 (line in Coconut source)
        two = await asyncAfter(group, one, say("two"))  #72 (line in Coconut source)
        three = await asyncAfterAll(  #73 (line in Coconut source)
            group, [one.taskHandle, two.taskHandle], say("three"))  #74 (line in Coconut source)
        # (even if what it waits for fails)
        four = await async_(group, throwIO(ValueError("four")))  #77 (line in Coconut source)
        five = await asyncAfter(group, four, say("five"))  #78 (line in Coconut source)
        shown = await graph_of(group)  #79 (line in Coconut source)
        ends = await running(group, waitBoth(three, five))  #80 (line in Coconut source)
        said = await readIORef(log)  #81 (line in Coconut source)
        left = await graph_of(group)  #82 (line in Coconut source)
        return pure((shown, ends, [x for x in said if x != "five"], left))  #83 (line in Coconut source)


    assert unIO(go()) == (  #85 (line in Coconut source)
        "0:Task->[(Pending,1),(Pending,2)]\n1:Task->[(Pending,2)]\n2:Task->[]\n"  #86 (line in Coconut source)
        + "3:Task->[(Pending,4)]\n4:Task->[]\n",  #87 (line in Coconut source)
        ("three", "five"),  #88 (line in Coconut source)
        ["one", "two", "three"],  #89 (line in Coconut source)
        "")  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dependent_tasks)  #65 (line in Coconut source)


def test_cycles() -> None:  #94 (line in Coconut source)
    @do  #95 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #96 (line in Coconut source)
    async def go() -> IO[Unit]:  #96 (line in Coconut source)
        group = await new_group(1)  #97 (line in Coconut source)
        one = await async_(group, pure(1))  #98 (line in Coconut source)
        two = await asyncAfter(group, one, pure(2))  #99 (line in Coconut source)
        return atomically(makeDependent(group.pool, one.taskHandle, two.taskHandle))  #100 (line in Coconut source)


    assert "Cycle in task graph" in str(raised(lambda: unIO(go())))  #102 (line in Coconut source)

    @do  #104 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #105 (line in Coconut source)
    async def fine() -> IO[T.Any]:  #105 (line in Coconut source)
        group = await new_group(1)  #106 (line in Coconut source)
        one = await async_(group, pure(1))  #107 (line in Coconut source)
        two = await async_(group, pure(2))  #108 (line in Coconut source)
        await atomically(makeDependent(group.pool, one.taskHandle, two.taskHandle))  #109 (line in Coconut source)
        return running(group, waitBoth(one, two))  #110 (line in Coconut source)


    assert unIO(fine()) == (1, 2)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cycles)  #94 (line in Coconut source)


@pytest.mark.parametrize("slots", [1, 3, 8])  #115 (line in Coconut source)
@_coconut_lazy_annotated  #116 (line in Coconut source)
def test_no_more_than_the_slots(slots: int) -> None:  #116 (line in Coconut source)
    @do  #117 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO})  #118 (line in Coconut source)
    async def one(counter: T.Any, n: int) -> IO[int]:  #118 (line in Coconut source)
        now = await atomicModifyIORef(counter, lambda x: (x + 1, x + 1))  #119 (line in Coconut source)
        await threadDelay(2000)  #120 (line in Coconut source)
        await atomicModifyIORef(counter, lambda x: (x - 1, x))  #121 (line in Coconut source)
        return pure(now)  #122 (line in Coconut source)


    @do  #124 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #125 (line in Coconut source)
    async def go(group: TaskGroup) -> IO[_coconut.typing.Sequence[int]]:  #125 (line in Coconut source)
        counter = await newIORef(0)  #126 (line in Coconut source)
        started = await mapM(lambda n: async_(group, one(counter, n)), range(20))  #127 (line in Coconut source)
        return mapM(wait, list(started))  #128 (line in Coconut source)


    assert max(unIO(withTaskGroup(slots, go))) in range(min(slots, 2), slots + 1)  #130 (line in Coconut source)



def test_nested_tasks() -> None:  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def nested(group: TaskGroup) -> IO[T.Any]:  #134 (line in Coconut source)
        return _coconut_tail_call_of(mapTasks)(  #135 (line in Coconut source)
            group, [mapTasks(group, [pure(1), pure(2)]), mapTasks(group, [pure(3),])])  #136 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested, None, lambda: {"TaskGroup": lambda: TaskGroup, "IO": lambda: IO, "T": lambda: T})  #134 (line in Coconut source)


    assert unIO(withTaskGroup(1, nested)) == [[1, 2], [3,]]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nested_tasks)  #133 (line in Coconut source)


def test_many_tasks() -> None:  #142 (line in Coconut source)
    boom = ValueError("boom")  #143 (line in Coconut source)
    actions: T.Any = [pure(1), throwIO(boom), pure(3)]  #144 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def using(func: T.Any) -> T.Any:  #145 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withTaskGroup(2, func))  #145 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"T": lambda: T})  #145 (line in Coconut source)


    assert using(lambda g: mapTasksE(g, actions)) == [Right(1), Left(boom), Right(3)]  #146 (line in Coconut source)
    assert using(lambda g: mapTasksE_(g, actions)) == [nothing, Just(boom), nothing]  #147 (line in Coconut source)
    assert raised(lambda: using(lambda g: mapTasks(g, actions))) is boom  #148 (line in Coconut source)
    assert using(lambda g: mapTasks(g, {"a": pure(1)})) == {"a": 1}  #149 (line in Coconut source)
    assert using(lambda g: mapConcurrently(g, lambda x: pure(x * 2), (1, 2, 3))) == (2, 4, 6)  #150 (line in Coconut source)
    assert using(lambda g: mapTasks(g, [])) == []  #151 (line in Coconut source)

    @do  #153 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #154 (line in Coconut source)
    async def in_the_background(group: TaskGroup) -> IO[int]:  #154 (line in Coconut source)
        var = await newEmptyMVar  #155 (line in Coconut source)
        await mapTasks_(group, [putMVar(var, 7),])  #156 (line in Coconut source)
        return takeMVar(var)  #157 (line in Coconut source)


    assert using(in_the_background) == 7  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_tasks)  #142 (line in Coconut source)


@pytest.mark.parametrize("n", [0, 1, 2, 7, 10])  #162 (line in Coconut source)
@_coconut_lazy_annotated  #163 (line in Coconut source)
def test_mapReduce(n: int) -> None:  #163 (line in Coconut source)
    @do  #164 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "str": lambda: not TYPE_CHECKING and str})  #165 (line in Coconut source)
    async def go(group: TaskGroup) -> IO[str]:  #165 (line in Coconut source)
        joined = await atomically(mapReduce(group, [pure([x,]) for x in range(n)]))  #166 (line in Coconut source)
        return wait(joined)  #167 (line in Coconut source)


    assert list(T.cast(T.Any, unIO(withTaskGroup(2, go))) if n else []) == [*range(n),]  #169 (line in Coconut source)



def test_mapReduce_fails() -> None:  #172 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def go(group: TaskGroup) -> IO[T.Any]:  #173 (line in Coconut source)
        return _coconut_tail_call_of(atomically(mapReduce(  #174 (line in Coconut source)
            group, [pure(Sum(1)), throwIO(KeyError("no")), pure(Sum(2))]  #175 (line in Coconut source)
            )).__bind__)(wait)  #176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"TaskGroup": lambda: TaskGroup, "IO": lambda: IO, "T": lambda: T})  #173 (line in Coconut source)


    assert (isinstance)(raised(lambda: unIO(withTaskGroup(3, go))), KeyError)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapReduce_fails)  #172 (line in Coconut source)


def test_scatterFoldMapM() -> None:  #181 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def slow(x: int) -> IO[Sum[int]]:  #182 (line in Coconut source)
        return _coconut_tail_call_of(threadDelay(1000 * (x % 3)).__fmap__)(lambda _: Sum(x))  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(slow, None, lambda: {"int": lambda: int, "IO": lambda: IO, "Sum": lambda: Sum})  #182 (line in Coconut source)


    assert unIO(withTaskGroup(  #183 (line in Coconut source)
        8, lambda g: scatterFoldMapM(g, map(slow, range(1, 21)), lambda r: IO.__pure__(r.x))  #184 (line in Coconut source)
        )) == Sum(210)  #185 (line in Coconut source)

    @do  #187 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #188 (line in Coconut source)
    async def counted(result: T.Any) -> T.Any:  #188 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #189 (line in Coconut source)
        return pure([result.x,])  #190 (line in Coconut source)


    total, counter = unIO(withTaskGroup(  #192 (line in Coconut source)
        2, lambda g: runStateT(scatterFoldMapM(g, [pure(1), pure(2), pure(3)], counted), 0)))  #193 (line in Coconut source)
    assert (sorted(total), counter) == ([1, 2, 3], 3)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scatterFoldMapM)  #181 (line in Coconut source)


def test_cancel() -> None:  #198 (line in Coconut source)
    @do  #199 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #200 (line in Coconut source)
    async def go(group: TaskGroup) -> IO[T.Any]:  #200 (line in Coconut source)
        started = await newEmptyMVar  #201 (line in Coconut source)
        ended = await newEmptyMVar  #202 (line in Coconut source)
        forever_ = await async_(group, (  #203 (line in Coconut source)
            (finally_)(putMVar(  #205 (line in Coconut source)
            started, ()).__bind__(lambda _: threadDelay(60 * 10**6)),  #204 (line in Coconut source)
            putMVar(ended, "ended"))))  #205 (line in Coconut source)
        waiting = await async_(group, pure("never"))  #207 (line in Coconut source)
        after = await asyncAfter(group, forever_, pure("never"))  #208 (line in Coconut source)
        await takeMVar(started)  #209 (line in Coconut source)
        await cancel(waiting)  #210 (line in Coconut source)
        one = await waitCatch(waiting)  #211 (line in Coconut source)
        await cancelWith(forever_, KeyError("stop"))  #212 (line in Coconut source)
        end = await takeMVar(ended)  #213 (line in Coconut source)
        two = await waitCatch(forever_)  #214 (line in Coconut source)
        three = await waitCatch(after)  #215 (line in Coconut source)
        # (again is no harm)
        await cancel(forever_)  #217 (line in Coconut source)
        four = await async_(group, pure(4)).__bind__(wait)  #218 (line in Coconut source)
        return pure((one, end, repr(two), repr(three), four))  #219 (line in Coconut source)


    assert unIO(withTaskGroup(1, go)) == (  #221 (line in Coconut source)
        Left(AsyncCancelled()),  #222 (line in Coconut source)
        "ended",  #223 (line in Coconut source)
        repr(Left(KeyError("stop"))),  #224 (line in Coconut source)
        repr(Left(KeyError("stop"))),  #225 (line in Coconut source)
        4)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cancel)  #198 (line in Coconut source)


def test_groups_are_left_clean() -> None:  #230 (line in Coconut source)
    """Only this group's tasks end with it, also if it ends with an exception."""  #231 (line in Coconut source)

    @do  #233 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #234 (line in Coconut source)
    async def go() -> IO[T.Any]:  #234 (line in Coconut source)
        pool = await createPool  #235 (line in Coconut source)
        log = await newIORef([])  #236 (line in Coconut source)
        hold = await newEmptyMVar  #237 (line in Coconut source)
        @_coconut_tco  #238 (line in Coconut source)
        def _coconut_lambda_1(group: TaskGroup):  #238 (line in Coconut source)
            return _coconut_tail_call_of(async_)(group, readMVar(hold))  #238 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"TaskGroup": lambda: TaskGroup})  #238 (line in Coconut source)



        outer = _coconut_lambda_1  #238 (line in Coconut source)
        return withTaskGroupIn(pool, 1, lambda other: outer(other).__bind__(  #239 (line in Coconut source)
            lambda theirs: inner(pool, log, hold, theirs)))  #240 (line in Coconut source)


    @do  #243 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Pool": lambda: not TYPE_CHECKING and Pool, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #244 (line in Coconut source)
    async def inner(pool: Pool, log: T.Any, hold: T.Any, theirs: T.Any) -> IO[T.Any]:  #244 (line in Coconut source)
        result = await try_(withTaskGroupIn(pool, 2, lambda group: (  #245 (line in Coconut source)
            async_(  #246 (line in Coconut source)
                group,  #247 (line in Coconut source)
                (finally_)(threadDelay(10**8), atomicModifyIORef(  #248 (line in Coconut source)
                    log, lambda xs: (xs + [1,], ()))))  #249 (line in Coconut source)
            .__bind__(lambda _: threadDelay(20000))  #252 (line in Coconut source)
            .__bind__(lambda _: throwIO(KeyError("out")))))  #253 (line in Coconut source)
            , KeyError)  #254 (line in Coconut source)
        seen = await readIORef(log)  #255 (line in Coconut source)
        await putMVar(hold, "still here")  #256 (line in Coconut source)
        x = await wait(theirs)  #257 (line in Coconut source)
        left = await readTVarIO(pool.tasks)  #258 (line in Coconut source)
        return pure(((isinstance)(result, Left), seen, x, isEmpty(left)))  #259 (line in Coconut source)


    assert unIO(go()) == (True, [1,], "still here", True)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_groups_are_left_clean)  #230 (line in Coconut source)


def test_waiting() -> None:  #264 (line in Coconut source)
    slow = threadDelay(60 * 10**6)  #265 (line in Coconut source)

    @do  #267 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #268 (line in Coconut source)
    async def go(group: TaskGroup) -> IO[T.Any]:  #268 (line in Coconut source)
        a = await async_(group, slow)  #269 (line in Coconut source)
        b = await asyncBound(group, pure("b"))  #270 (line in Coconut source)
        c = await asyncOn(group, 2, pure("c"))  #271 (line in Coconut source)
        first = await waitAny([a, b])  #272 (line in Coconut source)
        either_ = await waitEither(a, c)  #273 (line in Coconut source)
        await waitEither_(a, c)  #274 (line in Coconut source)
        caught = await waitEitherCatch(a, c)  #275 (line in Coconut source)
        any_caught = await waitAnyCatch([a, c])  #276 (line in Coconut source)
        polled = await atomically(pollSTM(a))  #277 (line in Coconut source)
        there = await atomically(waitSTM(c))  #278 (line in Coconut source)
        there_too = await atomically(waitCatchSTM(c))  #279 (line in Coconut source)
        both = await waitEitherCancel(a, b)  #280 (line in Coconut source)
        gone = await waitCatch(a)  #281 (line in Coconut source)
        d = await async_(group, slow)  #282 (line in Coconut source)
        again = await waitEitherCatchCancel(d, b)  #283 (line in Coconut source)
        e = await async_(group, slow)  #284 (line in Coconut source)
        last = await waitAnyCancel([e, b])  #285 (line in Coconut source)
        f = await async_(group, slow)  #286 (line in Coconut source)
        very_last = await waitAnyCatchCancel([f, b])  #287 (line in Coconut source)
        return pure((  #288 (line in Coconut source)
            first[1],  #289 (line in Coconut source)
            first[0] == b,  #290 (line in Coconut source)
            either_,  #291 (line in Coconut source)
            caught,  #292 (line in Coconut source)
            any_caught[1],  #293 (line in Coconut source)
            polled,  #294 (line in Coconut source)
            there,  #295 (line in Coconut source)
            there_too,  #296 (line in Coconut source)
            both, gone, again, last[1], very_last[1], taskHandle(a)))  #297 (line in Coconut source)


    assert unIO(withTaskGroup(4, go)) == (  #300 (line in Coconut source)
        "b", True, Right("c"), Right(Right("c")), Right("c"), nothing, "c", Right("c"),  #301 (line in Coconut source)
        Right("b"), Left(AsyncCancelled()), Right(Right("b")), "b", Right("b"), 0)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waiting)  #264 (line in Coconut source)


def test_two_actions() -> None:  #306 (line in Coconut source)
    slow = threadDelay(60 * 10**6)  #307 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def using(func: T.Any) -> T.Any:  #308 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withTaskGroup(2, func))  #308 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"T": lambda: T})  #308 (line in Coconut source)


    assert using(lambda g: race(g, slow, pure(2))) == Right(2)  #309 (line in Coconut source)
    assert using(lambda g: race_(g, slow, pure(2))) == ()  #310 (line in Coconut source)
    assert using(lambda g: concurrently(g, pure(1), pure(2))) == (1, 2)  #311 (line in Coconut source)
    assert (isinstance)(raised(  #312 (line in Coconut source)
        lambda: using(lambda g: concurrently(g, slow, throwIO(KeyError("no"))))),  #313 (line in Coconut source)
        KeyError)  #314 (line in Coconut source)
    assert using(lambda g: withAsync(g, pure(3), wait)) == 3  #315 (line in Coconut source)
    assert using(lambda g: withAsyncBound(g, pure(3), wait)) == 3  #316 (line in Coconut source)
    assert using(lambda g: withAsyncOn(g, 0, pure(3), wait)) == 3  #317 (line in Coconut source)
    assert using(lambda g: withAsyncWithUnmask(g, lambda unmask: unmask(pure(3)), wait)) == 3  #318 (line in Coconut source)
    assert using(lambda g: asyncWithUnmask(g, lambda _: pure(4)).__bind__(wait)) == 4  #319 (line in Coconut source)

    quick = Concurrently(lambda _: IO.__pure__(5))  #321 (line in Coconut source)
    add = Concurrently.__pure__(lambda x: lambda y: x + y).__ap__(quick).__ap__(quick)  #322 (line in Coconut source)
    assert using(add.runConcurrently) == 10  #323 (line in Coconut source)
    assert using(((alt)(quick, Concurrently(lambda _: slow))).runConcurrently) == 5  #324 (line in Coconut source)
    assert (  #325 (line in Coconut source)
        using(((alt)(Concurrently.__empty__(), quick)).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).runConcurrently)  #326 (line in Coconut source)
        == 6)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_two_actions)  #306 (line in Coconut source)


def test_linked() -> None:  #331 (line in Coconut source)
    @do  #332 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #333 (line in Coconut source)
    async def go(group: TaskGroup) -> IO[T.Any]:  #333 (line in Coconut source)
        bad = await async_(  #334 (line in Coconut source)
            group, threadDelay(1000).__bind__(lambda _: throwIO(KeyError("no"))))  #335 (line in Coconut source)
        await link(bad)  #337 (line in Coconut source)
        return threadDelay(60 * 10**6)  #338 (line in Coconut source)


    assert (isinstance)(raised(lambda: unIO(withTaskGroup(2, go))), ExceptionInLinkedThread)  #340 (line in Coconut source)

    @do  #342 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #343 (line in Coconut source)
    async def both(group: TaskGroup) -> IO[T.Any]:  #343 (line in Coconut source)
        one = await async_(group, threadDelay(60 * 10**6))  #344 (line in Coconut source)
        two = await async_(  #345 (line in Coconut source)
            group, threadDelay(1000).__bind__(lambda _: throwIO(KeyError("no"))))  #346 (line in Coconut source)
        await link2(one, two)  #348 (line in Coconut source)
        return waitCatch(one)  #349 (line in Coconut source)


    assert repr(unIO(withTaskGroup(2, both))) == repr(Left(KeyError("no")))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_linked)  #331 (line in Coconut source)


def test_the_task_monad() -> None:  #354 (line in Coconut source)
    @do  #355 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO})  #356 (line in Coconut source)
    async def meet(here: T.Any, there: T.Any, x: int) -> IO[int]:  #356 (line in Coconut source)
        """Only ends if the other one runs at the same time."""  #357 (line in Coconut source)
        await putMVar(here, ())  #358 (line in Coconut source)
        await readMVar(there)  #359 (line in Coconut source)
        return pure(x)  #360 (line in Coconut source)


    @do  #362 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #363 (line in Coconut source)
    async def go(group: TaskGroup) -> IO[int]:  #363 (line in Coconut source)
        a = await newEmptyMVar  #364 (line in Coconut source)
        b = await newEmptyMVar  #365 (line in Coconut source)
        return runTask(group, (  #366 (line in Coconut source)
            Task.__pure__(lambda x: lambda y: x - y)  #367 (line in Coconut source)
            .__ap__(task(meet(a, b, 10)))  #368 (line in Coconut source)
            .__ap__(task(meet(b, a, 3)))))  #369 (line in Coconut source)


    assert unIO(withTaskGroup(2, go)) == 7  #372 (line in Coconut source)

    @do  #374 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Task": lambda: not TYPE_CHECKING and Task, "int": lambda: not TYPE_CHECKING and int})  #375 (line in Coconut source)
    async def steps() -> Task[int]:  #375 (line in Coconut source)
        x = await task(IO.__pure__(1))  #376 (line in Coconut source)
        y = await task(IO.__pure__(x + 1))  #377 (line in Coconut source)
        return pure(x + y)  #378 (line in Coconut source)


    assert unIO(withTaskGroup(1, lambda g: runTask(g, steps()))) == 3  #380 (line in Coconut source)
    assert unIO(withTaskGroup(1, lambda g: runTask(g, steps().__fmap__(str)))) == "3"  #381 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_task_monad)  #354 (line in Coconut source)
