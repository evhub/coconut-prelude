#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf0b83e3e

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_retry.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Retry."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import do  #7 (line in Coconut source)
from prelude import mappend  #7 (line in Coconut source)
from prelude import mempty  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #9 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #9 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Control.Lens import over  #12 (line in Coconut source)
from prelude.Control.Lens import view  #12 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #13 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #13 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #14 (line in Coconut source)
from prelude.Control.Monad.State import get  #14 (line in Coconut source)
from prelude.Control.Monad.State import modify  #14 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #15 (line in Coconut source)
from prelude.Data.IORef import IORef  #16 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #16 (line in Coconut source)
from prelude.Data.IORef import newIORef  #16 (line in Coconut source)
from prelude.Data.IORef import readIORef  #16 (line in Coconut source)
import prelude.Control.Retry as R  #17 (line in Coconut source)
from prelude.Control.Retry import Handler  #18 (line in Coconut source)
from prelude.Control.Retry import RetryStatus  #18 (line in Coconut source)
from prelude.Control.Retry import limitRetries  #18 (line in Coconut source)
from prelude.Control.Retry import constantDelay  #18 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)


def delays(policy: R.RetryPolicyM, n: int=4) -> T.List[T.Any]:  #22 (line in Coconut source)
    return [None if d == nothing else d.x for _, d in unIO(R.simulatePolicy(n, policy))]  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delays)  #22 (line in Coconut source)


def test_policies() -> None:  #26 (line in Coconut source)
    assert delays(constantDelay(5)) == [5,] * 5  #27 (line in Coconut source)
    assert delays(R.exponentialBackoff(10)) == [10, 20, 40, 80, 160]  #28 (line in Coconut source)
    assert delays(R.fibonacciBackoff(10), 6) == [10, 10, 20, 30, 50, 80, 130]  #29 (line in Coconut source)
    assert delays(limitRetries(2)) == [0, 0, None, None, None]  #30 (line in Coconut source)
    assert delays((mappend)(R.exponentialBackoff(10), limitRetries(3))) == [10, 20, 40, None, None]  #31 (line in Coconut source)
    assert delays((mappend)(mempty, constantDelay(3))) == [3,] * 5  #32 (line in Coconut source)
    assert delays(R.capDelay(50, R.exponentialBackoff(10))) == [10, 20, 40, 50, 50]  #33 (line in Coconut source)
    assert delays(R.limitRetriesByDelay(40, R.exponentialBackoff(10))) == [10, 20, None, None, None]  #34 (line in Coconut source)
    assert delays(R.limitRetriesByCumulativeDelay(35, constantDelay(10))) == [10, 10, 10, None, None]  #35 (line in Coconut source)
    assert all((b <= d <= 2 * b for b, d in zip([5, 10, 20], delays(R.fullJitterBackoff(10)))))  #36 (line in Coconut source)
    assert delays(R.exponentialBackoff(10), 200)[-1] == 2**63 - 1  #37 (line in Coconut source)
    assert R.applyPolicy(constantDelay(7), RetryStatus(1, 7, Just(7))) == pure(Just(RetryStatus(2, 14, Just(7))))  #38 (line in Coconut source)
    assert R.simulatePolicy(1, R.natTransformRetryPolicy(lambda m: asTypeOf(m, Identity(None)), limitRetries(1))) == Identity(  #39 (line in Coconut source)
        [(0, Just(0)), (1, nothing)])  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_policies)  #26 (line in Coconut source)


def test_lenses() -> None:  #44 (line in Coconut source)
    assert view(R.rsIterNumberL, R.defaultRetryStatus) == 0  #45 (line in Coconut source)
    assert over(R.rsCumulativeDelayL, (_coconut_complex_partial(_coconut.operator.add, {1: 3}, 2, ())), R.defaultRetryStatus) == RetryStatus(0, 3, nothing)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #44 (line in Coconut source)


@do  #49 (line in Coconut source)
async def counted(run: _coconut.typing.Callable[[_coconut.typing.Callable[[], IO[int]]], IO[T.Any]]) -> IO[(_coconut.typing.Tuple[int, T.Any])]:  #50 (line in Coconut source)
    """How many times run called the action it was given, and its result, or its exception."""  #51 (line in Coconut source)
    ref: IORef[int] = await newIORef(0)  #52 (line in Coconut source)
    result = await IO(lambda: raised_or(lambda: unIO(run(lambda: atomicModifyIORef_(ref, lambda n: (n + 1, n + 1))))))  #53 (line in Coconut source)
    times: int = await readIORef(ref)  #54 (line in Coconut source)
    return pure((times, result))  #55 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted)  #49 (line in Coconut source)


