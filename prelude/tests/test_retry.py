#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfd1359e9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_retry.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Retry."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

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
from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #22 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #22 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #24 (line in Coconut source)
from prelude.Control.Lens import over  #25 (line in Coconut source)
from prelude.Control.Lens import view  #25 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #26 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #26 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #27 (line in Coconut source)
from prelude.Control.Monad.State import get  #27 (line in Coconut source)
from prelude.Control.Monad.State import modify  #27 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #28 (line in Coconut source)
from prelude.Data.IORef import IORef  #29 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #29 (line in Coconut source)
from prelude.Data.IORef import newIORef  #29 (line in Coconut source)
from prelude.Data.IORef import readIORef  #29 (line in Coconut source)
import prelude.Control.Retry as R  #30 (line in Coconut source)
from prelude.Control.Retry import Handler  #31 (line in Coconut source)
from prelude.Control.Retry import RetryStatus  #31 (line in Coconut source)
from prelude.Control.Retry import limitRetries  #31 (line in Coconut source)
from prelude.Control.Retry import constantDelay  #31 (line in Coconut source)
from prelude.tests.helpers import raised  #32 (line in Coconut source)


def delays(policy: R.RetryPolicyM, n: int=4) -> T.List[T.Any]:  #35 (line in Coconut source)
    return [None if d == nothing else d.x for _, d in unIO(R.simulatePolicy(n, policy))]  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delays)  #35 (line in Coconut source)


def test_policies() -> None:  #39 (line in Coconut source)
    assert delays(constantDelay(5)) == [5,] * 5  #40 (line in Coconut source)
    assert delays(R.exponentialBackoff(10)) == [10, 20, 40, 80, 160]  #41 (line in Coconut source)
    assert delays(R.fibonacciBackoff(10), 6) == [10, 10, 20, 30, 50, 80, 130]  #42 (line in Coconut source)
    assert delays(limitRetries(2)) == [0, 0, None, None, None]  #43 (line in Coconut source)
    assert delays((mappend)(R.exponentialBackoff(10), limitRetries(3))) == [  #44 (line in Coconut source)
        10, 20, 40, None, None]  #45 (line in Coconut source)
    assert delays((mappend)(mempty, constantDelay(3))) == [3,] * 5  #47 (line in Coconut source)
    assert delays(R.capDelay(50, R.exponentialBackoff(10))) == [10, 20, 40, 50, 50]  #48 (line in Coconut source)
    assert delays(R.limitRetriesByDelay(40, R.exponentialBackoff(10))) == [  #49 (line in Coconut source)
        10, 20, None, None, None]  #50 (line in Coconut source)
    assert delays(R.limitRetriesByCumulativeDelay(35, constantDelay(10))) == [  #52 (line in Coconut source)
        10, 10, 10, None, None]  #53 (line in Coconut source)
    assert all(  #55 (line in Coconut source)
        (b <= d <= 2 * b for b, d in zip([5, 10, 20], delays(R.fullJitterBackoff(10)))))  #56 (line in Coconut source)
    assert delays(R.exponentialBackoff(10), 200)[-1] == 2**63 - 1  #58 (line in Coconut source)
    assert R.applyPolicy(constantDelay(7), RetryStatus(1, 7, Just(7))) == pure(  #59 (line in Coconut source)
        Just(RetryStatus(2, 14, Just(7))))  #60 (line in Coconut source)
    assert R.simulatePolicy(1, R.natTransformRetryPolicy(lambda m: asTypeOf(m, Identity(None)), limitRetries(1))) == Identity(  #62 (line in Coconut source)
        [(0, Just(0)), (1, nothing)])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_policies)  #39 (line in Coconut source)


def test_lenses() -> None:  #67 (line in Coconut source)
    assert view(R.rsIterNumberL, R.defaultRetryStatus) == 0  #68 (line in Coconut source)
    assert over(R.rsCumulativeDelayL, (_coconut_complex_partial(_coconut.operator.add, {1: 3}, 2, ())), R.defaultRetryStatus) == RetryStatus(  #69 (line in Coconut source)
        0, 3, nothing)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #67 (line in Coconut source)


