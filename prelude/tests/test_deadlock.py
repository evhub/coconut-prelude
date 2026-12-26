#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7591b7b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_deadlock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the exceptions of Control.Exception, exception contexts, deadlock detection, and Chan."""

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



import signal  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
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
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #24 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnSTM  #24 (line in Coconut source)
from prelude.Control.Exception import NestedAtomically  #24 (line in Coconut source)
from prelude.Control.Exception import PatternMatchFail  #24 (line in Coconut source)
from prelude.Control.Exception import RecSelError  #24 (line in Coconut source)
from prelude.Control.Exception import RecConError  #24 (line in Coconut source)
from prelude.Control.Exception import SomeException  #24 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #24 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #24 (line in Coconut source)
from prelude.Control.Exception import allowInterrupt  #24 (line in Coconut source)
from prelude.Control.Exception import catch  #24 (line in Coconut source)
from prelude.Control.Exception import finally_  #24 (line in Coconut source)
from prelude.Control.Exception import fromException  #24 (line in Coconut source)
from prelude.Control.Exception import mapException  #24 (line in Coconut source)
from prelude.Control.Exception import mask_  #24 (line in Coconut source)
from prelude.Control.Exception import throwIO  #24 (line in Coconut source)
from prelude.Control.Exception import toException  #24 (line in Coconut source)
from prelude.Control.Exception import try_  #24 (line in Coconut source)
from prelude.Control.Exception.Context import ErrorAnnotation  #44 (line in Coconut source)
from prelude.Control.Exception.Context import ExceptionContext  #44 (line in Coconut source)
from prelude.Control.Exception.Context import addExceptionAnnotation  #44 (line in Coconut source)
from prelude.Control.Exception.Context import annotateIO  #44 (line in Coconut source)
from prelude.Control.Exception.Context import catchNoPropagate  #44 (line in Coconut source)
from prelude.Control.Exception.Context import displayExceptionContext  #44 (line in Coconut source)
from prelude.Control.Exception.Context import emptyExceptionContext  #44 (line in Coconut source)
from prelude.Control.Exception.Context import getExceptionAnnotations  #44 (line in Coconut source)
from prelude.Control.Exception.Context import rethrowIO  #44 (line in Coconut source)
from prelude.Control.Exception.Context import someExceptionContext  #44 (line in Coconut source)
from prelude.Control.Exception.Context import tryWithContext  #44 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #57 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #57 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #57 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #57 (line in Coconut source)
from prelude.Control.Concurrent import throwTo  #57 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #57 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #65 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #65 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #65 (line in Coconut source)
from prelude.Control.Concurrent.Chan import dupChan  #65 (line in Coconut source)
from prelude.Control.Concurrent.Chan import getChanContents  #65 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeList2Chan  #65 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #73 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #73 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #73 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #73 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #73 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #73 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #81 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #81 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #81 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #81 (line in Coconut source)
from prelude.Control.Concurrent.STM import check  #81 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #88 (line in Coconut source)
from prelude.System.Timeout import timeout  #89 (line in Coconut source)
from prelude.tests.helpers import raised  #90 (line in Coconut source)


@pytest.fixture(autouse=True)  #93 (line in Coconut source)
def without_signal_handlers():  #94 (line in Coconut source)
    """
    Puts the default signal handlers back for each test, since deadlocks
    aren't detected if there are others (some of pytest's plugins add some),
    which could wake a thread.
    """  #99 (line in Coconut source)
    handlers = [(sig, signal.getsignal(sig)) for sig in signal.valid_signals()]  #100 (line in Coconut source)
    changed = [  #101 (line in Coconut source)
        (sig, f)  #102 (line in Coconut source)
        for sig, f in handlers  #103 (line in Coconut source)
        if callable(f) and f is not signal.default_int_handler]  #104 (line in Coconut source)
    consume((signal.signal(sig, signal.SIG_DFL) for sig, _ in changed))  #106 (line in Coconut source)
    yield  #107 (line in Coconut source)
    consume((signal.signal(sig, f) for sig, f in changed))  #108 (line in Coconut source)



def alone() -> bool:  #111 (line in Coconut source)
    """
    Whether this is the only thread, waiting for the threads that other
    tests forked to finish (since any of them could wake this one).
    """  #115 (line in Coconut source)
    others = [t for t in threading.enumerate() if t is not threading.current_thread()]  #116 (line in Coconut source)
    consume((t.join(5) for t in others))  #117 (line in Coconut source)
    return threading.active_count() == 1  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alone)  #111 (line in Coconut source)