def raised_or(thunk: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #58 (line in Coconut source)
    _coconut_where_result_0 = safe_call(thunk)  #61 (line in Coconut source)


    return (_coconut_where_result_0.result if _coconut_where_result_0.error is None else type(_coconut_where_result_0.error).__name__)  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(raised_or)  #58 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def failing(tries: int, exc: BaseException, action: _coconut.typing.Callable[[], IO[int]]) -> IO[int]:  #64 (line in Coconut source)
    """Fails until it's been tried enough times."""  #65 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action(), (lambda n: throwIO(exc) if n < tries else pure(n)))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing)  #64 (line in Coconut source)


def test_retrying() -> None:  #69 (line in Coconut source)
    until = lambda k: lambda _, n: pure(n < k)  #70 (line in Coconut source)
    assert unIO(counted(lambda act: R.retrying(limitRetries(5), until(3), lambda _: act()))) == (3, 3)  #71 (line in Coconut source)
    assert unIO(counted(lambda act: R.retrying(limitRetries(5), until(100), lambda _: act()))) == (6, 6)  #72 (line in Coconut source)
    dynamic = lambda _, n: pure(R.ConsultPolicyOverrideDelay(1) if n < 3 else R.DontRetry())  #73 (line in Coconut source)
# (the policy's own delay would be far too long)
    assert unIO(counted(lambda act: R.retryingDynamic(constantDelay(10**10), dynamic, lambda _: act()))) == (3, 3)  #75 (line in Coconut source)
    statuses = R.retrying((mappend)(constantDelay(1), limitRetries(2)), lambda _, _s: pure(True), pure)  #76 (line in Coconut source)
    assert unIO(statuses) == RetryStatus(2, 2, Just(1))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_retrying)  #69 (line in Coconut source)


def test_recovering() -> None:  #80 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #81 (line in Coconut source)
        else:  #81 (line in Coconut source)
            try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #81 (line in Coconut source)
            except _coconut.NameError: pass  #81 (line in Coconut source)
        @_coconut_tco  #81 (line in Coconut source)
        def _coconut_lambda_0(_: ValueError):  #81 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #81 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ValueError": lambda: ValueError})  #81 (line in Coconut source)



        return _coconut_lambda_0  #82 (line in Coconut source)
    on_value_errors = [lambda _: Handler(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))),]  #81 (line in Coconut source)
    five = limitRetries(5)  #82 (line in Coconut source)
    assert unIO(counted(lambda act: R.recovering(five, on_value_errors, lambda _: failing(3, ValueError(), act)))) == (3, 3)  #83 (line in Coconut source)
    assert unIO(counted(lambda act: R.recovering(five, on_value_errors, lambda _: failing(9, ValueError(), act)))) == (  #84 (line in Coconut source)
        6, "ValueError")  #85 (line in Coconut source)
    assert unIO(counted(lambda act: R.recovering(five, on_value_errors, lambda _: failing(3, KeyError(), act)))) == (  #87 (line in Coconut source)
        1, "KeyError")  #88 (line in Coconut source)
    assert unIO(counted(lambda act: R.recoverAll(five, lambda _: failing(3, KeyError(), act)))) == (3, 3)  #90 (line in Coconut source)
    assert unIO(counted(lambda act: R.recoverAll(five, lambda _: failing(9, KeyError(), act)))) == (6, "KeyError")  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recovering)  #80 (line in Coconut source)


def test_a_thread_that_retries_forever_can_be_killed() -> None:  #94 (line in Coconut source)
    @do  #95 (line in Coconut source)
    async def go() -> IO[str]:  #96 (line in Coconut source)
        done = await newEmptyMVar  #97 (line in Coconut source)
        ready = await newEmptyMVar  #98 (line in Coconut source)
        tid = await forkIO(  #99 (line in Coconut source)
            R.recoverAll(constantDelay(100), lambda _: (seqM)(putMVar(ready, ()), throwIO(ValueError()))))  #100 (line in Coconut source)
        await takeMVar(ready)  #102 (line in Coconut source)
        await takeMVar(ready)  #103 (line in Coconut source)
        await threadDelay(1000)  #104 (line in Coconut source)
        await killThread(tid)  #105 (line in Coconut source)
        await forkIO(putMVar(done, "killed"))  #106 (line in Coconut source)
        return takeMVar(done)  #107 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "str": lambda: str})  #95 (line in Coconut source)


    assert unIO(go()) == "killed"  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_thread_that_retries_forever_can_be_killed)  #94 (line in Coconut source)


