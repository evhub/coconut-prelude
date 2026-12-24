#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x42423f26

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_deadlock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the exceptions of Control.Exception, exception contexts, deadlock detection, and Chan."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import signal  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)
import threading  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Unit  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude import do  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import bind  #9 (line in Coconut source)
from prelude import seqM  #9 (line in Coconut source)
from prelude import mappend  #9 (line in Coconut source)
from prelude import mempty  #9 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #10 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnSTM  #10 (line in Coconut source)
from prelude.Control.Exception import NestedAtomically  #10 (line in Coconut source)
from prelude.Control.Exception import PatternMatchFail  #10 (line in Coconut source)
from prelude.Control.Exception import RecSelError  #10 (line in Coconut source)
from prelude.Control.Exception import RecConError  #10 (line in Coconut source)
from prelude.Control.Exception import SomeException  #10 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #10 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #10 (line in Coconut source)
from prelude.Control.Exception import allowInterrupt  #10 (line in Coconut source)
from prelude.Control.Exception import catch  #10 (line in Coconut source)
from prelude.Control.Exception import finally_  #10 (line in Coconut source)
from prelude.Control.Exception import fromException  #10 (line in Coconut source)
from prelude.Control.Exception import mapException  #10 (line in Coconut source)
from prelude.Control.Exception import mask_  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #10 (line in Coconut source)
from prelude.Control.Exception import toException  #10 (line in Coconut source)
from prelude.Control.Exception import try_  #10 (line in Coconut source)
from prelude.Control.Exception.Context import ErrorAnnotation  #30 (line in Coconut source)
from prelude.Control.Exception.Context import ExceptionContext  #30 (line in Coconut source)
from prelude.Control.Exception.Context import addExceptionAnnotation  #30 (line in Coconut source)
from prelude.Control.Exception.Context import annotateIO  #30 (line in Coconut source)
from prelude.Control.Exception.Context import catchNoPropagate  #30 (line in Coconut source)
from prelude.Control.Exception.Context import displayExceptionContext  #30 (line in Coconut source)
from prelude.Control.Exception.Context import emptyExceptionContext  #30 (line in Coconut source)
from prelude.Control.Exception.Context import getExceptionAnnotations  #30 (line in Coconut source)
from prelude.Control.Exception.Context import rethrowIO  #30 (line in Coconut source)
from prelude.Control.Exception.Context import someExceptionContext  #30 (line in Coconut source)
from prelude.Control.Exception.Context import tryWithContext  #30 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #43 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #43 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #43 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #43 (line in Coconut source)
from prelude.Control.Concurrent import throwTo  #43 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #43 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #44 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #44 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #44 (line in Coconut source)
from prelude.Control.Concurrent.Chan import dupChan  #44 (line in Coconut source)
from prelude.Control.Concurrent.Chan import getChanContents  #44 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeList2Chan  #44 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #45 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #45 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #45 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #45 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #45 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #45 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #46 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #46 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #46 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #46 (line in Coconut source)
from prelude.Control.Concurrent.STM import check  #46 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #47 (line in Coconut source)
from prelude.System.Timeout import timeout  #48 (line in Coconut source)
from prelude.tests.helpers import raised  #49 (line in Coconut source)


@pytest.fixture(autouse=True)  #52 (line in Coconut source)
def without_signal_handlers():  #53 (line in Coconut source)
    """
    Puts the default signal handlers back for each test, since deadlocks
    aren't detected if there are others (some of pytest's plugins add some),
    which could wake a thread.
    """  #58 (line in Coconut source)
    handlers = [(sig, signal.getsignal(sig)) for sig in signal.valid_signals()]  #59 (line in Coconut source)
    changed = [(sig, f) for sig, f in handlers if callable(f) and f is not signal.default_int_handler]  #60 (line in Coconut source)
    consume((signal.signal(sig, signal.SIG_DFL) for sig, _ in changed))  #61 (line in Coconut source)
    yield  #62 (line in Coconut source)
    consume((signal.signal(sig, f) for sig, f in changed))  #63 (line in Coconut source)



def alone() -> bool:  #66 (line in Coconut source)
    """
    Whether this is the only thread, waiting for the threads that other
    tests forked to finish (since any of them could wake this one).
    """  #70 (line in Coconut source)
    others = [t for t in threading.enumerate() if t is not threading.current_thread()]  #71 (line in Coconut source)
    consume((t.join(5) for t in others))  #72 (line in Coconut source)
    return threading.active_count() == 1  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alone)  #66 (line in Coconut source)