def test_exception_types() -> None:  #121 (line in Coconut source)
    def half(x: int) -> int:  #122 (line in Coconut source)
        _coconut_case_match_to_0 = x  #123 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        if _coconut_case_match_to_0 == 2:  #124 (line in Coconut source)
            _coconut_case_match_check_0 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
            return 1  #125 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                try: assert x not in (2,)  #126 (line in Coconut source)
                finally: pass  #126 (line in Coconut source)
            _coconut_match_to_0 = x  # type: ignore  #127 (line in Coconut source)
            _coconut_match_check_0 = False  # type: ignore  #127 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_to_0, _coconut.dict) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Mapping)):  # type: ignore  #127 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_to_0.get("never", _coconut_sentinel)  # type: ignore  #127 (line in Coconut source)
                if _coconut_match_temp_0 is not _coconut_sentinel:  # type: ignore  #127 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #127 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #127 (line in Coconut source)
                return 0  #128 (line in Coconut source)
        return -1  #129 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(half, None, lambda: {"int": lambda: int})  #122 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0')  #131 (line in Coconut source)
    def only_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('def \\only_one(1)', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
        if not (_coconut_match_args[0] == 1):  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('def \\only_one(1)', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
        if _coconut_match_kwargs:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('def \\only_one(1)', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)

        return "one"  #131 (line in Coconut source)

    if TYPE_CHECKING:  #131 (line in Coconut source)
        @_coconut_match_signature(only_one)  # type: ignore  #131 (line in Coconut source)
        def only_one(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #131 (line in Coconut source)


    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: only_one(2))), PatternMatchFail)  # type: ignore  #133 (line in Coconut source)
    assert half(3) == -1  #134 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Just(1).y)), RecSelError)  # type: ignore  #135 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Just())), RecConError)  # type: ignore  #136 (line in Coconut source)
    err = ValueError("x")  #137 (line in Coconut source)
    assert toException(err) is err  #138 (line in Coconut source)
    assert fromException(ValueError, err) == Just(err)  #139 (line in Coconut source)
    assert fromException(KeyError, err) == nothing  #140 (line in Coconut source)
    assert issubclass(ThreadKilled, SomeAsyncException) and not issubclass(  #141 (line in Coconut source)
        ThreadKilled, SomeException)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exception_types)  #121 (line in Coconut source)


def test_mapException() -> None:  #146 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _coconut_lambda_0(e: ZeroDivisionError):  #147 (line in Coconut source)
        return _coconut_tail_call_of(ValueError)("wrapped: " + str(e))  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ZeroDivisionError": lambda: ZeroDivisionError})  #147 (line in Coconut source)



    wrap = _coconut_lambda_0  #147 (line in Coconut source)
    err = raised(_coconut_implicit_lambda(lambda _=None: mapException(wrap, lambda: 1 // 0)))  #148 (line in Coconut source)
    assert (isinstance)(err, ValueError) and (isinstance)(err.__cause__, ZeroDivisionError)  #149 (line in Coconut source)
    assert mapException(wrap, lambda: 1) == 1  #150 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: mapException(wrap, lambda: {}["k"]))), KeyError)  # type: ignore  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapException)  #146 (line in Coconut source)


def test_blocked_indefinitely_on_an_MVar() -> None:  #154 (line in Coconut source)
    assert alone()  #155 (line in Coconut source)
    mvar: MVar[int] = unIO(newEmptyMVar)  #156 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(takeMVar(mvar)))), BlockedIndefinitelyOnMVar)  #157 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(readMVar(mvar)))), BlockedIndefinitelyOnMVar)  #158 (line in Coconut source)
    full = unIO(newMVar(1))  #159 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(putMVar(full, 2)))), BlockedIndefinitelyOnMVar)  #160 (line in Coconut source)
    # the exception can be handled like any other
    @_coconut_tco  #162 (line in Coconut source)
    def _coconut_lambda_1(_: BlockedIndefinitelyOnMVar):  #163 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(0)  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #162 (line in Coconut source)
        lambda: {"BlockedIndefinitelyOnMVar": lambda: BlockedIndefinitelyOnMVar})  #163 (line in Coconut source)



    recovered = catch(  #162 (line in Coconut source)
        takeMVar(mvar), _coconut_lambda_1)  #163 (line in Coconut source)
    assert unIO(recovered) == 0  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocked_indefinitely_on_an_MVar)  #154 (line in Coconut source)


def test_deadlock_between_threads() -> None:  #168 (line in Coconut source)
    assert alone()  #169 (line in Coconut source)

    @do  #171 (line in Coconut source)
    async def lock_both() -> IO[T.Any]:  #172 (line in Coconut source)
        x: MVar[int] = await newMVar(1)  #173 (line in Coconut source)
        y: MVar[int] = await newMVar(2)  #174 (line in Coconut source)
        started: MVar[Unit] = await newEmptyMVar  #175 (line in Coconut source)
        await takeMVar(x)  #176 (line in Coconut source)
        # this thread takes y and then waits for x, and the main one the other way around
        tid = await forkIO((seqM)((seqM)(takeMVar(y), putMVar(started, ())), takeMVar(x)))  #178 (line in Coconut source)
        await takeMVar(started)  #179 (line in Coconut source)
        result = await try_(takeMVar(y))  #180 (line in Coconut source)
        await putMVar(x, 1) if (isinstance)(result, Left) else IO.__pure__(())  #181 (line in Coconut source)
        await waitThread(tid)  #182 (line in Coconut source)
        return IO.__pure__(result)  #183 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lock_both, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #171 (line in Coconut source)


    result = unIO(lock_both())  #185 (line in Coconut source)
    # whichever thread notices first gets the exception; if it's the other one, y stays taken
    assert (isinstance)(result, Left) and (isinstance)(result.x, BlockedIndefinitelyOnMVar)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deadlock_between_threads)  #168 (line in Coconut source)