@do  #74 (line in Coconut source)
@_coconut_lazy_annotated  #75 (line in Coconut source)
async def counted(run: _coconut.typing.Callable[[_coconut.typing.Callable[[], IO[int]]], IO[T.Any]]) -> IO[(_coconut.typing.Tuple[int, T.Any])]:  #75 (line in Coconut source)
    """How many times run called the action it was given, and its result, or its exception."""  #76 (line in Coconut source)
    ref: IORef[int] = await newIORef(0)  #77 (line in Coconut source)
    result = await IO(  #78 (line in Coconut source)
        lambda: raised_or(  #79 (line in Coconut source)
            lambda: unIO(  #80 (line in Coconut source)
                run(lambda: atomicModifyIORef_(ref, lambda n: (n + 1, n + 1))))))  #81 (line in Coconut source)
    times: int = await readIORef(ref)  #85 (line in Coconut source)
    return pure((times, result))  #86 (line in Coconut source)



def raised_or(thunk: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #89 (line in Coconut source)
    _coconut_where_result_0 = safe_call(thunk)  #92 (line in Coconut source)


    return (_coconut_where_result_0.result if _coconut_where_result_0.error is None else type(_coconut_where_result_0.error).__name__)  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(raised_or)  #89 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def failing(tries: int, exc: BaseException, action: _coconut.typing.Callable[[], IO[int]]) -> IO[int]:  #95 (line in Coconut source)
    """Fails until it's been tried enough times."""  #96 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action(), (lambda n: throwIO(exc) if n < tries else pure(n)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing)  #95 (line in Coconut source)


def test_retrying() -> None:  #100 (line in Coconut source)
    until = lambda k: lambda _, n: pure(n < k)  #101 (line in Coconut source)
    assert unIO(counted(lambda act: R.retrying(limitRetries(5), until(3), lambda _: act()))) == (  #102 (line in Coconut source)
        3, 3)  #103 (line in Coconut source)
    assert unIO(counted(lambda act: R.retrying(limitRetries(5), until(100), lambda _: act()))) == (  #105 (line in Coconut source)
        6, 6)  #106 (line in Coconut source)
    dynamic = lambda _, n: pure(R.ConsultPolicyOverrideDelay(1) if n < 3 else R.DontRetry())  #108 (line in Coconut source)
    # (the policy's own delay would be far too long)
    assert (  #110 (line in Coconut source)
        unIO(  #111 (line in Coconut source)
            counted(lambda act: R.retryingDynamic(constantDelay(10**10), dynamic, lambda _: act())))  #112 (line in Coconut source)
        == (3, 3))  #114 (line in Coconut source)
    statuses = R.retrying(  #116 (line in Coconut source)
        (mappend)(constantDelay(1), limitRetries(2)), lambda _, _s: pure(True), pure)  #117 (line in Coconut source)
    assert unIO(statuses) == RetryStatus(2, 2, Just(1))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_retrying)  #100 (line in Coconut source)


def test_recovering() -> None:  #122 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #123 (line in Coconut source)
        if TYPE_CHECKING:  #123 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #123 (line in Coconut source)
        else:  #123 (line in Coconut source)
            try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #123 (line in Coconut source)
            except _coconut.NameError: pass  #123 (line in Coconut source)
        @_coconut_tco  #123 (line in Coconut source)
        def _coconut_lambda_0(_: ValueError):  #123 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #123 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ValueError": lambda: ValueError})  #123 (line in Coconut source)




        return _coconut_lambda_0  #123 (line in Coconut source)
    on_value_errors = [lambda _: Handler(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))),]  #123 (line in Coconut source)
    five = limitRetries(5)  #124 (line in Coconut source)
    assert (  #125 (line in Coconut source)
        unIO(  #126 (line in Coconut source)
            counted(  #127 (line in Coconut source)
                lambda act: R.recovering(  #128 (line in Coconut source)
                    five, on_value_errors, lambda _: failing(3, ValueError(), act))))  #129 (line in Coconut source)
        == (3, 3))  #133 (line in Coconut source)
    assert unIO(counted(lambda act: R.recovering(five, on_value_errors, lambda _: failing(9, ValueError(), act)))) == (  #135 (line in Coconut source)
        6, "ValueError")  #136 (line in Coconut source)
    assert unIO(counted(lambda act: R.recovering(five, on_value_errors, lambda _: failing(3, KeyError(), act)))) == (  #138 (line in Coconut source)
        1, "KeyError")  #139 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        unIO(counted(lambda act: R.recoverAll(five, lambda _: failing(3, KeyError(), act))))  #142 (line in Coconut source)
        == (3, 3))  #143 (line in Coconut source)
    assert (  #145 (line in Coconut source)
        unIO(counted(lambda act: R.recoverAll(five, lambda _: failing(9, KeyError(), act))))  #146 (line in Coconut source)
        == (6, "KeyError"))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recovering)  #122 (line in Coconut source)


