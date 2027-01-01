#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb25cf95

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_locks.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Control.Concurrent.Lock, RLock, ReadWriteLock, ReadWriteVar,
Broadcast, and Event, and of the Lock for STM: most of them try every order
of their threads, with Test.DejaFu.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #15 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #15 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #15 (line in Coconut source)
from prelude.Control.Concurrent import yield_  #15 (line in Coconut source)
import prelude.Control.Concurrent.Broadcast as Broadcast  #16 (line in Coconut source)
import prelude.Control.Concurrent.Event as Event  #17 (line in Coconut source)
import prelude.Control.Concurrent.Lock as Lock  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #19 (line in Coconut source)
import prelude.Control.Concurrent.ReadWriteLock as RWLock  #20 (line in Coconut source)
import prelude.Control.Concurrent.ReadWriteVar as RWVar  #21 (line in Coconut source)
import prelude.Control.Concurrent.RLock as RLock  #22 (line in Coconut source)
import prelude.Control.Concurrent.STM.Lock as STMLock  #23 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #24 (line in Coconut source)
from prelude.Control.Exception import throwIO  #24 (line in Coconut source)
from prelude.Control.Exception import try_  #24 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #25 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #26 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #27 (line in Coconut source)
from prelude.Data.IORef import IORef  #27 (line in Coconut source)
from prelude.Data.IORef import newIORef  #27 (line in Coconut source)
from prelude.Data.IORef import readIORef  #27 (line in Coconut source)
from prelude.Test.DejaFu import alwaysTrue  #28 (line in Coconut source)
from prelude.Test.DejaFu import autocheck  #28 (line in Coconut source)
from prelude.Test.DejaFu import deadlocksAlways  #28 (line in Coconut source)
from prelude.Test.DejaFu import dejafu  #28 (line in Coconut source)
from prelude.Test.DejaFu import deadlocksNever  #28 (line in Coconut source)
from prelude.Test.DejaFu import exceptionsNever  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def always(expected: T.Any, program: IO[T.Any]) -> bool:  #39 (line in Coconut source)
    """Whether a program ends with this result, whatever its threads do."""  #40 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(dejafu(  #41 (line in Coconut source)
        f"always {expected!r}",  #42 (line in Coconut source)
        alwaysTrue(lambda result: repr(result) == f"Right(x={expected!r})"),  #43 (line in Coconut source)
        program))  #44 (line in Coconut source)


# Locks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(always)  #39 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    Taking = _coconut.TypeAliasType("Taking", '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    Taking = _coconut_type_alias('Taking', '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', _coconut.globals())  #51 (line in Coconut source)


_LOCKS: T.List[Taking] = [  #53 (line in Coconut source)
    (Lock.new, Lock.with_, Lock.with_),  #54 (line in Coconut source)
    (RLock.new, RLock.with_, RLock.with_),  #55 (line in Coconut source)
    (atomically(STMLock.new), STMLock.with_, STMLock.with_),  #56 (line in Coconut source)
    (RWLock.new, RWLock.withWrite, RWLock.withWrite),  #57 (line in Coconut source)
    (RWLock.new, RWLock.withRead, RWLock.withWrite)]  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


@do  #62 (line in Coconut source)
@_coconut_lazy_annotated  #63 (line in Coconut source)
async def _inside(inside: IORef[int], most: IORef[int]) -> IO[Unit]:  #63 (line in Coconut source)
    n = await atomicModifyIORef(inside, lambda n: (n + 1, n + 1))  #64 (line in Coconut source)
    await atomicModifyIORef(most, lambda m: (max(m, n), ()))  #65 (line in Coconut source)
    return atomicModifyIORef(inside, lambda n: (n - 1, ()))  #66 (line in Coconut source)



@do  #69 (line in Coconut source)
@_coconut_lazy_annotated  #70 (line in Coconut source)
async def _most_inside(make: IO[T.Any], one: T.Any, other: T.Any) -> IO[int]:  #70 (line in Coconut source)
    """How many threads can be in what a lock is held for."""  #71 (line in Coconut source)
    lock = await make  #72 (line in Coconut source)
    inside, most = (await newIORef(0), await newIORef(0))  #73 (line in Coconut source)
    done = await newEmptyMVar  #74 (line in Coconut source)
    await forkIO((seqM)(one(lock, _inside(inside, most)), putMVar(done, ())))  #75 (line in Coconut source)
    await other(lock, _inside(inside, most))  #76 (line in Coconut source)
    await takeMVar(done)  #77 (line in Coconut source)
    return readIORef(most)  #78 (line in Coconut source)