def test_threads_that_can_be_woken_wait() -> None:  #190 (line in Coconut source)
    @do  #191 (line in Coconut source)
    async def wait_for_sleeper() -> IO[int]:  #192 (line in Coconut source)
        mvar: MVar[int] = await newEmptyMVar  #193 (line in Coconut source)
        await forkIO((seqM)(threadDelay(400000), putMVar(mvar, 5)))  #194 (line in Coconut source)
        return takeMVar(mvar)  #195 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait_for_sleeper, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #191 (line in Coconut source)


    assert unIO(wait_for_sleeper()) == 5  #197 (line in Coconut source)

    # a thread that catches its exception can still wake others, even if everyone is waiting
    @do  #200 (line in Coconut source)
    async def wake_from_handler() -> IO[int]:  #201 (line in Coconut source)
        mvar: MVar[int] = await newEmptyMVar  #202 (line in Coconut source)
        never: MVar[int] = await newEmptyMVar  #203 (line in Coconut source)
        tid = await forkIO(finally_(takeMVar(never), putMVar(mvar, 7)))  #204 (line in Coconut source)
        await threadDelay(20000)  #205 (line in Coconut source)
        await killThread(tid)  #206 (line in Coconut source)
        return takeMVar(mvar)  #207 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(wake_from_handler, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #200 (line in Coconut source)


    assert [unIO(wake_from_handler()) for _ in range(10)] == [7,] * 10  #209 (line in Coconut source)
    # a timeout's timer thread can end any wait
    forever: MVar[int] = unIO(newEmptyMVar)  #211 (line in Coconut source)
    assert unIO(timeout(300000, takeMVar(forever))) == nothing  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_threads_that_can_be_woken_wait)  #190 (line in Coconut source)


def test_blocked_indefinitely_on_STM() -> None:  #215 (line in Coconut source)
    assert alone()  #216 (line in Coconut source)
    tvar = unIO(newTVarIO(0))  #217 (line in Coconut source)
    wait_for = (lambda n: atomically((bind)(readTVar(tvar), (lambda x: check(x >= n)))))  #218 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(wait_for(1)))), BlockedIndefinitelyOnSTM)  #219 (line in Coconut source)
    woken = (  #220 (line in Coconut source)
        (seqM)(  #222 (line in Coconut source)
        forkIO((seqM)(threadDelay(300000), atomically(writeTVar(tvar, 1)))),  #221 (line in Coconut source)
        wait_for(1)))  #222 (line in Coconut source)
    unIO(woken)  #224 (line in Coconut source)
    nested = (bind)(readTVar(tvar),  #225 (line in Coconut source)
        (lambda _: (pure)(unsafePerformIO(atomically(readTVar(tvar))))))  #226 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(atomically(nested)))), NestedAtomically)  #228 (line in Coconut source)
    # and the transaction that was in the way is over
    assert unIO(atomically(readTVar(tvar))) == 1  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocked_indefinitely_on_STM)  #215 (line in Coconut source)


def test_allowInterrupt() -> None:  #233 (line in Coconut source)
    @do  #234 (line in Coconut source)
    async def interrupted() -> IO[T.Any]:  #235 (line in Coconut source)
        me = await myThreadId  #236 (line in Coconut source)
        thrown: MVar[Unit] = await newEmptyMVar  #237 (line in Coconut source)
        await forkIO((seqM)(throwTo(me, ThreadKilled()), putMVar(thrown, ())))  #238 (line in Coconut source)
        # (waiting for the MVar here could be interrupted)
        await IO(lambda: threading.Event().wait(0.2))  #240 (line in Coconut source)
        before = await IO(lambda: "still here")  #241 (line in Coconut source)
        result = await try_(allowInterrupt, ThreadKilled)  #242 (line in Coconut source)
        return IO.__pure__((before, (isinstance)(result, Left)))  #243 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interrupted, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #234 (line in Coconut source)


    assert unIO(mask_(interrupted())) == ("still here", True)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_allowInterrupt)  #233 (line in Coconut source)