def test_a_thread_that_retries_forever_can_be_killed() -> None:  #151 (line in Coconut source)
    @do  #152 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "str": lambda: not TYPE_CHECKING and str})  #153 (line in Coconut source)
    async def go() -> IO[str]:  #153 (line in Coconut source)
        done = await newEmptyMVar  #154 (line in Coconut source)
        ready = await newEmptyMVar  #155 (line in Coconut source)
        tid = await forkIO(  #156 (line in Coconut source)
            R.recoverAll(  #157 (line in Coconut source)
                constantDelay(100), lambda _: (seqM)(putMVar(ready, ()), throwIO(ValueError()))))  #158 (line in Coconut source)
        await takeMVar(ready)  #161 (line in Coconut source)
        await takeMVar(ready)  #162 (line in Coconut source)
        await threadDelay(1000)  #163 (line in Coconut source)
        await killThread(tid)  #164 (line in Coconut source)
        await forkIO(putMVar(done, "killed"))  #165 (line in Coconut source)
        return takeMVar(done)  #166 (line in Coconut source)


    assert unIO(go()) == "killed"  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_thread_that_retries_forever_can_be_killed)  #151 (line in Coconut source)


def test_other_monads() -> None:  #171 (line in Coconut source)
    # (its state survives the retries that a result asked for)
    counting = R.retrying(  #173 (line in Coconut source)
        limitRetries(9), lambda _, n: pure(n < 4), lambda _: (seqM)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), get))  #174 (line in Coconut source)
    assert unIO(evalStateT(counting, 0)) == 4  #176 (line in Coconut source)
    fails = R.retryOnError(limitRetries(3), lambda _, err: pure(err == "again"), lambda s: throwError(  #177 (line in Coconut source)
        "again" if s.rsIterNumber < 2 else "enough"))  #178 (line in Coconut source)
    assert unIO(runExceptT(fails)) == Left("enough")  #180 (line in Coconut source)
    works = R.retryOnError(limitRetries(3), lambda _, _err: pure(True), lambda s: (  #181 (line in Coconut source)
        throwError("again") if s.rsIterNumber < 2 else pure(s.rsIterNumber)))  #182 (line in Coconut source)
    assert unIO(runExceptT(works)) == Right(2)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_monads)  #171 (line in Coconut source)