@pytest.mark.parametrize("make, one, other", _LOCKS)  #81 (line in Coconut source)
def test_only_one_thread_at_a_time(make, one, other):  #82 (line in Coconut source)
    assert always(1, _most_inside(make, one, other))  #83 (line in Coconut source)



def test_reading_together():  #86 (line in Coconut source)
    @do  #87 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "bool": lambda: not TYPE_CHECKING and bool})  #88 (line in Coconut source)
    async def both_reading() -> IO[bool]:  #88 (line in Coconut source)
        """Each thread waits inside for the other to be there too."""  #89 (line in Coconut source)
        lock = await RWLock.new  #90 (line in Coconut source)
        here, there = (await newEmptyMVar, await newEmptyMVar)  #91 (line in Coconut source)
        await forkIO(RWLock.withRead(lock, (seqM)(putMVar(here, ()), takeMVar(there))))  #92 (line in Coconut source)
        await RWLock.withRead(lock, (seqM)(putMVar(there, ()), takeMVar(here)))  #93 (line in Coconut source)
        await RWLock.waitWrite(lock)  #94 (line in Coconut source)
        return RWLock.tryAcquireWrite(lock)  #95 (line in Coconut source)


    assert always(True, both_reading())  #97 (line in Coconut source)



@pytest.mark.parametrize("make, one, other", _LOCKS)  #100 (line in Coconut source)
def test_an_exception_releases_it(make, one, other):  #101 (line in Coconut source)
    @do  #102 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #103 (line in Coconut source)
    async def failing() -> IO[int]:  #103 (line in Coconut source)
        lock = await make  #104 (line in Coconut source)
        await try_(one(lock, throwIO(ErrorCall("no"))), ErrorCall)  #105 (line in Coconut source)
        return other(lock, pure(1))  #106 (line in Coconut source)


    assert always(1, failing())  #108 (line in Coconut source)



@pytest.mark.parametrize("make, one, other", _LOCKS)  #111 (line in Coconut source)
def test_a_killed_thread_releases_it(make, one, other):  #112 (line in Coconut source)
    @do  #113 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #114 (line in Coconut source)
    async def killing() -> IO[int]:  #114 (line in Coconut source)
        lock = await make  #115 (line in Coconut source)
        thread = await forkIO(one(lock, yield_))  #116 (line in Coconut source)
        await killThread(thread)  #117 (line in Coconut source)
        return other(lock, pure(1))  #118 (line in Coconut source)


    assert always(1, killing())  #120 (line in Coconut source)



@pytest.mark.parametrize("make, acquire, locked, release", [  #123 (line in Coconut source)
    (Lock.new, Lock.tryAcquire, Lock.locked, Lock.release), (  #124 (line in Coconut source)
        atomically(STMLock.new),  #126 (line in Coconut source)
        lambda lock: atomically(STMLock.tryAcquire(lock)),  #127 (line in Coconut source)
        lambda lock: atomically(STMLock.locked(lock)),  #128 (line in Coconut source)
        lambda lock: atomically(STMLock.release(lock)))])  #129 (line in Coconut source)
def test_trying_a_lock(make, acquire, locked, release):  #132 (line in Coconut source)
    lock = unIO(make)  #133 (line in Coconut source)
    assert [unIO(step(lock)) for step in [  #134 (line in Coconut source)
        locked, acquire, locked, acquire, release, locked  #135 (line in Coconut source)
        ]] == [False, True, True, False, (), False]  #136 (line in Coconut source)
    assert "Can't release unlocked Lock" in str(raised(lambda: unIO(release(lock))))  #137 (line in Coconut source)



