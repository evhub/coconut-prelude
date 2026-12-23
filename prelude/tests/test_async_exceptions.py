#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f32b60f

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/tests/test_async_exceptions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for asynchronous exceptions: throwTo, killThread, mask, and the bracket family under them."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import time  #3 (line in Coconut source)
import threading  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import fmap  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #9 (line in Coconut source)
from prelude.Control.Concurrent import forkFinally  #9 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #9 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #9 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #9 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #9 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #18 (line in Coconut source)
from prelude.System.Timeout import timeout  #19 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #20 (line in Coconut source)
from prelude.Control.Exception import AsyncException  #20 (line in Coconut source)
from prelude.Control.Exception import Handler  #20 (line in Coconut source)
from prelude.Control.Exception import catches  #20 (line in Coconut source)
from prelude.Control.Exception import catch  #20 (line in Coconut source)
from prelude.Control.Exception import try_  #20 (line in Coconut source)
from prelude.Control.Exception import throwTo  #20 (line in Coconut source)
from prelude.Control.Exception import displayException  #20 (line in Coconut source)
from prelude.Control.Exception import mask  #20 (line in Coconut source)
from prelude.Control.Exception import mask_  #20 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #20 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  #20 (line in Coconut source)
from prelude.Control.Exception import interruptible  #20 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #20 (line in Coconut source)
from prelude.Control.Exception import MaskedInterruptible  #20 (line in Coconut source)
from prelude.Control.Exception import MaskedUninterruptible  #20 (line in Coconut source)
from prelude.Control.Exception import bracket  #20 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #20 (line in Coconut source)
from prelude.Control.Exception import finally_  #20 (line in Coconut source)
from prelude.Control.Exception import throwIO  #20 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _record(log: T.List[T.Any], x: T.Any) -> IO:  #44 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: log.append(x) or ())  # NOQA (test log)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #44 (line in Coconut source)


def test_killThread_interrupts_threadDelay() -> None:  #48 (line in Coconut source)
    done = unIO(newEmptyMVar)  #49 (line in Coconut source)
    tid = unIO(forkFinally(threadDelay(10**7), _coconut_partial(putMVar, done)))  #50 (line in Coconut source)
    time.sleep(0.05)  #51 (line in Coconut source)
    start = time.monotonic()  #52 (line in Coconut source)
    unIO(killThread(tid))  #53 (line in Coconut source)
    result = unIO(takeMVar(done))  #54 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ThreadKilled)  #55 (line in Coconut source)
    assert time.monotonic() - start < 1  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_killThread_interrupts_threadDelay)  #48 (line in Coconut source)


def test_forkFinally_result() -> None:  #59 (line in Coconut source)
    done = unIO(newEmptyMVar)  #60 (line in Coconut source)
    unIO(forkFinally(IO(lambda: 42), _coconut_partial(putMVar, done)))  #61 (line in Coconut source)
    assert unIO(takeMVar(done)) == Right(42)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forkFinally_result)  #59 (line in Coconut source)


def test_mask_defers_until_restore() -> None:  #65 (line in Coconut source)
    log: T.List[T.Any] = []  #66 (line in Coconut source)
    started = unIO(newEmptyMVar)  #67 (line in Coconut source)
    done = unIO(newEmptyMVar)  #68 (line in Coconut source)
    body = lambda restore: (  #69 (line in Coconut source)
        (seqM)(  #74 (line in Coconut source)
        (seqM)(  #73 (line in Coconut source)
        (seqM)(  #72 (line in Coconut source)
        (seqM)(  #71 (line in Coconut source)
        putMVar(started, ()),  #70 (line in Coconut source)
        _busy(0.2)),  #71 (line in Coconut source)
        _record(log, "masked part finished")),  #72 (line in Coconut source)
        restore(threadDelay(10**7))),  #73 (line in Coconut source)
        _record(log, "not reached")))  #74 (line in Coconut source)
    tid = unIO(forkFinally(mask(body), _coconut_partial(putMVar, done)))  #76 (line in Coconut source)
    unIO(takeMVar(started))  #77 (line in Coconut source)
    unIO(killThread(tid))  #78 (line in Coconut source)
    result = unIO(takeMVar(done))  #79 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ThreadKilled)  #80 (line in Coconut source)
    assert log == ["masked part finished",]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mask_defers_until_restore)  #65 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _busy(seconds: float) -> IO:  #84 (line in Coconut source)
    """Work that isn't an interruptible operation (an ordinary Python call)."""  #85 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: time.sleep(seconds) or ())  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_busy)  #84 (line in Coconut source)


