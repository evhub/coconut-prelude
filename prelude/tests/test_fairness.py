#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x48990012

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_fairness.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests that no thread can keep an MVar or STM to itself, and that MVars serve waiting threads in order."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
import time  #4 (line in Coconut source)

from prelude.base.classes import bind  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.classes import seqM  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import ioError  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.io import userError  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #9 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently_  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import race  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryReadMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM import check  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #27 (line in Coconut source)
from prelude.Control.Exception import onException  #36 (line in Coconut source)
from prelude.Control.Monad import forever  #37 (line in Coconut source)
from prelude.tests.helpers import raised  #38 (line in Coconut source)


def _while_busy(hog: IO[T.Any], action: IO[T.Any]) -> float:  #41 (line in Coconut source)
    """How long action takes while another thread does hog over and over."""  #42 (line in Coconut source)
    thread = unIO(forkIO(forever(hog)))  #43 (line in Coconut source)
    time.sleep(0.05)  #44 (line in Coconut source)
    start = time.time()  #45 (line in Coconut source)
    consume((unIO(action) for _ in range(20)))  #46 (line in Coconut source)
    elapsed = time.time() - start  #47 (line in Coconut source)
    unIO(killThread(thread))  #48 (line in Coconut source)
    return elapsed  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_while_busy)  #41 (line in Coconut source)


def test_no_starvation() -> None:  #52 (line in Coconut source)
    work = IO(lambda: sum(range(500)))  #53 (line in Coconut source)
    mvar = unIO(newMVar(0))  #54 (line in Coconut source)
    assert _while_busy(withMVar(mvar, lambda _: work), withMVar(mvar, lambda _: work)) < 5  #55 (line in Coconut source)
    tvar = unIO(newTVarIO(0))  #56 (line in Coconut source)
    assert (  #57 (line in Coconut source)
        _while_busy(atomically(readTVar(tvar)), atomically(modifyTVar(tvar, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))) < 5)  #58 (line in Coconut source)
    assert unIO(atomically(readTVar(tvar))) == 20  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_starvation)  #52 (line in Coconut source)


def test_waking_while_busy() -> None:  #63 (line in Coconut source)
    # a thread that has to be woken up by a transaction also gets its turn
    tvar = unIO(newTVarIO(False))  #65 (line in Coconut source)
    done = unIO(newEmptyMVar)  #66 (line in Coconut source)
    unIO(forkIO((seqM)(atomically((bind)(readTVar(tvar), check)), putMVar(done, "woken"))))  #67 (line in Coconut source)
    hog = unIO(forkIO(forever(atomically(readTVar(tvar)))))  #68 (line in Coconut source)
    unIO(atomically(writeTVar(tvar, True)))  #69 (line in Coconut source)
    assert unIO(takeMVar(done)) == "woken"  #70 (line in Coconut source)
    unIO(killThread(hog))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waking_while_busy)  #63 (line in Coconut source)


def _in_order(actions: _coconut.typing.Sequence[IO[T.Any]]) -> T.List[T.Any]:  #74 (line in Coconut source)
    """Threads that do each of the actions, started in order."""  #75 (line in Coconut source)
    return [(unIO(forkIO(action)), time.sleep(0.02))[0] for action in actions]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #74 (line in Coconut source)


def test_mvar_order() -> None:  #79 (line in Coconut source)
    mvar = unIO(newEmptyMVar)  #80 (line in Coconut source)
    results = unIO(newEmptyMVar)  #81 (line in Coconut source)
    takers = _in_order(  #82 (line in Coconut source)
        [*map(lambda n: (bind)(takeMVar(mvar), (lambda x: putMVar(results, (n, x)))), range(4)),])  #83 (line in Coconut source)
    unIO(killThread(takers[1]))  #85 (line in Coconut source)
    consume((unIO(putMVar(mvar, x)) for x in "abc"))  #86 (line in Coconut source)
    assert sorted((unIO(takeMVar(results)) for _ in range(3))) == [  #87 (line in Coconut source)
        (0, "a"), (2, "b"), (3, "c")]  #88 (line in Coconut source)
    # putMVars wait in order too
    _in_order([putMVar(mvar, n) for n in range(4)])  #91 (line in Coconut source)
    assert (  #92 (line in Coconut source)
        [unIO(takeMVar(mvar)) for _ in range(4)] == [0, 1, 2, 3]  #93 (line in Coconut source)
        and unIO(tryTakeMVar(mvar)) == nothing)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mvar_order)  #79 (line in Coconut source)