def test_locks_that_are_taken_from_the_start():  #140 (line in Coconut source)
    assert unIO((bind)(Lock.newAcquired, Lock.locked))  #141 (line in Coconut source)
    assert unIO(atomically((bind)(STMLock.newAcquired, STMLock.locked)))  #142 (line in Coconut source)
    assert unIO((bind)(Lock.newAcquired, _coconut_complex_partial(Lock.tryWith, {1: pure(1)}, 2, ()))) == nothing  #143 (line in Coconut source)
    assert unIO((bind)(Lock.new, _coconut_complex_partial(Lock.tryWith, {1: pure(1)}, 2, ()))) == Just(1)  #144 (line in Coconut source)
    assert (  #145 (line in Coconut source)
        unIO((bind)(atomically(STMLock.newAcquired), _coconut_complex_partial(STMLock.tryWith, {1: pure(1)}, 2, ())))  #146 (line in Coconut source)
        == nothing)  #147 (line in Coconut source)
    assert unIO((bind)(RWLock.newAcquiredRead, RWLock.tryAcquireRead))  #149 (line in Coconut source)
    assert not unIO((bind)(RWLock.newAcquiredRead, RWLock.tryAcquireWrite))  #150 (line in Coconut source)
    assert not unIO((bind)(RWLock.newAcquiredWrite, RWLock.tryAcquireRead))  #151 (line in Coconut source)
    assert (  #152 (line in Coconut source)
        unIO((bind)(RWLock.newAcquiredWrite, _coconut_complex_partial(RWLock.tryWithRead, {1: pure(1)}, 2, ()))) == nothing)  #153 (line in Coconut source)
    assert unIO((bind)(RWLock.new, _coconut_complex_partial(RWLock.tryWithWrite, {1: pure(1)}, 2, ()))) == Just(1)  #155 (line in Coconut source)



def test_waiting_for_a_lock():  #158 (line in Coconut source)
    @do  #159 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "bool": lambda: not TYPE_CHECKING and bool})  #160 (line in Coconut source)
    async def waiting() -> IO[(_coconut.typing.Tuple[int, bool])]:  #160 (line in Coconut source)
        lock = await Lock.newAcquired  #161 (line in Coconut source)
        ref = await newIORef(0)  #162 (line in Coconut source)
        await forkIO(  #163 (line in Coconut source)
            (seqM)(atomicModifyIORef(ref, const((1, ()))), Lock.release(lock)))  #164 (line in Coconut source)
        await Lock.wait(lock)  #166 (line in Coconut source)
        found = await readIORef(ref)  #167 (line in Coconut source)
        taken = await Lock.locked(lock)  #168 (line in Coconut source)
        return pure((found, taken))  #169 (line in Coconut source)


    assert always((1, False), waiting())  #171 (line in Coconut source)



def test_taking_a_lock_twice_deadlocks():  #174 (line in Coconut source)
    twice = (bind)(Lock.new, (lambda lock: (seqM)(Lock.acquire(lock), Lock.acquire(lock))))  #175 (line in Coconut source)
    assert unIO(dejafu("it can't be taken again", deadlocksAlways, twice))  #176 (line in Coconut source)
    lock = unIO(RLock.new)  #177 (line in Coconut source)
    unIO(replicateM_(5, RLock.acquire(lock)))  #178 (line in Coconut source)
    assert unIO(RLock.state(lock)) == Just((unIO(myThreadId), 5))  #179 (line in Coconut source)
    unIO(RLock.wait(lock))  #180 (line in Coconut source)
    unIO(replicateM_(5, RLock.release(lock)))  #181 (line in Coconut source)
    assert unIO(RLock.state(lock)) == nothing  #182 (line in Coconut source)
    assert "unacquired" in str(raised(lambda: unIO(RLock.release(lock))))  #183 (line in Coconut source)



def test_an_rlock_is_its_owners():  #186 (line in Coconut source)
    @do  #187 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bool": lambda: not TYPE_CHECKING and bool, "str": lambda: not TYPE_CHECKING and str, "Maybe": lambda: not TYPE_CHECKING and Maybe, "int": lambda: not TYPE_CHECKING and int})  #188 (line in Coconut source)
    async def someone_elses() -> IO[(_coconut.typing.Tuple[bool, str, Maybe[int]])]:  #188 (line in Coconut source)
        lock = await RLock.newAcquired  #189 (line in Coconut source)
        found = await newEmptyMVar  #190 (line in Coconut source)
        await forkIO((bind)(RLock.tryAcquire(lock), _coconut_partial(putMVar, found)))  #191 (line in Coconut source)
        acquired = await takeMVar(found)  #192 (line in Coconut source)
        await forkIO((bind)(try_(RLock.release(lock), ErrorCall), _coconut_partial(putMVar, found)))  #193 (line in Coconut source)
        problem = await takeMVar(found)  #194 (line in Coconut source)
        mine = await RLock.tryWith(lock, pure(1))  #195 (line in Coconut source)
        return pure((acquired, "does not own" in str(problem), mine))  #196 (line in Coconut source)


    assert always((False, True, Just(1)), someone_elses())  #198 (line in Coconut source)