def _killed_while(masking: _coconut.typing.Callable[[IO], IO], blocking: IO) -> T.List[T.Any]:  #89 (line in Coconut source)
    """Kills a thread blocked in blocking (inside masking), and returns what it logged."""  #90 (line in Coconut source)
    log: T.List[T.Any] = []  #91 (line in Coconut source)
    started = unIO(newEmptyMVar)  #92 (line in Coconut source)
    done = unIO(newEmptyMVar)  #93 (line in Coconut source)
    tid = unIO(  #94 (line in Coconut source)
        forkFinally(masking((seqM)((seqM)(putMVar(started, ()), blocking), _record(log, "unblocked"))), _coconut_partial(putMVar, done)))  #95 (line in Coconut source)
    unIO(takeMVar(started))  #97 (line in Coconut source)
    unIO(killThread(tid))  #98 (line in Coconut source)
    unIO(takeMVar(done))  #99 (line in Coconut source)
    return log  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_killed_while)  #89 (line in Coconut source)


def test_blocking_operations_are_interruptible() -> None:  #103 (line in Coconut source)
# as in GHC, a blocked threadDelay, takeMVar, or atomically gets an
# exception thrown to its thread even inside mask, but not inside
# uninterruptibleMask
    from prelude.Control.Concurrent.STM import atomically  #107 (line in Coconut source)
    from prelude.Control.Concurrent.STM import retry  #107 (line in Coconut source)
    assert _killed_while(mask_, threadDelay(10**7)) == []  #108 (line in Coconut source)
    assert _killed_while(mask_, (bind)(newEmptyMVar, takeMVar)) == []  #109 (line in Coconut source)
    assert _killed_while(mask_, atomically(retry)) == []  #110 (line in Coconut source)
    assert _killed_while(uninterruptibleMask_, threadDelay(300000)) == ["unblocked",]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocking_operations_are_interruptible)  #103 (line in Coconut source)


def test_bracket_releases_when_killed() -> None:  #114 (line in Coconut source)
    released: T.List[T.Any] = []  #115 (line in Coconut source)
    started = unIO(newEmptyMVar)  #116 (line in Coconut source)
    done = unIO(newEmptyMVar)  #117 (line in Coconut source)
    action = bracket(  #118 (line in Coconut source)
        IO(lambda: "resource"),  #119 (line in Coconut source)
        _coconut_partial(_record, released),  #120 (line in Coconut source)
        lambda _: (seqM)(putMVar(started, ()), threadDelay(10**7)))  #121 (line in Coconut source)
    tid = unIO(forkFinally(action, _coconut_partial(putMVar, done)))  #123 (line in Coconut source)
    unIO(takeMVar(started))  #124 (line in Coconut source)
    unIO(killThread(tid))  #125 (line in Coconut source)
    assert (isinstance)(unIO(takeMVar(done)), Left)  #126 (line in Coconut source)
    assert released == ["resource",]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_releases_when_killed)  #114 (line in Coconut source)


def test_bracket_family_without_exceptions() -> None:  #130 (line in Coconut source)
    log: T.List[T.Any] = []  #131 (line in Coconut source)
    assert unIO(bracket(IO(lambda: 1), _coconut_partial(_record, log), lambda x: IO(lambda: x + 1))) == 2  #132 (line in Coconut source)
    assert unIO(bracketOnError(IO(lambda: 1), _coconut_partial(_record, log), lambda x: IO(lambda: x + 1))) == 2  #133 (line in Coconut source)
    assert unIO(finally_(IO(lambda: 3), _record(log, "finally"))) == 3  #134 (line in Coconut source)
    assert log == [1, "finally"]  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_family_without_exceptions)  #130 (line in Coconut source)


def test_masking_state() -> None:  #138 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #139 (line in Coconut source)
    assert unIO(mask_(getMaskingState)) == MaskedInterruptible()  #140 (line in Coconut source)
    assert unIO(uninterruptibleMask_(getMaskingState)) == MaskedUninterruptible()  #141 (line in Coconut source)
    assert unIO(mask(lambda restore: restore(getMaskingState))) == Unmasked()  #142 (line in Coconut source)
    assert unIO(mask_(interruptible(getMaskingState))) == Unmasked()  #143 (line in Coconut source)
    assert unIO(uninterruptibleMask_(mask_(getMaskingState))) == MaskedUninterruptible()  #144 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking_state)  #138 (line in Coconut source)