def test_other_monads() -> None:  #112 (line in Coconut source)
# (its state survives the retries that a result asked for)
    counting = R.retrying(limitRetries(9), lambda _, n: pure(n < 4), lambda _: (seqM)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), get))  #114 (line in Coconut source)
    assert unIO(evalStateT(counting, 0)) == 4  #115 (line in Coconut source)
    fails = R.retryOnError(limitRetries(3), lambda _, err: pure(err == "again"), lambda s: throwError(  #116 (line in Coconut source)
        "again" if s.rsIterNumber < 2 else "enough"))  #117 (line in Coconut source)
    assert unIO(runExceptT(fails)) == Left("enough")  #119 (line in Coconut source)
    works = R.retryOnError(limitRetries(3), lambda _, _err: pure(True), lambda s: (  #120 (line in Coconut source)
        throwError("again") if s.rsIterNumber < 2 else pure(s.rsIterNumber)))  #121 (line in Coconut source)
    assert unIO(runExceptT(works)) == Right(2)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_monads)  #112 (line in Coconut source)


def test_stepping() -> None:  #126 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #127 (line in Coconut source)
        else:  #127 (line in Coconut source)
            try: _ = _coconut_lambda_locals_1['_'] if '_' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #127 (line in Coconut source)
            except _coconut.NameError: pass  #127 (line in Coconut source)
        @_coconut_tco  #127 (line in Coconut source)
        def _coconut_lambda_1(_: Exception):  #127 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #127 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"Exception": lambda: Exception})  #127 (line in Coconut source)



        return _coconut_lambda_1  #128 (line in Coconut source)
    on_any = [lambda _: Handler(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))),]  #127 (line in Coconut source)

    @do  #129 (line in Coconut source)
    async def go() -> IO[T.Any]:  #130 (line in Coconut source)
        scheduled: IORef[T.Any] = await newIORef(None)  #131 (line in Coconut source)
        schedule = lambda status: atomicModifyIORef_(scheduled, lambda _: (status, ()))  #132 (line in Coconut source)
        fine = await R.stepping(limitRetries(1), on_any, schedule, lambda _: pure(5), R.defaultRetryStatus)  #133 (line in Coconut source)
        failed = await R.stepping(limitRetries(1), on_any, schedule, lambda _: throwIO(KeyError()), R.defaultRetryStatus)  #134 (line in Coconut source)
        later: RetryStatus = await readIORef(scheduled)  #135 (line in Coconut source)
        return pure(  #136 (line in Coconut source)
            (fine, failed, later, R.stepping(limitRetries(1), on_any, schedule, lambda _: throwIO(KeyError()), later)))  #137 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #129 (line in Coconut source)


    fine, failed, later, last = unIO(go())  #140 (line in Coconut source)
    assert (fine, failed, later) == (Just(5), nothing, RetryStatus(1, 0, Just(0)))  #141 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(last)), KeyError)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stepping)  #126 (line in Coconut source)


def test_reports(capsys: T.Any) -> None:  #145 (line in Coconut source)
    unIO(R.simulatePolicyPP(2, (mappend)(R.exponentialBackoff(600), limitRetries(2))))  #146 (line in Coconut source)
    assert capsys.readouterr().out.splitlines() == [  #147 (line in Coconut source)
        "0: 600us", "1: 1.2ms", "2: Inhibit", "Total cumulative delay would be: 1.8ms"]  #148 (line in Coconut source)

    @do  #151 (line in Coconut source)
    async def go() -> IO[T.List[str]]:  #152 (line in Coconut source)
        log: IORef[T.List[str]] = await newIORef([])  #153 (line in Coconut source)
        @_coconut_tco  #154 (line in Coconut source)
        def _coconut_lambda_2(e: ValueError):  #154 (line in Coconut source)
            return _coconut_tail_call_of(pure)(str(e) != "bad")  #154 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"ValueError": lambda: ValueError})  #154 (line in Coconut source)



        handler = _coconut_lambda_partial(R.logRetries, (_coconut_lambda_2), lambda retry, e, status: atomicModifyIORef_(  #154 (line in Coconut source)
            log, lambda old: ([*old, R.defaultLogMsg(retry, e, status)], ())))  #155 (line in Coconut source)
        failing_twice = lambda s: throwIO(ValueError("oops" if s.rsIterNumber < 1 else "bad"))  #157 (line in Coconut source)
        await IO(lambda: raised(lambda: unIO(R.recovering(limitRetries(5), [handler,], failing_twice))))  #158 (line in Coconut source)
        return readIORef(log)  #159 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #151 (line in Coconut source)


    assert unIO(go()) == ["[retry:0] Encountered oops. Retrying.", "[retry:1] Encountered bad. Crashing."]  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reports)  #145 (line in Coconut source)


def test_long_retries_dont_overflow_the_stack() -> None:  #164 (line in Coconut source)
    assert unIO(R.retrying(limitRetries(5000), lambda _, _s: pure(True), lambda s: pure(s.rsIterNumber))) == 5000  #165 (line in Coconut source)
    with pytest.raises(ValueError):  #166 (line in Coconut source)
        unIO(R.recoverAll(limitRetries(3000), lambda _: throwIO(ValueError())))  #167 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_retries_dont_overflow_the_stack)  #164 (line in Coconut source)