def test_exception_types() -> None:  #76 (line in Coconut source)
    def half(x: int) -> int:  #77 (line in Coconut source)
        _coconut_case_match_to_0 = x  #78 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        if _coconut_case_match_to_0 == 2:  #79 (line in Coconut source)
            _coconut_case_match_check_0 = True  #79 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
            return 1  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                try: assert x not in (2,)  #81 (line in Coconut source)
                finally: pass  #81 (line in Coconut source)
            _coconut_match_to_0 = x  # type: ignore  #82 (line in Coconut source)
            _coconut_match_check_0 = False  # type: ignore  #82 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_to_0, _coconut.dict) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Mapping)):  # type: ignore  #82 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_to_0.get("never", _coconut_sentinel)  # type: ignore  #82 (line in Coconut source)
                if _coconut_match_temp_0 is not _coconut_sentinel:  # type: ignore  #82 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #82 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #82 (line in Coconut source)
                return 0  #83 (line in Coconut source)
        return -1  #84 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(half, None, lambda: {"int": lambda: int})  #77 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0')  #86 (line in Coconut source)
    def only_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #86 (line in Coconut source)
        _coconut_match_check_1 = False  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if _coconut_match_args_len == 1:  #86 (line in Coconut source)
            if _coconut_match_args[0] == 1:  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_1 = True  #86 (line in Coconut source)
        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('def \\only_one(1) = "one"', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)

        return "one"  #86 (line in Coconut source)

    if TYPE_CHECKING:  #86 (line in Coconut source)
        @_coconut_match_signature(only_one)  # type: ignore  #86 (line in Coconut source)
        def only_one(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #86 (line in Coconut source)


    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: only_one(2))), PatternMatchFail)  # type: ignore  #88 (line in Coconut source)
    assert half(3) == -1  #89 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Just(1).y)), RecSelError)  # type: ignore  #90 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Just())), RecConError)  # type: ignore  #91 (line in Coconut source)
    err = ValueError("x")  #92 (line in Coconut source)
    assert toException(err) is err  #93 (line in Coconut source)
    assert fromException(ValueError, err) == Just(err)  #94 (line in Coconut source)
    assert fromException(KeyError, err) == nothing  #95 (line in Coconut source)
    assert issubclass(ThreadKilled, SomeAsyncException) and not issubclass(ThreadKilled, SomeException)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exception_types)  #76 (line in Coconut source)


