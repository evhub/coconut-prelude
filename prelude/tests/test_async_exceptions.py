#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd7cd8746

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_async_exceptions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for asynchronous exceptions: throwTo, killThread, mask, and the bracket family under them."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import socket  #3 (line in Coconut source)
import threading  #4 (line in Coconut source)
import time  #5 (line in Coconut source)
import warnings  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude import Left  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import seqM  #9 (line in Coconut source)
from prelude import bind  #9 (line in Coconut source)
from prelude import fmap  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #11 (line in Coconut source)
from prelude.Control.Concurrent import forkFinally  #11 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #11 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #11 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #11 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #20 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #21 (line in Coconut source)
from prelude.System.Timeout import timeout  #22 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #23 (line in Coconut source)
from prelude.Control.Exception import allowInterrupt  #23 (line in Coconut source)
from prelude.Control.Exception import AsyncException  #23 (line in Coconut source)
from prelude.Control.Exception import Handler  #23 (line in Coconut source)
from prelude.Control.Exception import catches  #23 (line in Coconut source)
from prelude.Control.Exception import catch  #23 (line in Coconut source)
from prelude.Control.Exception import try_  #23 (line in Coconut source)
from prelude.Control.Exception import throwTo  #23 (line in Coconut source)
from prelude.Control.Exception import displayException  #23 (line in Coconut source)
from prelude.Control.Exception import mask  #23 (line in Coconut source)
from prelude.Control.Exception import mask_  #23 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #23 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  #23 (line in Coconut source)
from prelude.Control.Exception import interruptible  #23 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #23 (line in Coconut source)
from prelude.Control.Exception import MaskedInterruptible  #23 (line in Coconut source)
from prelude.Control.Exception import MaskedUninterruptible  #23 (line in Coconut source)
from prelude.Control.Exception import bracket  #23 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #23 (line in Coconut source)
from prelude.Control.Exception import finally_  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _record(log: T.List[T.Any], x: T.Any) -> IO:  #48 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: log.append(x) or ())  # NOQA (test log)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #48 (line in Coconut source)


def test_killThread_interrupts_threadDelay() -> None:  #52 (line in Coconut source)
    done = unIO(newEmptyMVar)  #53 (line in Coconut source)
    tid = unIO(forkFinally(threadDelay(10**7), _coconut_partial(putMVar, done)))  #54 (line in Coconut source)
    time.sleep(0.05)  #55 (line in Coconut source)
    start = time.monotonic()  #56 (line in Coconut source)
    unIO(killThread(tid))  #57 (line in Coconut source)
    result = unIO(takeMVar(done))  #58 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ThreadKilled)  #59 (line in Coconut source)
    assert time.monotonic() - start < 1  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_killThread_interrupts_threadDelay)  #52 (line in Coconut source)


def test_forkFinally_result() -> None:  #63 (line in Coconut source)
    done = unIO(newEmptyMVar)  #64 (line in Coconut source)
    unIO(forkFinally(IO(lambda: 42), _coconut_partial(putMVar, done)))  #65 (line in Coconut source)
    assert unIO(takeMVar(done)) == Right(42)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forkFinally_result)  #63 (line in Coconut source)


def test_mask_defers_until_restore() -> None:  #69 (line in Coconut source)
    log: T.List[T.Any] = []  #70 (line in Coconut source)
    started = unIO(newEmptyMVar)  #71 (line in Coconut source)
    done = unIO(newEmptyMVar)  #72 (line in Coconut source)
    body = lambda restore: (  #73 (line in Coconut source)
        (seqM)(  #78 (line in Coconut source)
        (seqM)(  #77 (line in Coconut source)
        (seqM)(  #76 (line in Coconut source)
        (seqM)(  #75 (line in Coconut source)
        putMVar(started, ()),  #74 (line in Coconut source)
        _busy(0.2)),  #75 (line in Coconut source)
        _record(log, "masked part finished")),  #76 (line in Coconut source)
        restore(threadDelay(10**7))),  #77 (line in Coconut source)
        _record(log, "not reached")))  #78 (line in Coconut source)
    tid = unIO(forkFinally(mask(body), _coconut_partial(putMVar, done)))  #80 (line in Coconut source)
    unIO(takeMVar(started))  #81 (line in Coconut source)
    unIO(killThread(tid))  #82 (line in Coconut source)
    result = unIO(takeMVar(done))  #83 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ThreadKilled)  #84 (line in Coconut source)
    assert log == ["masked part finished",]  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mask_defers_until_restore)  #69 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _busy(seconds: float) -> IO:  #88 (line in Coconut source)
    """Work that isn't an interruptible operation (an ordinary Python call)."""  #89 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: time.sleep(seconds) or ())  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_busy)  #88 (line in Coconut source)