def test_forked_thread_inherits_mask() -> None:  #148 (line in Coconut source)
    done = unIO(newEmptyMVar)  #149 (line in Coconut source)
    unIO(mask_(forkIO((bind)(getMaskingState, _coconut_partial(putMVar, done)))))  #150 (line in Coconut source)
    assert unIO(takeMVar(done)) == MaskedInterruptible()  #151 (line in Coconut source)
    unmasked = unIO(newEmptyMVar)  #152 (line in Coconut source)
    unIO(mask_(forkIOWithUnmask(lambda unmask: (bind)(unmask(getMaskingState), _coconut_partial(putMVar, unmasked)))))  #153 (line in Coconut source)
    assert unIO(takeMVar(unmasked)) == Unmasked()  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forked_thread_inherits_mask)  #148 (line in Coconut source)


def test_throwTo_a_finishing_thread_is_dropped() -> None:  #157 (line in Coconut source)
# an exception thrown to a masked thread that finishes without unmasking
#  never arrives (as in GHC), rather than escaping the thread at its end
    escaped: T.List[T.Any] = []  #160 (line in Coconut source)
    started, release = threading.Event(), threading.Event()  #161 (line in Coconut source)
    old_hook = threading.excepthook  #162 (line in Coconut source)
    threading.excepthook = escaped.append  # NOQA (capturing uncaught thread exceptions)  #163 (line in Coconut source)
    try:  #164 (line in Coconut source)
        tid = unIO(mask_(forkIO(IO(lambda: started.set() or release.wait() and ()))))  #165 (line in Coconut source)
        started.wait()  #166 (line in Coconut source)
        unIO(throwTo(tid, ValueError("too late")))  #167 (line in Coconut source)
        release.set()  #168 (line in Coconut source)
        unIO(waitThread(tid))  #169 (line in Coconut source)
        unIO(throwTo(tid, ValueError("after it finished")))  #170 (line in Coconut source)
    finally:  #171 (line in Coconut source)
        threading.excepthook = old_hook  # NOQA (restoring the hook)  #172 (line in Coconut source)
    assert escaped == []  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwTo_a_finishing_thread_is_dropped)  #157 (line in Coconut source)


def test_throwTo_self_and_catching_BaseExceptions() -> None:  #176 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _coconut_lambda_0(e: ThreadKilled):  #177 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "caught")  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ThreadKilled": lambda: ThreadKilled})  #177 (line in Coconut source)



    caught = unIO(catch((bind)(myThreadId, _coconut_complex_partial(throwTo, {1: ThreadKilled()}, 2, ())), _coconut_lambda_0))  #177 (line in Coconut source)
    assert caught == "caught", _coconut_assert_msg('caught == "caught"', 'caught', caught)  #178 (line in Coconut source)
    result = unIO(try_(throwIO(KeyboardInterrupt()), KeyboardInterrupt))  #179 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, KeyboardInterrupt)  #180 (line in Coconut source)
    assert (isinstance)(ThreadKilled(), AsyncException) and not ((isinstance)(ThreadKilled(), Exception))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwTo_self_and_catching_BaseExceptions)  #176 (line in Coconut source)