def test_stepping() -> None:  #187 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #188 (line in Coconut source)
        if TYPE_CHECKING:  #188 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #188 (line in Coconut source)
        else:  #188 (line in Coconut source)
            try: _ = _coconut_lambda_locals_1['_'] if '_' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #188 (line in Coconut source)
            except _coconut.NameError: pass  #188 (line in Coconut source)
        @_coconut_tco  #188 (line in Coconut source)
        def _coconut_lambda_1(_: Exception):  #188 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #188 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"Exception": lambda: Exception})  #188 (line in Coconut source)




        return _coconut_lambda_1  #188 (line in Coconut source)
    on_any = [lambda _: Handler(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))),]  #188 (line in Coconut source)

    @do  #190 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #191 (line in Coconut source)
    async def go() -> IO[T.Any]:  #191 (line in Coconut source)
        scheduled: IORef[T.Any] = await newIORef(None)  #192 (line in Coconut source)
        schedule = lambda status: atomicModifyIORef_(scheduled, lambda _: (status, ()))  #193 (line in Coconut source)
        fine = await R.stepping(  #194 (line in Coconut source)
            limitRetries(1), on_any, schedule, lambda _: pure(5), R.defaultRetryStatus)  #195 (line in Coconut source)
        failed = await R.stepping(  #197 (line in Coconut source)
            limitRetries(1),  #198 (line in Coconut source)
            on_any,  #199 (line in Coconut source)
            schedule,  #200 (line in Coconut source)
            lambda _: throwIO(KeyError()),  #201 (line in Coconut source)
            R.defaultRetryStatus)  #202 (line in Coconut source)
        later: RetryStatus = await readIORef(scheduled)  #204 (line in Coconut source)
        return pure((  #205 (line in Coconut source)
                fine,  #207 (line in Coconut source)
                failed,  #208 (line in Coconut source)
                later,  #209 (line in Coconut source)
                R.stepping(  #210 (line in Coconut source)
                    limitRetries(1), on_any, schedule, lambda _: throwIO(KeyError()), later)))  #211 (line in Coconut source)


    fine, failed, later, last = unIO(go())  #216 (line in Coconut source)
    assert (fine, failed, later) == (Just(5), nothing, RetryStatus(1, 0, Just(0)))  #217 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(last)), KeyError)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stepping)  #187 (line in Coconut source)


def test_reports(capsys: T.Any) -> None:  #221 (line in Coconut source)
    unIO(R.simulatePolicyPP(2, (mappend)(R.exponentialBackoff(600), limitRetries(2))))  #222 (line in Coconut source)
    assert capsys.readouterr().out.splitlines() == [  #223 (line in Coconut source)
        "0: 600us", "1: 1.2ms", "2: Inhibit", "Total cumulative delay would be: 1.8ms"]  #224 (line in Coconut source)

    @do  #227 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #228 (line in Coconut source)
    async def go() -> IO[T.List[str]]:  #228 (line in Coconut source)
        log: IORef[T.List[str]] = await newIORef([])  #229 (line in Coconut source)
        @_coconut_tco  #230 (line in Coconut source)
        def _coconut_lambda_2(e: ValueError):  #230 (line in Coconut source)
            return _coconut_tail_call_of(pure)(str(e) != "bad")  #230 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"ValueError": lambda: ValueError})  #230 (line in Coconut source)



        handler = _coconut_lambda_partial(R.logRetries, (_coconut_lambda_2), lambda retry, e, status: atomicModifyIORef_(  #230 (line in Coconut source)
            log, lambda old: ([*old, R.defaultLogMsg(retry, e, status)], ())))  #231 (line in Coconut source)
        failing_twice = lambda s: throwIO(ValueError("oops" if s.rsIterNumber < 1 else "bad"))  #233 (line in Coconut source)
        await IO(  #234 (line in Coconut source)
            lambda: raised(  #235 (line in Coconut source)
                lambda: unIO(R.recovering(limitRetries(5), [handler,], failing_twice))))  #236 (line in Coconut source)
        return readIORef(log)  #239 (line in Coconut source)


    assert unIO(go()) == [  #241 (line in Coconut source)
        "[retry:0] Encountered oops. Retrying.", "[retry:1] Encountered bad. Crashing."]  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reports)  #221 (line in Coconut source)


def test_long_retries_dont_overflow_the_stack() -> None:  #246 (line in Coconut source)
    assert (  #247 (line in Coconut source)
        unIO(  #248 (line in Coconut source)
            R.retrying(  #249 (line in Coconut source)
                limitRetries(5000), lambda _, _s: pure(True), lambda s: pure(s.rsIterNumber)))  #250 (line in Coconut source)
        == 5000)  #253 (line in Coconut source)
    with pytest.raises(ValueError):  #255 (line in Coconut source)
        unIO(R.recoverAll(limitRetries(3000), lambda _: throwIO(ValueError())))  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_retries_dont_overflow_the_stack)  #246 (line in Coconut source)