def _killed_while(masking: _coconut.typing.Callable[[IO], IO], blocking: IO) -> T.List[T.Any]:  #93 (line in Coconut source)
    """Kills a thread blocked in blocking (inside masking), and returns what it logged."""  #94 (line in Coconut source)
    log: T.List[T.Any] = []  #95 (line in Coconut source)
    started = unIO(newEmptyMVar)  #96 (line in Coconut source)
    done = unIO(newEmptyMVar)  #97 (line in Coconut source)
    tid = unIO(  #98 (line in Coconut source)
        forkFinally(  #99 (line in Coconut source)
            masking(  #100 (line in Coconut source)
                (seqM)((seqM)(putMVar(started, ()), blocking), _record(log, "unblocked"))),  #101 (line in Coconut source)
            _coconut_partial(putMVar, done)))  #103 (line in Coconut source)
    unIO(takeMVar(started))  #106 (line in Coconut source)
    unIO(killThread(tid))  #107 (line in Coconut source)
    unIO(takeMVar(done))  #108 (line in Coconut source)
    return log  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_killed_while)  #93 (line in Coconut source)


def test_blocking_operations_are_interruptible() -> None:  #112 (line in Coconut source)
    # as in GHC, a blocked threadDelay, takeMVar, or atomically gets an
    # exception thrown to its thread even inside mask, but not inside
    # uninterruptibleMask
    from prelude.Control.Concurrent.STM import atomically  #116 (line in Coconut source)
    from prelude.Control.Concurrent.STM import retry  #116 (line in Coconut source)
    assert _killed_while(mask_, threadDelay(10**7)) == []  #117 (line in Coconut source)
    assert _killed_while(mask_, (bind)(newEmptyMVar, takeMVar)) == []  #118 (line in Coconut source)
    assert _killed_while(mask_, atomically(retry)) == []  #119 (line in Coconut source)
    assert _killed_while(uninterruptibleMask_, threadDelay(300000)) == ["unblocked",]  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocking_operations_are_interruptible)  #112 (line in Coconut source)


def test_bracket_releases_when_killed() -> None:  #123 (line in Coconut source)
    released: T.List[T.Any] = []  #124 (line in Coconut source)
    started = unIO(newEmptyMVar)  #125 (line in Coconut source)
    done = unIO(newEmptyMVar)  #126 (line in Coconut source)
    action = bracket(  #127 (line in Coconut source)
        IO(lambda: "resource"),  #128 (line in Coconut source)
        _coconut_partial(_record, released),  #129 (line in Coconut source)
        lambda _: (seqM)(putMVar(started, ()), threadDelay(10**7)))  #130 (line in Coconut source)
    tid = unIO(forkFinally(action, _coconut_partial(putMVar, done)))  #132 (line in Coconut source)
    unIO(takeMVar(started))  #133 (line in Coconut source)
    unIO(killThread(tid))  #134 (line in Coconut source)
    assert (isinstance)(unIO(takeMVar(done)), Left)  #135 (line in Coconut source)
    assert released == ["resource",]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_releases_when_killed)  #123 (line in Coconut source)


def test_bracket_family_without_exceptions() -> None:  #139 (line in Coconut source)
    log: T.List[T.Any] = []  #140 (line in Coconut source)
    assert unIO(bracket(IO(lambda: 1), _coconut_partial(_record, log), lambda x: IO(lambda: x + 1))) == 2  #141 (line in Coconut source)
    assert unIO(bracketOnError(IO(lambda: 1), _coconut_partial(_record, log), lambda x: IO(lambda: x + 1))) == 2  #142 (line in Coconut source)
    assert unIO(finally_(IO(lambda: 3), _record(log, "finally"))) == 3  #143 (line in Coconut source)
    assert log == [1, "finally"]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_family_without_exceptions)  #139 (line in Coconut source)