def test_mvar_readers() -> None:  #98 (line in Coconut source)
    # as in GHC, everyone who's reading sees the next value, even if someone was already waiting to take it
    mvar = unIO(newEmptyMVar)  #100 (line in Coconut source)
    results = unIO(newEmptyMVar)  #101 (line in Coconut source)
    report = lambda name, action: (bind)(action, (lambda x: putMVar(results, (name, x))))  #102 (line in Coconut source)
    threads = _in_order([  #103 (line in Coconut source)
            report("take", takeMVar(mvar)),  #105 (line in Coconut source)
            report("read", readMVar(mvar)),  #106 (line in Coconut source)
            report("read", readMVar(mvar)),  #107 (line in Coconut source)
            readMVar(mvar)])  #108 (line in Coconut source)
    unIO(killThread(threads[3]))  #111 (line in Coconut source)
    assert unIO(tryPutMVar(mvar, 1))  #112 (line in Coconut source)
    assert sorted((unIO(takeMVar(results)) for _ in range(3))) == [  #113 (line in Coconut source)
        ("read", 1), ("read", 1), ("take", 1)]  #114 (line in Coconut source)
    assert (  #116 (line in Coconut source)
        unIO(tryReadMVar(mvar)) == nothing  #117 (line in Coconut source)
        and unIO(tryPutMVar(mvar, 2))  #118 (line in Coconut source)
        and not unIO(tryPutMVar(mvar, 3)))  #119 (line in Coconut source)
    assert unIO(tryReadMVar(mvar)) == Just(2)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mvar_readers)  #98 (line in Coconut source)


def test_with_async_unmasks() -> None:  #124 (line in Coconut source)
    # an action that never blocks can only be cancelled if it isn't masked
    assert unIO(withAsync(forever((seqM)(pure(()), IO(lambda: ()))), lambda _: pure(1))) == 1  #126 (line in Coconut source)
    assert (  #127 (line in Coconut source)
        unIO(race(forever(IO(lambda: ())), (seqM)(threadDelay(10000), pure("done"))))  #128 (line in Coconut source)
        == Right("done"))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with_async_unmasks)  #124 (line in Coconut source)


def test_map_concurrently() -> None:  #133 (line in Coconut source)
    # every action has its own thread, however many there are, so they can all wait for each other
    n = 100  #135 (line in Coconut source)
    arrived = unIO(newTVarIO(0))  #136 (line in Coconut source)
    meet = lambda _: (seqM)(atomically(modifyTVar(arrived, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), atomically(  #137 (line in Coconut source)
        (bind)(readTVar(arrived), (lambda k: check(k == n)))))  #138 (line in Coconut source)
    unIO(mapConcurrently_(meet, range(n)))  #140 (line in Coconut source)
    assert unIO(mapConcurrently(lambda x: IO(lambda: x * 2), {"a": 1, "b": 2})) == {  #141 (line in Coconut source)
        "a": 2, "b": 4}  #142 (line in Coconut source)
    assert (  #144 (line in Coconut source)
        unIO(mapConcurrently(lambda x: IO(lambda: x * 2), Just(3))) == Just(6)  #145 (line in Coconut source)
        and unIO(mapConcurrently(IO.__pure__, [])) == [])  #146 (line in Coconut source)
    # if one raises, the rest are cancelled before the exception goes on
    cancelled = unIO(newTVarIO(0))  #149 (line in Coconut source)
    sleep = (onException)(threadDelay(10**7), atomically(modifyTVar(cancelled, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #150 (line in Coconut source)
    actions = [sleep, sleep, (seqM)(threadDelay(20000), ioError(userError("oh no")))]  #151 (line in Coconut source)
    assert (  #152 (line in Coconut source)
        "oh no" in str(raised(lambda: unIO(mapConcurrently(ident, actions))))  #153 (line in Coconut source)
        and unIO(readTVarIO(cancelled)) == 2)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map_concurrently)  #133 (line in Coconut source)


def test_kill_comes_first() -> None:  #158 (line in Coconut source)
    # a thread that's killed while it waits doesn't take what comes later
    mvar = unIO(newEmptyMVar)  #160 (line in Coconut source)
    for_each = lambda _: (  #161 (line in Coconut source)
        (bind)(  #163 (line in Coconut source)
        forkIO(takeMVar(mvar)),  #162 (line in Coconut source)
            (lambda tid: (seqM)((seqM)(  #164 (line in Coconut source)
            (seqM)(  #166 (line in Coconut source)
            threadDelay(2000), killThread(tid)), putMVar(  #164 (line in Coconut source)
                mvar, 1)),  #165 (line in Coconut source)
            takeMVar(mvar)))))  #166 (line in Coconut source)
    assert [unIO(for_each(n)) for n in range(30)] == [1,] * 30  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_kill_comes_first)  #158 (line in Coconut source)