def test_exception_context() -> None:  #248 (line in Coconut source)
    failing = (bind)(IO(lambda: ValueError("bad")), throwIO)  #249 (line in Coconut source)
    annotated = annotateIO(  #250 (line in Coconut source)
        ErrorAnnotation("outer"), annotateIO(3, annotateIO("inner", failing)))  #251 (line in Coconut source)
    result = unIO(tryWithContext(annotated))  #253 (line in Coconut source)
    _coconut_match_to_1 = result  #254 (line in Coconut source)
    _coconut_match_check_1 = False  #254 (line in Coconut source)
    if TYPE_CHECKING:  #254 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #254 (line in Coconut source)
        e = _coconut_sentinel  #254 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Left):  #254 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #254 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_1[0]  #254 (line in Coconut source)
            _coconut_match_check_1 = True  #254 (line in Coconut source)
    if _coconut_match_check_1:  #254 (line in Coconut source)
        e = _coconut_match_set_name_e  #254 (line in Coconut source)
    if _coconut_match_check_1:  #254 (line in Coconut source)
        assert e.context == ExceptionContext((ErrorAnnotation("outer"), 3, "inner"))  #255 (line in Coconut source)
        assert displayExceptionContext(e.context) == "outer\n3\ninner"  #256 (line in Coconut source)
        assert getExceptionAnnotations(ErrorAnnotation, e.context) == [  #257 (line in Coconut source)
            ErrorAnnotation("outer"),]  #258 (line in Coconut source)
        assert e.exception.__notes__ == ["inner", "3", "outer"]  #260 (line in Coconut source)
        # throwing it again keeps the context
        again = unIO(tryWithContext(annotateIO("again", rethrowIO(e))))  #262 (line in Coconut source)
        assert again.x.context == addExceptionAnnotation("again", e.context)  # type: ignore  #263 (line in Coconut source)
    else:  #264 (line in Coconut source)
        assert False  #265 (line in Coconut source)
    assert unIO(tryWithContext(annotateIO("unused", IO.__pure__(1)))) == Right(1)  #266 (line in Coconut source)
    assert mappend(mempty, emptyExceptionContext) == emptyExceptionContext  #267 (line in Coconut source)
    noted = ValueError()  #268 (line in Coconut source)
    noted.__notes__ = ["from Python",]  # type: ignore  # NOQA (as add_note does)  #269 (line in Coconut source)
    assert someExceptionContext(noted) == ExceptionContext(("from Python",))  #270 (line in Coconut source)
    handled = catchNoPropagate(annotated, lambda e: IO.__pure__(len(e.context.annotations)))  #271 (line in Coconut source)
    assert unIO(handled) == 3  #272 (line in Coconut source)
    assert (  #273 (line in Coconut source)
        (isinstance)(  #275 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: unIO(catchNoPropagate(annotated, lambda e: IO.__pure__(0), KeyError)))),  #274 (line in Coconut source)
        ValueError))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exception_context)  #248 (line in Coconut source)


def test_Chan() -> None:  #279 (line in Coconut source)
    @do  #280 (line in Coconut source)
    async def broadcast() -> IO[T.List[T.Any]]:  #281 (line in Coconut source)
        chan = await newChan  #282 (line in Coconut source)
        await writeChan(chan, 1)  #283 (line in Coconut source)
        copy = await dupChan(chan)  #284 (line in Coconut source)
        await writeList2Chan(chan, [2, 3])  #285 (line in Coconut source)
        await writeChan(copy, 4)  #286 (line in Coconut source)
        ours = await getChanContents(chan)  #287 (line in Coconut source)
        theirs = await getChanContents(copy)  #288 (line in Coconut source)
        return IO.__pure__([list(_coconut_iter_getitem(ours, _coconut.slice(None, 4))), list(_coconut_iter_getitem(theirs, _coconut.slice(None, 3)))])  #289 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(broadcast, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #280 (line in Coconut source)


    assert unIO(broadcast()) == [[1, 2, 3, 4], [2, 3, 4]]  #291 (line in Coconut source)

    # a thread that's killed while it reads doesn't lose anything
    @do  #294 (line in Coconut source)
    async def killed_reader() -> IO[int]:  #295 (line in Coconut source)
        chan = await newChan  #296 (line in Coconut source)
        tid = await forkIO(readChan(chan))  #297 (line in Coconut source)
        await threadDelay(20000)  #298 (line in Coconut source)
        await killThread(tid)  #299 (line in Coconut source)
        await waitThread(tid)  #300 (line in Coconut source)
        await writeChan(chan, 6)  #301 (line in Coconut source)
        return readChan(chan)  #302 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(killed_reader, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #294 (line in Coconut source)


    assert unIO(killed_reader()) == 6  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Chan)  #279 (line in Coconut source)