def test_catches_and_displayException() -> None:  #184 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _coconut_lambda_1(e: KeyError):  #186 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "key")  #186 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #185 (line in Coconut source)
        lambda: {"KeyError": lambda: KeyError})  #186 (line in Coconut source)



    @_coconut_tco  #189 (line in Coconut source)
    def _coconut_lambda_2(e: ArithmeticError):  #189 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "arith")  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #185 (line in Coconut source)
        lambda: {"ArithmeticError": lambda: ArithmeticError})  #187 (line in Coconut source)



    handlers = [  #185 (line in Coconut source)
        Handler(_coconut_lambda_1),  #186 (line in Coconut source)
        Handler(_coconut_lambda_2)]  #187 (line in Coconut source)
    assert unIO(catches(IO(lambda: 1 // 0), handlers)) == "arith"  #189 (line in Coconut source)
    assert unIO(catches(IO(lambda: {}[0]), handlers)) == "key"  #190 (line in Coconut source)
    assert unIO(catches(IO(lambda: 5), handlers)) == 5  #191 (line in Coconut source)
    assert (isinstance)(unIO(try_(catches(IO(lambda: int("x")), handlers))), Left)  #192 (line in Coconut source)
    assert displayException(ValueError("bad value")) == "bad value"  #193 (line in Coconut source)
    assert displayException(ThreadKilled()) == "thread killed"  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catches_and_displayException)  #184 (line in Coconut source)


def test_timeout_stops_the_action() -> None:  #197 (line in Coconut source)
    log: T.List[T.Any] = []  #198 (line in Coconut source)
    start = time.monotonic()  #199 (line in Coconut source)
    assert unIO(timeout(50000, (seqM)(threadDelay(10**7), _record(log, "not reached")))) == nothing  #200 (line in Coconut source)
    assert time.monotonic() - start < 1 and log == []  #201 (line in Coconut source)
    assert unIO(timeout(10**6, IO(lambda: 5))) == Just(5)  #202 (line in Coconut source)
    assert unIO(timeout(-1, IO(lambda: 6))) == Just(6)  #203 (line in Coconut source)
    assert unIO(timeout(0, IO(lambda: 7))) == nothing  #204 (line in Coconut source)
    assert unIO(timeout(10**6, timeout(50000, threadDelay(10**6)))) == Just(nothing)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout_stops_the_action)  #197 (line in Coconut source)


def test_async_wait_poll_cancel() -> None:  #208 (line in Coconut source)
    from prelude.Control.Concurrent.Async import async_  #209 (line in Coconut source)
    from prelude.Control.Concurrent.Async import wait  #209 (line in Coconut source)
    from prelude.Control.Concurrent.Async import waitCatch  #209 (line in Coconut source)
    from prelude.Control.Concurrent.Async import poll  #209 (line in Coconut source)
    from prelude.Control.Concurrent.Async import cancel  #209 (line in Coconut source)
    from prelude.Control.Concurrent.Async import AsyncCancelled  #209 (line in Coconut source)
    a = unIO(async_((seqM)(threadDelay(100000), IO(lambda: 42))))  #210 (line in Coconut source)
    assert unIO(poll(a)) == nothing  #211 (line in Coconut source)
    assert unIO(wait(a)) == 42  #212 (line in Coconut source)
    assert unIO(poll(a)) == Just(Right(42))  #213 (line in Coconut source)
    assert unIO(wait(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), a))) == 43  #214 (line in Coconut source)
    failed = unIO(waitCatch(unIO(async_(IO(lambda: 1 // 0)))))  #215 (line in Coconut source)
    assert (isinstance)(failed, Left) and (isinstance)(failed.x, ZeroDivisionError)  #216 (line in Coconut source)
    c = unIO(async_(threadDelay(10**7)))  #217 (line in Coconut source)
    unIO(cancel(c))  #218 (line in Coconut source)
    assert unIO(waitCatch(c)) == Left(AsyncCancelled())  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_async_wait_poll_cancel)  #208 (line in Coconut source)


def test_race_and_concurrently_cancel() -> None:  #222 (line in Coconut source)
    from prelude.Control.Concurrent.Async import race  #223 (line in Coconut source)
    from prelude.Control.Concurrent.Async import concurrently  #223 (line in Coconut source)
    from prelude.Control.Concurrent.Async import withAsync  #223 (line in Coconut source)
    from prelude.Control.Concurrent.Async import wait  #223 (line in Coconut source)
    from prelude.Control.Concurrent.Async import waitAny  #223 (line in Coconut source)
    from prelude.Control.Concurrent.Async import async_  #223 (line in Coconut source)
    log: T.List[T.Any] = []  #224 (line in Coconut source)
    slow = (seqM)(threadDelay(10**7), _record(log, "loser finished"))  #225 (line in Coconut source)
    assert unIO(race(slow, (seqM)(threadDelay(20000), IO(lambda: "fast")))) == Right("fast")  #226 (line in Coconut source)
    start = time.monotonic()  #227 (line in Coconut source)
    assert (isinstance)(unIO(try_(concurrently(IO(lambda: 1 // 0), slow))), Left)  #228 (line in Coconut source)
    assert time.monotonic() - start < 1  #229 (line in Coconut source)
    time.sleep(0.05)  #230 (line in Coconut source)
    assert log == []  #231 (line in Coconut source)
    assert unIO(concurrently(IO(lambda: 1), IO(lambda: 2))) == (1, 2)  #232 (line in Coconut source)
    assert unIO(withAsync(IO(lambda: 3), wait)) == 3  #233 (line in Coconut source)
    assert (  #234 (line in Coconut source)
        unIO(waitAny([unIO(async_((seqM)(threadDelay(10**6), pure("last")))), unIO(async_(IO(lambda: "first")))]))[1]  #235 (line in Coconut source)
        == "first")  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_race_and_concurrently_cancel)  #222 (line in Coconut source)


def test_mvar_additions() -> None:  #240 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import newMVar  #241 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import swapMVar  #241 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import withMVar  #241 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import modifyMVar  #241 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import modifyMVar_  #241 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import tryReadMVar  #241 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import isEmptyMVar  #241 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import readMVar  #241 (line in Coconut source)
    m = unIO(newMVar(1))  #251 (line in Coconut source)
    assert unIO(swapMVar(m, 2)) == 1  #252 (line in Coconut source)
    assert unIO(withMVar(m, lambda x: IO(lambda: x * 10))) == 20  #253 (line in Coconut source)
    assert unIO(modifyMVar(m, lambda x: IO(lambda: (x + 1, "result")))) == "result"  #254 (line in Coconut source)
    assert unIO(tryReadMVar(m)) == Just(3)  #255 (line in Coconut source)
    assert (isinstance)(unIO(try_(modifyMVar_(m, lambda _: IO(lambda: 1 // 0)))), Left)  #256 (line in Coconut source)
    assert unIO(readMVar(m)) == 3  # restored after the exception  #257 (line in Coconut source)
    assert not unIO(isEmptyMVar(m))  #258 (line in Coconut source)
    assert unIO(isEmptyMVar(unIO(newEmptyMVar)))  #259 (line in Coconut source)
    assert unIO(tryReadMVar(unIO(newEmptyMVar))) == nothing  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mvar_additions)  #240 (line in Coconut source)


class SlowFinalizer():  #263 (line in Coconut source)
    """Something that takes a while to finalize, in Python code."""  #264 (line in Coconut source)

    def __init__(self, seconds: float) -> None:  #266 (line in Coconut source)
        self.seconds = seconds  # NOQA (initialization)  #267 (line in Coconut source)


    def __del__(self) -> None:  #269 (line in Coconut source)
        deadline = time.monotonic() + self.seconds  #270 (line in Coconut source)
        while time.monotonic() < deadline:  #271 (line in Coconut source)
            time.sleep(0.001)  #272 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #272 (line in Coconut source)

def test_exceptions_that_arrive_in_a_finalizer_are_not_lost() -> None:  #275 (line in Coconut source)
# Python ignores an exception that's raised in __del__, so the timeout has to be thrown again
    start = time.monotonic()  #277 (line in Coconut source)
    slow = (seqM)(IO(lambda: (const(()))(SlowFinalizer(0.3))), threadDelay(10**7))  #278 (line in Coconut source)
    assert unIO(timeout(50000, slow)) == nothing  #279 (line in Coconut source)
    assert time.monotonic() - start < 5  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_that_arrive_in_a_finalizer_are_not_lost)  #275 (line in Coconut source)


def test_a_timeout_never_arrives_late() -> None:  #283 (line in Coconut source)
# if the action finishes masked, after its time is up, then the exception is dropped with the timer
    busy = IO(lambda: time.sleep(0.05))  #285 (line in Coconut source)
    assert unIO(mask_((seqM)(timeout(10000, busy), IO.__pure__("done")))) == "done"  #286 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_timeout_never_arrives_late)  #283 (line in Coconut source)


def test_an_exception_never_leaves_a_thread_masked() -> None:  #290 (line in Coconut source)
# many timeouts at different points of masking and unmasking
    churn = (lambda n: IO(lambda: consume((unIO(mask_(IO.__pure__(0))) for _ in range(n)))))  #292 (line in Coconut source)
    results = [unIO(timeout(100 + 37 * i, churn(10**5))) for i in range(100)]  #293 (line in Coconut source)
    assert results == [nothing,] * 100  #294 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_exception_never_leaves_a_thread_masked)  #290 (line in Coconut source)