def test_mapException() -> None:  #99 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def _coconut_lambda_0(e: ZeroDivisionError):  #100 (line in Coconut source)
        return _coconut_tail_call_of(ValueError)("wrapped: " + str(e))  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ZeroDivisionError": lambda: ZeroDivisionError})  #100 (line in Coconut source)



    wrap = _coconut_lambda_0  #100 (line in Coconut source)
    err = raised(_coconut_implicit_lambda(lambda _=None: mapException(wrap, lambda: 1 // 0)))  #101 (line in Coconut source)
    assert (isinstance)(err, ValueError) and (isinstance)(err.__cause__, ZeroDivisionError)  #102 (line in Coconut source)
    assert mapException(wrap, lambda: 1) == 1  #103 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: mapException(wrap, lambda: {}["k"]))), KeyError)  # type: ignore  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapException)  #99 (line in Coconut source)


def test_blocked_indefinitely_on_an_MVar() -> None:  #107 (line in Coconut source)
    assert alone()  #108 (line in Coconut source)
    mvar: MVar[int] = unIO(newEmptyMVar)  #109 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(takeMVar(mvar)))), BlockedIndefinitelyOnMVar)  #110 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(readMVar(mvar)))), BlockedIndefinitelyOnMVar)  #111 (line in Coconut source)
    full = unIO(newMVar(1))  #112 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(putMVar(full, 2)))), BlockedIndefinitelyOnMVar)  #113 (line in Coconut source)
# the exception can be handled like any other
    @_coconut_tco  #115 (line in Coconut source)
    def _coconut_lambda_1(_: BlockedIndefinitelyOnMVar):  #115 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(0)  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"BlockedIndefinitelyOnMVar": lambda: BlockedIndefinitelyOnMVar})  #115 (line in Coconut source)



    recovered = catch(takeMVar(mvar), _coconut_lambda_1)  #115 (line in Coconut source)
    assert unIO(recovered) == 0  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocked_indefinitely_on_an_MVar)  #107 (line in Coconut source)


def test_deadlock_between_threads() -> None:  #119 (line in Coconut source)
    assert alone()  #120 (line in Coconut source)

    @do  #122 (line in Coconut source)
    async def lock_both() -> IO[T.Any]:  #123 (line in Coconut source)
        x: MVar[int] = await newMVar(1)  #124 (line in Coconut source)
        y: MVar[int] = await newMVar(2)  #125 (line in Coconut source)
        started: MVar[Unit] = await newEmptyMVar  #126 (line in Coconut source)
        await takeMVar(x)  #127 (line in Coconut source)
# this thread takes y and then waits for x, and the main one the other way around
        tid = await forkIO((seqM)((seqM)(takeMVar(y), putMVar(started, ())), takeMVar(x)))  #129 (line in Coconut source)
        await takeMVar(started)  #130 (line in Coconut source)
        result = await try_(takeMVar(y))  #131 (line in Coconut source)
        await putMVar(x, 1) if (isinstance)(result, Left) else IO.__pure__(())  #132 (line in Coconut source)
        await waitThread(tid)  #133 (line in Coconut source)
        return IO.__pure__(result)  #134 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lock_both, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #122 (line in Coconut source)


    result = unIO(lock_both())  #136 (line in Coconut source)
# whichever thread notices first gets the exception; if it's the other one, y stays taken
    assert (isinstance)(result, Left) and (isinstance)(result.x, BlockedIndefinitelyOnMVar)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deadlock_between_threads)  #119 (line in Coconut source)


def test_threads_that_can_be_woken_wait() -> None:  #141 (line in Coconut source)
    @do  #142 (line in Coconut source)
    async def wait_for_sleeper() -> IO[int]:  #143 (line in Coconut source)
        mvar: MVar[int] = await newEmptyMVar  #144 (line in Coconut source)
        await forkIO((seqM)(threadDelay(400000), putMVar(mvar, 5)))  #145 (line in Coconut source)
        return takeMVar(mvar)  #146 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait_for_sleeper, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #142 (line in Coconut source)


    assert unIO(wait_for_sleeper()) == 5  #148 (line in Coconut source)

# a thread that catches its exception can still wake others, even if everyone is waiting
    @do  #151 (line in Coconut source)
    async def wake_from_handler() -> IO[int]:  #152 (line in Coconut source)
        mvar: MVar[int] = await newEmptyMVar  #153 (line in Coconut source)
        never: MVar[int] = await newEmptyMVar  #154 (line in Coconut source)
        tid = await forkIO(finally_(takeMVar(never), putMVar(mvar, 7)))  #155 (line in Coconut source)
        await threadDelay(20000)  #156 (line in Coconut source)
        await killThread(tid)  #157 (line in Coconut source)
        return takeMVar(mvar)  #158 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(wake_from_handler, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #151 (line in Coconut source)


    assert [unIO(wake_from_handler()) for _ in range(10)] == [7,] * 10  #160 (line in Coconut source)
# a timeout's timer thread can end any wait
    forever: MVar[int] = unIO(newEmptyMVar)  #162 (line in Coconut source)
    assert unIO(timeout(300000, takeMVar(forever))) == nothing  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_threads_that_can_be_woken_wait)  #141 (line in Coconut source)


def test_blocked_indefinitely_on_STM() -> None:  #166 (line in Coconut source)
    assert alone()  #167 (line in Coconut source)
    tvar = unIO(newTVarIO(0))  #168 (line in Coconut source)
    wait_for = (lambda n: atomically((bind)(readTVar(tvar), (lambda x: check(x >= n)))))  #169 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(wait_for(1)))), BlockedIndefinitelyOnSTM)  #170 (line in Coconut source)
    woken = (seqM)(forkIO((seqM)(threadDelay(300000), atomically(writeTVar(tvar, 1)))), wait_for(1))  #171 (line in Coconut source)
    unIO(woken)  #172 (line in Coconut source)
    nested = (bind)(readTVar(tvar), (lambda _: (pure)(unsafePerformIO(atomically(readTVar(tvar))))))  #173 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(atomically(nested)))), NestedAtomically)  #174 (line in Coconut source)
# and the transaction that was in the way is over
    assert unIO(atomically(readTVar(tvar))) == 1  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocked_indefinitely_on_STM)  #166 (line in Coconut source)


def test_allowInterrupt() -> None:  #179 (line in Coconut source)
    @do  #180 (line in Coconut source)
    async def interrupted() -> IO[T.Any]:  #181 (line in Coconut source)
        me = await myThreadId  #182 (line in Coconut source)
        thrown: MVar[Unit] = await newEmptyMVar  #183 (line in Coconut source)
        await forkIO((seqM)(throwTo(me, ThreadKilled()), putMVar(thrown, ())))  #184 (line in Coconut source)
# (waiting for the MVar here could be interrupted)
        await IO(lambda: threading.Event().wait(0.2))  #186 (line in Coconut source)
        before = await IO(lambda: "still here")  #187 (line in Coconut source)
        result = await try_(allowInterrupt, ThreadKilled)  #188 (line in Coconut source)
        return IO.__pure__((before, (isinstance)(result, Left)))  #189 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interrupted, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #180 (line in Coconut source)


    assert unIO(mask_(interrupted())) == ("still here", True)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_allowInterrupt)  #179 (line in Coconut source)