def test_masking_state() -> None:  #147 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #148 (line in Coconut source)
    assert unIO(mask_(getMaskingState)) == MaskedInterruptible()  #149 (line in Coconut source)
    assert unIO(uninterruptibleMask_(getMaskingState)) == MaskedUninterruptible()  #150 (line in Coconut source)
    assert unIO(mask(lambda restore: restore(getMaskingState))) == Unmasked()  #151 (line in Coconut source)
    assert unIO(mask_(interruptible(getMaskingState))) == Unmasked()  #152 (line in Coconut source)
    assert unIO(uninterruptibleMask_(mask_(getMaskingState))) == MaskedUninterruptible()  #153 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking_state)  #147 (line in Coconut source)


def test_forked_thread_inherits_mask() -> None:  #157 (line in Coconut source)
    done = unIO(newEmptyMVar)  #158 (line in Coconut source)
    unIO(mask_(forkIO((bind)(getMaskingState, _coconut_partial(putMVar, done)))))  #159 (line in Coconut source)
    assert unIO(takeMVar(done)) == MaskedInterruptible()  #160 (line in Coconut source)
    unmasked = unIO(newEmptyMVar)  #161 (line in Coconut source)
    unIO(  #162 (line in Coconut source)
        mask_(  #163 (line in Coconut source)
            forkIOWithUnmask(lambda unmask: (bind)(unmask(getMaskingState), _coconut_partial(putMVar, unmasked)))))  #164 (line in Coconut source)
    assert unIO(takeMVar(unmasked)) == Unmasked()  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forked_thread_inherits_mask)  #157 (line in Coconut source)


def test_throwTo_a_finishing_thread_is_dropped() -> None:  #170 (line in Coconut source)
    # an exception thrown to a masked thread that finishes without unmasking
    #  never arrives (as in GHC), rather than escaping the thread at its end
    escaped: T.List[T.Any] = []  #173 (line in Coconut source)
    started, release = threading.Event(), threading.Event()  #174 (line in Coconut source)
    old_hook = threading.excepthook  #175 (line in Coconut source)
    threading.excepthook = escaped.append  # NOQA (capturing uncaught thread exceptions)  #176 (line in Coconut source)
    try:  #177 (line in Coconut source)
        tid = unIO(mask_(forkIO(IO(lambda: started.set() or release.wait() and ()))))  #178 (line in Coconut source)
        started.wait()  #179 (line in Coconut source)
        unIO(throwTo(tid, ValueError("too late")))  #180 (line in Coconut source)
        release.set()  #181 (line in Coconut source)
        unIO(waitThread(tid))  #182 (line in Coconut source)
        unIO(throwTo(tid, ValueError("after it finished")))  #183 (line in Coconut source)
    finally:  #184 (line in Coconut source)
        threading.excepthook = old_hook  # NOQA (restoring the hook)  #185 (line in Coconut source)
    assert escaped == []  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwTo_a_finishing_thread_is_dropped)  #170 (line in Coconut source)


def test_throwTo_self_and_catching_BaseExceptions() -> None:  #189 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def _coconut_lambda_0(e: ThreadKilled):  #190 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "caught")  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ThreadKilled": lambda: ThreadKilled})  #190 (line in Coconut source)



    caught = unIO(catch((bind)(myThreadId, _coconut_complex_partial(throwTo, {1: ThreadKilled()}, 2, ())), _coconut_lambda_0))  #190 (line in Coconut source)
    assert caught == "caught", TYPE_CHECKING or _coconut_assert_msg('caught == "caught"', 'caught', caught)  #191 (line in Coconut source)
    result = unIO(try_(throwIO(KeyboardInterrupt()), KeyboardInterrupt))  #192 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, KeyboardInterrupt)  #193 (line in Coconut source)
    assert (isinstance)(ThreadKilled(), AsyncException) and not (  #194 (line in Coconut source)
        (isinstance)(ThreadKilled(), Exception))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwTo_self_and_catching_BaseExceptions)  #189 (line in Coconut source)