def test_releasing_a_free_rwlock():  #201 (line in Coconut source)
    release = (bind)(RWLock.new, RWLock.releaseRead)  #202 (line in Coconut source)
    assert "releaseRead: already released" in str(raised(lambda: unIO(release)))  #203 (line in Coconut source)
    wrong = (bind)(RWLock.newAcquiredRead, RWLock.releaseWrite)  #204 (line in Coconut source)
    assert "releaseWrite: already released" in str(raised(lambda: unIO(wrong)))  #205 (line in Coconut source)


# Variables:



def test_read_write_variables():  #211 (line in Coconut source)
    @do  #212 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #213 (line in Coconut source)
    async def changing() -> IO[(_coconut.typing.Tuple[int, int])]:  #213 (line in Coconut source)
        var = await RWVar.new(1)  #214 (line in Coconut source)
        done = await newEmptyMVar  #215 (line in Coconut source)
        double = RWVar.modify_(var, lambda x: (seqM)(yield_, pure(x * 2)))  #216 (line in Coconut source)
        await forkIO((seqM)(double, putMVar(done, ())))  #217 (line in Coconut source)
        first = await RWVar.modify(var, lambda x: (seqM)(yield_, pure((x * 2, x))))  #218 (line in Coconut source)
        await takeMVar(done)  #219 (line in Coconut source)
        return RWVar.with_(var, lambda x: pure((x, x // first)))  #220 (line in Coconut source)

    # (what it was before is 1 or 2, but neither change is ever lost)

    assert unIO(autocheck(changing())) is False  #223 (line in Coconut source)
    def _coconut_matches_0(_coconut_match_to_0):  # type: (_coconut.typing.Any) -> _coconut.bool  #227 (line in Coconut source)
        _coconut_match_check_0 = False  #227 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #227 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #227 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #227 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[0] == 4):  #227 (line in Coconut source)
                    _coconut_match_check_0 = True  #227 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #227 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'result matches Right((4, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #227 (line in Coconut source)

        return _coconut_match_check_0  #227 (line in Coconut source)


    assert unIO(  #224 (line in Coconut source)
        dejafu(  #225 (line in Coconut source)
            "both of them happen",  #226 (line in Coconut source)
            alwaysTrue(lambda result: (_coconut_matches_0(result) and (not TYPE_CHECKING or _coconut.isinstance(result, Right) or _coconut.match_already_handled()))),  #227 (line in Coconut source)
            changing()))  #228 (line in Coconut source)
    var = unIO(RWVar.new(1))  #231 (line in Coconut source)
    assert unIO(RWVar.tryWith(var, pure)) == Just(1)  #232 (line in Coconut source)
    assert unIO(RWVar.tryModify(var, lambda x: pure((x + 1, "was 1")))) == Just("was 1")  #233 (line in Coconut source)
    assert unIO(RWVar.with_(var, lambda _: RWVar.tryModify_(var, pure))) is False  #234 (line in Coconut source)
    raised(lambda: unIO(RWVar.modify_(var, lambda _: throwIO(ErrorCall("no")))))  #235 (line in Coconut source)
    assert unIO(RWVar.tryModify_(var, lambda x: pure(x + 1)))  #236 (line in Coconut source)
    assert unIO(RWVar.with_(var, pure)) == 3  #237 (line in Coconut source)


# Telling others:



def test_broadcasting():  #243 (line in Coconut source)
    @do  #244 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #245 (line in Coconut source)
    async def heard() -> IO[(_coconut.typing.Tuple[int, int])]:  #245 (line in Coconut source)
        news = await Broadcast.new  #246 (line in Coconut source)
        first = await newEmptyMVar  #247 (line in Coconut source)
        await forkIO((bind)(Broadcast.listen(news), _coconut_partial(putMVar, first)))  #248 (line in Coconut source)
        await Broadcast.broadcast(news, 1)  #249 (line in Coconut source)
        mine = await Broadcast.listen(news)  #250 (line in Coconut source)
        theirs = await takeMVar(first)  #251 (line in Coconut source)
        return pure((mine, theirs))  #252 (line in Coconut source)


    assert always((1, 1), heard())  #254 (line in Coconut source)



def test_signalling():  #257 (line in Coconut source)
    @do  #258 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "Maybe": lambda: not TYPE_CHECKING and Maybe})  #259 (line in Coconut source)
    async def signalled() -> IO[(_coconut.typing.Tuple[int, Maybe[int]])]:  #259 (line in Coconut source)
        """Signals until the listener has heard something."""  #260 (line in Coconut source)
        news = await Broadcast.new  #261 (line in Coconut source)
        ready, found = (await newEmptyMVar, await newEmptyMVar)  #262 (line in Coconut source)
        await forkIO(  #263 (line in Coconut source)
            (bind)((seqM)(putMVar(ready, ()), Broadcast.listen(news)), _coconut_partial(putMVar, found)))  #264 (line in Coconut source)
        await takeMVar(ready)  #266 (line in Coconut source)
        await Broadcast.signal(news, 1)  #267 (line in Coconut source)
        now = await Broadcast.tryListen(news)  #268 (line in Coconut source)
        await Broadcast.broadcast(news, 2)  #269 (line in Coconut source)
        heard = await takeMVar(found)  #270 (line in Coconut source)
        return pure((heard, now))  #271 (line in Coconut source)

    # (the listener may not have begun to listen when there's a signal)

    ok = lambda result: result.x in ((1, nothing), (2, nothing))  #274 (line in Coconut source)
    assert unIO(dejafu("it's silent afterwards", alwaysTrue(ok), signalled()))  #275 (line in Coconut source)
    assert unIO(dejafu("nobody waits forever", deadlocksNever, signalled()))  #276 (line in Coconut source)



def test_changing_what_is_broadcast():  #279 (line in Coconut source)
    news = unIO(Broadcast.newBroadcasting(1))  #280 (line in Coconut source)
    assert unIO(Broadcast.listen(news)) == 1  #281 (line in Coconut source)
    unIO(Broadcast.broadcast(news, 2))  #282 (line in Coconut source)
    assert unIO(Broadcast.tryListen(news)) == Just(2)  #283 (line in Coconut source)
    assert unIO(Broadcast.listenTimeout(news, -1)) == Just(2)  #284 (line in Coconut source)
    unIO(Broadcast.silence(news))  #285 (line in Coconut source)
    unIO(Broadcast.silence(news))  #286 (line in Coconut source)
    assert unIO(Broadcast.tryListen(news)) == nothing  #287 (line in Coconut source)
    assert unIO(Broadcast.listenTimeout(news, 1000)) == nothing  #288 (line in Coconut source)
    assert unIO(Broadcast.listenTimeout(news, -1)) == nothing  #289 (line in Coconut source)



def test_events():  #292 (line in Coconut source)
    @do  #293 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "bool": lambda: not TYPE_CHECKING and bool})  #294 (line in Coconut source)
    async def back_and_forth() -> IO[bool]:  #294 (line in Coconut source)
        a, b = (await Event.new, await Event.new)  #295 (line in Coconut source)
        await forkIO((seqM)(Event.wait(a), Event.set(b)))  #296 (line in Coconut source)
        await Event.set(a)  #297 (line in Coconut source)
        await Event.wait(b)  #298 (line in Coconut source)
        return Event.isSet(a)  #299 (line in Coconut source)


    assert always(True, back_and_forth())  #301 (line in Coconut source)
    assert unIO(dejafu("no exceptions", exceptionsNever, back_and_forth()))  #302 (line in Coconut source)
    event = unIO(Event.newSet)  #303 (line in Coconut source)
    assert unIO(Event.waitTimeout(event, 1000))  #304 (line in Coconut source)
    unIO(Event.clear(event))  #305 (line in Coconut source)
    assert not unIO(Event.isSet(event))  #306 (line in Coconut source)
    assert not unIO(Event.waitTimeout(event, 1000))  #307 (line in Coconut source)
    unIO(Event.signal(event))  #308 (line in Coconut source)
    assert not unIO(Event.isSet(event))  #309 (line in Coconut source)
    assert unIO(dejafu("nobody sets it", deadlocksAlways, (bind)(Event.new, Event.wait)))  #310 (line in Coconut source)