def test_exception_context() -> None:  #194 (line in Coconut source)
    failing = (bind)(IO(lambda: ValueError("bad")), throwIO)  #195 (line in Coconut source)
    annotated = annotateIO(ErrorAnnotation("outer"), annotateIO(3, annotateIO("inner", failing)))  #196 (line in Coconut source)
    result = unIO(tryWithContext(annotated))  #197 (line in Coconut source)
    _coconut_match_to_1 = result  #198 (line in Coconut source)
    _coconut_match_check_2 = False  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #198 (line in Coconut source)
        e = _coconut_sentinel  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Left):  #198 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #198 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_1[0]  #198 (line in Coconut source)
            _coconut_match_check_2 = True  #198 (line in Coconut source)
    if _coconut_match_check_2:  #198 (line in Coconut source)
        e = _coconut_match_set_name_e  #198 (line in Coconut source)
    if _coconut_match_check_2:  #198 (line in Coconut source)
        assert e.context == ExceptionContext((ErrorAnnotation("outer"), 3, "inner"))  #199 (line in Coconut source)
        assert displayExceptionContext(e.context) == "outer\n3\ninner"  #200 (line in Coconut source)
        assert getExceptionAnnotations(ErrorAnnotation, e.context) == [ErrorAnnotation("outer"),]  #201 (line in Coconut source)
        assert e.exception.__notes__ == ["inner", "3", "outer"]  #202 (line in Coconut source)
# throwing it again keeps the context
        again = unIO(tryWithContext(annotateIO("again", rethrowIO(e))))  #204 (line in Coconut source)
        assert again.x.context == addExceptionAnnotation("again", e.context)  # type: ignore  #205 (line in Coconut source)
    else:  #206 (line in Coconut source)
        assert False  #207 (line in Coconut source)
    assert unIO(tryWithContext(annotateIO("unused", IO.__pure__(1)))) == Right(1)  #208 (line in Coconut source)
    assert mappend(mempty, emptyExceptionContext) == emptyExceptionContext  #209 (line in Coconut source)
    noted = ValueError()  #210 (line in Coconut source)
    noted.__notes__ = ["from Python",]  # type: ignore  # NOQA (as add_note does)  #211 (line in Coconut source)
    assert someExceptionContext(noted) == ExceptionContext(("from Python",))  #212 (line in Coconut source)
    handled = catchNoPropagate(annotated, lambda e: IO.__pure__(len(e.context.annotations)))  #213 (line in Coconut source)
    assert unIO(handled) == 3  #214 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(catchNoPropagate(annotated, lambda e: IO.__pure__(0), KeyError)))), ValueError)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exception_context)  #194 (line in Coconut source)


def test_Chan() -> None:  #218 (line in Coconut source)
    @do  #219 (line in Coconut source)
    async def broadcast() -> IO[T.List[T.Any]]:  #220 (line in Coconut source)
        chan = await newChan  #221 (line in Coconut source)
        await writeChan(chan, 1)  #222 (line in Coconut source)
        copy = await dupChan(chan)  #223 (line in Coconut source)
        await writeList2Chan(chan, [2, 3])  #224 (line in Coconut source)
        await writeChan(copy, 4)  #225 (line in Coconut source)
        ours = await getChanContents(chan)  #226 (line in Coconut source)
        theirs = await getChanContents(copy)  #227 (line in Coconut source)
        return IO.__pure__([list(_coconut_iter_getitem(ours, _coconut.slice(None, 4))), list(_coconut_iter_getitem(theirs, _coconut.slice(None, 3)))])  #228 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(broadcast, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #219 (line in Coconut source)


    assert unIO(broadcast()) == [[1, 2, 3, 4], [2, 3, 4]]  #230 (line in Coconut source)

# a thread that's killed while it reads doesn't lose anything
    @do  #233 (line in Coconut source)
    async def killed_reader() -> IO[int]:  #234 (line in Coconut source)
        chan = await newChan  #235 (line in Coconut source)
        tid = await forkIO(readChan(chan))  #236 (line in Coconut source)
        await threadDelay(20000)  #237 (line in Coconut source)
        await killThread(tid)  #238 (line in Coconut source)
        await waitThread(tid)  #239 (line in Coconut source)
        await writeChan(chan, 6)  #240 (line in Coconut source)
        return readChan(chan)  #241 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(killed_reader, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #233 (line in Coconut source)


    assert unIO(killed_reader()) == 6  #243 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Chan)  #218 (line in Coconut source)