def test_catches_and_displayException() -> None:  #199 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _coconut_lambda_1(e: KeyError):  #201 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "key")  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #200 (line in Coconut source)
        lambda: {"KeyError": lambda: KeyError})  #201 (line in Coconut source)



    @_coconut_tco  #200 (line in Coconut source)
    def _coconut_lambda_2(e: ArithmeticError):  #202 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "arith")  #202 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #200 (line in Coconut source)
        lambda: {"ArithmeticError": lambda: ArithmeticError})  #202 (line in Coconut source)



    handlers = [  #200 (line in Coconut source)
        Handler(_coconut_lambda_1),  #201 (line in Coconut source)
        Handler(_coconut_lambda_2)]  #202 (line in Coconut source)
    assert unIO(catches(IO(lambda: 1 // 0), handlers)) == "arith"  #204 (line in Coconut source)
    assert unIO(catches(IO(lambda: {}[0]), handlers)) == "key"  #205 (line in Coconut source)
    assert unIO(catches(IO(lambda: 5), handlers)) == 5  #206 (line in Coconut source)
    assert (isinstance)(unIO(try_(catches(IO(lambda: int("x")), handlers))), Left)  #207 (line in Coconut source)
    assert displayException(ValueError("bad value")) == "bad value"  #208 (line in Coconut source)
    assert displayException(ThreadKilled()) == "thread killed"  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catches_and_displayException)  #199 (line in Coconut source)


def test_timeout_stops_the_action() -> None:  #212 (line in Coconut source)
    log: T.List[T.Any] = []  #213 (line in Coconut source)
    start = time.monotonic()  #214 (line in Coconut source)
    assert (  #215 (line in Coconut source)
        unIO(timeout(50000, (seqM)(threadDelay(10**7), _record(log, "not reached"))))  #216 (line in Coconut source)
        == nothing)  #217 (line in Coconut source)
    assert time.monotonic() - start < 1 and log == []  #219 (line in Coconut source)
    assert unIO(timeout(10**6, IO(lambda: 5))) == Just(5)  #220 (line in Coconut source)
    assert unIO(timeout(-1, IO(lambda: 6))) == Just(6)  #221 (line in Coconut source)
    assert unIO(timeout(0, IO(lambda: 7))) == nothing  #222 (line in Coconut source)
    assert unIO(timeout(10**6, timeout(50000, threadDelay(10**6)))) == Just(nothing)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout_stops_the_action)  #212 (line in Coconut source)


def test_async_wait_poll_cancel() -> None:  #226 (line in Coconut source)
    from prelude.Control.Concurrent.Async import async_  #227 (line in Coconut source)
    from prelude.Control.Concurrent.Async import wait  #227 (line in Coconut source)
    from prelude.Control.Concurrent.Async import waitCatch  #227 (line in Coconut source)
    from prelude.Control.Concurrent.Async import poll  #227 (line in Coconut source)
    from prelude.Control.Concurrent.Async import cancel  #227 (line in Coconut source)
    from prelude.Control.Concurrent.Async import AsyncCancelled  #227 (line in Coconut source)
    a = unIO(async_((seqM)(threadDelay(100000), IO(lambda: 42))))  #235 (line in Coconut source)
    assert unIO(poll(a)) == nothing  #236 (line in Coconut source)
    assert unIO(wait(a)) == 42  #237 (line in Coconut source)
    assert unIO(poll(a)) == Just(Right(42))  #238 (line in Coconut source)
    assert unIO(wait(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), a))) == 43  #239 (line in Coconut source)
    failed = unIO(waitCatch(unIO(async_(IO(lambda: 1 // 0)))))  #240 (line in Coconut source)
    assert (isinstance)(failed, Left) and (isinstance)(failed.x, ZeroDivisionError)  #241 (line in Coconut source)
    c = unIO(async_(threadDelay(10**7)))  #242 (line in Coconut source)
    unIO(cancel(c))  #243 (line in Coconut source)
    assert unIO(waitCatch(c)) == Left(AsyncCancelled())  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_async_wait_poll_cancel)  #226 (line in Coconut source)


def test_race_and_concurrently_cancel() -> None:  #247 (line in Coconut source)
    from prelude.Control.Concurrent.Async import race  #248 (line in Coconut source)
    from prelude.Control.Concurrent.Async import concurrently  #248 (line in Coconut source)
    from prelude.Control.Concurrent.Async import withAsync  #248 (line in Coconut source)
    from prelude.Control.Concurrent.Async import wait  #248 (line in Coconut source)
    from prelude.Control.Concurrent.Async import waitAny  #248 (line in Coconut source)
    from prelude.Control.Concurrent.Async import async_  #248 (line in Coconut source)
    log: T.List[T.Any] = []  #256 (line in Coconut source)
    slow = (seqM)(threadDelay(10**7), _record(log, "loser finished"))  #257 (line in Coconut source)
    assert unIO(race(slow, (seqM)(threadDelay(20000), IO(lambda: "fast")))) == Right("fast")  #258 (line in Coconut source)
    start = time.monotonic()  #259 (line in Coconut source)
    assert (isinstance)(unIO(try_(concurrently(IO(lambda: 1 // 0), slow))), Left)  #260 (line in Coconut source)
    assert time.monotonic() - start < 1  #261 (line in Coconut source)
    time.sleep(0.05)  #262 (line in Coconut source)
    assert log == []  #263 (line in Coconut source)
    assert unIO(concurrently(IO(lambda: 1), IO(lambda: 2))) == (1, 2)  #264 (line in Coconut source)
    assert unIO(withAsync(IO(lambda: 3), wait)) == 3  #265 (line in Coconut source)
    assert (  #266 (line in Coconut source)
        unIO(  #267 (line in Coconut source)
            waitAny([  #268 (line in Coconut source)
                    unIO(async_((seqM)(threadDelay(10**6), pure("last")))),  #270 (line in Coconut source)
                    unIO(async_(IO(lambda: "first")))])  #271 (line in Coconut source)
        )[1]  #274 (line in Coconut source)
        == "first")  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_race_and_concurrently_cancel)  #247 (line in Coconut source)


def test_mvar_additions() -> None:  #279 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import newMVar  #280 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import swapMVar  #280 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import withMVar  #280 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import modifyMVar  #280 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import modifyMVar_  #280 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import tryReadMVar  #280 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import isEmptyMVar  #280 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import readMVar  #280 (line in Coconut source)
    m = unIO(newMVar(1))  #290 (line in Coconut source)
    assert unIO(swapMVar(m, 2)) == 1  #291 (line in Coconut source)
    assert unIO(withMVar(m, lambda x: IO(lambda: x * 10))) == 20  #292 (line in Coconut source)
    assert unIO(modifyMVar(m, lambda x: IO(lambda: (x + 1, "result")))) == "result"  #293 (line in Coconut source)
    assert unIO(tryReadMVar(m)) == Just(3)  #294 (line in Coconut source)
    assert (isinstance)(unIO(try_(modifyMVar_(m, lambda _: IO(lambda: 1 // 0)))), Left)  #295 (line in Coconut source)
    assert unIO(readMVar(m)) == 3  # restored after the exception  #296 (line in Coconut source)
    assert not unIO(isEmptyMVar(m))  #297 (line in Coconut source)
    assert unIO(isEmptyMVar(unIO(newEmptyMVar)))  #298 (line in Coconut source)
    assert unIO(tryReadMVar(unIO(newEmptyMVar))) == nothing  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mvar_additions)  #279 (line in Coconut source)


class SlowFinalizer():  #302 (line in Coconut source)
    """Something that takes a while to finalize, in Python code."""  #303 (line in Coconut source)

    def __init__(self, seconds: float) -> None:  #305 (line in Coconut source)
        self.seconds = seconds  # NOQA (initialization)  #306 (line in Coconut source)


    def __del__(self) -> None:  #308 (line in Coconut source)
        deadline = time.monotonic() + self.seconds  #309 (line in Coconut source)
        while time.monotonic() < deadline:  #310 (line in Coconut source)
            time.sleep(0.001)  #311 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #311 (line in Coconut source)

def test_exceptions_that_arrive_in_a_finalizer_are_not_lost() -> None:  #314 (line in Coconut source)
    # Python ignores an exception that's raised in __del__, so the timeout has to be thrown again
    start = time.monotonic()  #316 (line in Coconut source)
    slow = (seqM)(IO(lambda: (const(()))(SlowFinalizer(0.3))), threadDelay(10**7))  #317 (line in Coconut source)
    assert unIO(timeout(50000, slow)) == nothing  #318 (line in Coconut source)
    assert time.monotonic() - start < 5  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_that_arrive_in_a_finalizer_are_not_lost)  #314 (line in Coconut source)


def test_a_timeout_never_arrives_late() -> None:  #322 (line in Coconut source)
    # if the action finishes masked, after its time is up, then the exception is dropped with the timer
    busy = IO(lambda: time.sleep(0.05))  #324 (line in Coconut source)
    assert unIO(mask_((seqM)(timeout(10000, busy), IO.__pure__("done")))) == "done"  #325 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_timeout_never_arrives_late)  #322 (line in Coconut source)


def test_an_exception_never_leaves_a_thread_masked() -> None:  #329 (line in Coconut source)
    # many timeouts at different points of masking and unmasking
    churn = (lambda n: IO(lambda: consume((unIO(mask_(IO.__pure__(0))) for _ in range(n)))))  #331 (line in Coconut source)
    results = [unIO(timeout(100 + 37 * i, churn(10**5))) for i in range(100)]  #332 (line in Coconut source)
    assert results == [nothing,] * 100  #333 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_exception_never_leaves_a_thread_masked)  #329 (line in Coconut source)


def test_exceptions_that_python_ignores_are_not_lost(monkeypatch) -> None:  #337 (line in Coconut source)
    # Python ignores exceptions while it warns about a socket that was never closed, unless they're warnings
    warned = threading.Event()  #339 (line in Coconut source)

    def show(*_: T.Any, **_kwargs: T.Any) -> None:  #341 (line in Coconut source)
        warned.set()  #342 (line in Coconut source)
        while True:  #343 (line in Coconut source)
            time.sleep(0.001)  #344 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(show, None, lambda: {"T": lambda: T})  #341 (line in Coconut source)


    monkeypatch.setattr(warnings, "showwarning", show)  #346 (line in Coconut source)
    with warnings.catch_warnings():  #347 (line in Coconut source)
        warnings.simplefilter("always")  #348 (line in Coconut source)
        thread = unIO(forkIO((seqM)(IO(lambda: socket.socket() and ()), threadDelay(10**8))))  #349 (line in Coconut source)
        assert warned.wait(10)  #350 (line in Coconut source)
        unIO(killThread(thread))  #351 (line in Coconut source)
        thread.thread.join(10)  #352 (line in Coconut source)
    assert not thread.thread.is_alive()  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_that_python_ignores_are_not_lost)  #337 (line in Coconut source)


def test_a_caught_exception_does_not_come_back() -> None:  #356 (line in Coconut source)
    caught: T.List[str] = []  #357 (line in Coconut source)

    @_coconut_tco  #359 (line in Coconut source)
    def body(unmask: T.Any) -> T.Any:  #359 (line in Coconut source)
        @_coconut_tco  #360 (line in Coconut source)
        def _coconut_lambda_3(e: ThreadKilled):  #361 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: caught.append(type(e).__name__))  #361 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #360 (line in Coconut source)
            lambda: {"ThreadKilled": lambda: ThreadKilled})  #361 (line in Coconut source)



        wait_once = catch(  #360 (line in Coconut source)
            unmask(threadDelay(10000000)), _coconut_lambda_3)  #361 (line in Coconut source)
        return _coconut_tail_call_of((seqM))((seqM)(replicateM_(20, (seqM)(wait_once, allowInterrupt)), unmask(threadDelay(20000))), IO(  #363 (line in Coconut source)
            lambda: caught.append("done")))  #364 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"T": lambda: T})  #359 (line in Coconut source)


    thread = unIO(forkIOWithUnmask(body))  #367 (line in Coconut source)

    def throw_and_wait(i: int) -> None:  #369 (line in Coconut source)
        unIO(throwTo(thread, ThreadKilled()))  #370 (line in Coconut source)
        while len(caught) <= i:  #371 (line in Coconut source)
            time.sleep(0.0005)  #372 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw_and_wait, None, lambda: {"int": lambda: int})  #369 (line in Coconut source)


    consume(map(throw_and_wait, range(20)))  #374 (line in Coconut source)
    thread.thread.join(10)  #375 (line in Coconut source)
    assert caught == ["ThreadKilled",] * 20 + ["done",]  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_caught_exception_does_not_come_back)  #356 (line in Coconut source)
