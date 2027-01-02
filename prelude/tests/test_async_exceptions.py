#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcdd0e270

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_async_exceptions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for asynchronous exceptions: throwTo, killThread, mask, and the bracket family under them."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

import pytest  #9 (line in Coconut source)

from prelude.tests.helpers import raised  #11 (line in Coconut source)

from prelude import do  #13 (line in Coconut source)
from prelude import Left  #13 (line in Coconut source)
from prelude import Right  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import pure  #13 (line in Coconut source)
from prelude import seqM  #13 (line in Coconut source)
from prelude import bind  #13 (line in Coconut source)
from prelude import fmap  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #15 (line in Coconut source)
from prelude.Control.Concurrent import forkFinally  #15 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #15 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #15 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #15 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #15 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #24 (line in Coconut source)
from prelude.Control.Monad import forever  #25 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #25 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #26 (line in Coconut source)
from prelude.Data.IORef import newIORef  #26 (line in Coconut source)
from prelude.Data.IORef import readIORef  #26 (line in Coconut source)
from prelude.System.Timeout import timeout  #27 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #28 (line in Coconut source)
from prelude.Control.Exception import allowInterrupt  #28 (line in Coconut source)
from prelude.Control.Exception import AsyncException  #28 (line in Coconut source)
from prelude.Control.Exception import Handler  #28 (line in Coconut source)
from prelude.Control.Exception import catches  #28 (line in Coconut source)
from prelude.Control.Exception import catch  #28 (line in Coconut source)
from prelude.Control.Exception import catchJust  #28 (line in Coconut source)
from prelude.Control.Exception import try_  #28 (line in Coconut source)
from prelude.Control.Exception import throwTo  #28 (line in Coconut source)
from prelude.Control.Exception import displayException  #28 (line in Coconut source)
from prelude.Control.Exception import mask  #28 (line in Coconut source)
from prelude.Control.Exception import mask_  #28 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #28 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  #28 (line in Coconut source)
from prelude.Control.Exception import interruptible  #28 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #28 (line in Coconut source)
from prelude.Control.Exception import MaskedInterruptible  #28 (line in Coconut source)
from prelude.Control.Exception import MaskedUninterruptible  #28 (line in Coconut source)
from prelude.Control.Exception import bracket  #28 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #28 (line in Coconut source)
from prelude.Control.Exception import finally_  #28 (line in Coconut source)
from prelude.Control.Exception import throwIO  #28 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _record(log: T.List[T.Any], x: T.Any) -> IO:  #54 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: log.append(x) or ())  # NOQA (test log)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #54 (line in Coconut source)


def test_killThread_interrupts_threadDelay() -> None:  #58 (line in Coconut source)
    done = unIO(newEmptyMVar)  #59 (line in Coconut source)
    tid = unIO(forkFinally(threadDelay(10**7), _coconut_partial(putMVar, done)))  #60 (line in Coconut source)
    time.sleep(0.05)  #61 (line in Coconut source)
    start = time.monotonic()  #62 (line in Coconut source)
    unIO(killThread(tid))  #63 (line in Coconut source)
    result = unIO(takeMVar(done))  #64 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ThreadKilled)  #65 (line in Coconut source)
    assert time.monotonic() - start < 1  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_killThread_interrupts_threadDelay)  #58 (line in Coconut source)


def test_forkFinally_result() -> None:  #69 (line in Coconut source)
    done = unIO(newEmptyMVar)  #70 (line in Coconut source)
    unIO(forkFinally(IO(lambda: 42), _coconut_partial(putMVar, done)))  #71 (line in Coconut source)
    assert unIO(takeMVar(done)) == Right(42)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forkFinally_result)  #69 (line in Coconut source)


def test_mask_defers_until_restore() -> None:  #75 (line in Coconut source)
    log: T.List[T.Any] = []  #76 (line in Coconut source)
    started = unIO(newEmptyMVar)  #77 (line in Coconut source)
    done = unIO(newEmptyMVar)  #78 (line in Coconut source)
    body = lambda restore: (  #79 (line in Coconut source)
        (seqM)(  #84 (line in Coconut source)
        (seqM)(  #83 (line in Coconut source)
        (seqM)(  #82 (line in Coconut source)
        (seqM)(  #81 (line in Coconut source)
        putMVar(started, ()),  #80 (line in Coconut source)
        _busy(0.2)),  #81 (line in Coconut source)
        _record(log, "masked part finished")),  #82 (line in Coconut source)
        restore(threadDelay(10**7))),  #83 (line in Coconut source)
        _record(log, "not reached")))  #84 (line in Coconut source)
    tid = unIO(forkFinally(mask(body), _coconut_partial(putMVar, done)))  #86 (line in Coconut source)
    unIO(takeMVar(started))  #87 (line in Coconut source)
    unIO(killThread(tid))  #88 (line in Coconut source)
    result = unIO(takeMVar(done))  #89 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ThreadKilled)  #90 (line in Coconut source)
    assert log == ["masked part finished",]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mask_defers_until_restore)  #75 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _busy(seconds: float) -> IO:  #94 (line in Coconut source)
    """Work that isn't an interruptible operation (an ordinary Python call)."""  #95 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: time.sleep(seconds) or ())  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_busy)  #94 (line in Coconut source)


def _killed_while(masking: _coconut.typing.Callable[[IO], IO], blocking: IO) -> T.List[T.Any]:  #99 (line in Coconut source)
    """Kills a thread blocked in blocking (inside masking), and returns what it logged."""  #100 (line in Coconut source)
    log: T.List[T.Any] = []  #101 (line in Coconut source)
    started = unIO(newEmptyMVar)  #102 (line in Coconut source)
    done = unIO(newEmptyMVar)  #103 (line in Coconut source)
    tid = unIO(  #104 (line in Coconut source)
        forkFinally(  #105 (line in Coconut source)
            masking(  #106 (line in Coconut source)
                (seqM)((seqM)(putMVar(started, ()), blocking), _record(log, "unblocked"))),  #107 (line in Coconut source)
            _coconut_partial(putMVar, done)))  #109 (line in Coconut source)
    unIO(takeMVar(started))  #112 (line in Coconut source)
    unIO(killThread(tid))  #113 (line in Coconut source)
    unIO(takeMVar(done))  #114 (line in Coconut source)
    return log  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_killed_while)  #99 (line in Coconut source)


def test_blocking_operations_are_interruptible() -> None:  #118 (line in Coconut source)
    # as in GHC, a blocked threadDelay, takeMVar, or atomically gets an
    # exception thrown to its thread even inside mask, but not inside
    # uninterruptibleMask
    from prelude.Control.Concurrent.STM import atomically  #122 (line in Coconut source)
    from prelude.Control.Concurrent.STM import retry  #122 (line in Coconut source)
    assert _killed_while(mask_, threadDelay(10**7)) == []  #123 (line in Coconut source)
    assert _killed_while(mask_, (bind)(newEmptyMVar, takeMVar)) == []  #124 (line in Coconut source)
    assert _killed_while(mask_, atomically(retry)) == []  #125 (line in Coconut source)
    assert _killed_while(uninterruptibleMask_, threadDelay(300000)) == ["unblocked",]  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocking_operations_are_interruptible)  #118 (line in Coconut source)


def test_bracket_releases_when_killed() -> None:  #129 (line in Coconut source)
    released: T.List[T.Any] = []  #130 (line in Coconut source)
    started = unIO(newEmptyMVar)  #131 (line in Coconut source)
    done = unIO(newEmptyMVar)  #132 (line in Coconut source)
    action = bracket(  #133 (line in Coconut source)
        IO(lambda: "resource"),  #134 (line in Coconut source)
        _coconut_partial(_record, released),  #135 (line in Coconut source)
        lambda _: (seqM)(putMVar(started, ()), threadDelay(10**7)))  #136 (line in Coconut source)
    tid = unIO(forkFinally(action, _coconut_partial(putMVar, done)))  #138 (line in Coconut source)
    unIO(takeMVar(started))  #139 (line in Coconut source)
    unIO(killThread(tid))  #140 (line in Coconut source)
    assert (isinstance)(unIO(takeMVar(done)), Left)  #141 (line in Coconut source)
    assert released == ["resource",]  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_releases_when_killed)  #129 (line in Coconut source)


def test_bracket_family_without_exceptions() -> None:  #145 (line in Coconut source)
    log: T.List[T.Any] = []  #146 (line in Coconut source)
    assert unIO(bracket(IO(lambda: 1), _coconut_partial(_record, log), lambda x: IO(lambda: x + 1))) == 2  #147 (line in Coconut source)
    assert unIO(bracketOnError(IO(lambda: 1), _coconut_partial(_record, log), lambda x: IO(lambda: x + 1))) == 2  #148 (line in Coconut source)
    assert unIO(finally_(IO(lambda: 3), _record(log, "finally"))) == 3  #149 (line in Coconut source)
    assert log == [1, "finally"]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_family_without_exceptions)  #145 (line in Coconut source)


def test_masking_state() -> None:  #153 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #154 (line in Coconut source)
    assert unIO(mask_(getMaskingState)) == MaskedInterruptible()  #155 (line in Coconut source)
    assert unIO(uninterruptibleMask_(getMaskingState)) == MaskedUninterruptible()  #156 (line in Coconut source)
    assert unIO(mask(lambda restore: restore(getMaskingState))) == Unmasked()  #157 (line in Coconut source)
    assert unIO(mask_(interruptible(getMaskingState))) == Unmasked()  #158 (line in Coconut source)
    assert unIO(uninterruptibleMask_(mask_(getMaskingState))) == MaskedUninterruptible()  #159 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking_state)  #153 (line in Coconut source)


def test_forked_thread_inherits_mask() -> None:  #163 (line in Coconut source)
    done = unIO(newEmptyMVar)  #164 (line in Coconut source)
    unIO(mask_(forkIO((bind)(getMaskingState, _coconut_partial(putMVar, done)))))  #165 (line in Coconut source)
    assert unIO(takeMVar(done)) == MaskedInterruptible()  #166 (line in Coconut source)
    unmasked = unIO(newEmptyMVar)  #167 (line in Coconut source)
    unIO(  #168 (line in Coconut source)
        mask_(  #169 (line in Coconut source)
            forkIOWithUnmask(lambda unmask: (bind)(unmask(getMaskingState), _coconut_partial(putMVar, unmasked)))))  #170 (line in Coconut source)
    assert unIO(takeMVar(unmasked)) == Unmasked()  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forked_thread_inherits_mask)  #163 (line in Coconut source)


def test_throwTo_a_finishing_thread_is_dropped() -> None:  #176 (line in Coconut source)
    # an exception thrown to a masked thread that finishes without unmasking
    #  never arrives (as in GHC), rather than escaping the thread at its end
    escaped: T.List[T.Any] = []  #179 (line in Coconut source)
    started, release = threading.Event(), threading.Event()  #180 (line in Coconut source)
    old_hook = threading.excepthook  #181 (line in Coconut source)
    threading.excepthook = escaped.append  # NOQA (capturing uncaught thread exceptions)  #182 (line in Coconut source)
    try:  #183 (line in Coconut source)
        tid = unIO(mask_(forkIO(IO(lambda: started.set() or release.wait() and ()))))  #184 (line in Coconut source)
        started.wait()  #185 (line in Coconut source)
        unIO(throwTo(tid, ValueError("too late")))  #186 (line in Coconut source)
        release.set()  #187 (line in Coconut source)
        unIO(waitThread(tid))  #188 (line in Coconut source)
        unIO(throwTo(tid, ValueError("after it finished")))  #189 (line in Coconut source)
    finally:  #190 (line in Coconut source)
        threading.excepthook = old_hook  # NOQA (restoring the hook)  #191 (line in Coconut source)
    assert escaped == []  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwTo_a_finishing_thread_is_dropped)  #176 (line in Coconut source)


def test_throwTo_self_and_catching_BaseExceptions() -> None:  #195 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def _coconut_lambda_0(e: ThreadKilled):  #199 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "caught")  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ThreadKilled": lambda: ThreadKilled})  #196 (line in Coconut source)



    caught = unIO(  #196 (line in Coconut source)
        catch(  #197 (line in Coconut source)
            (bind)(myThreadId, _coconut_complex_partial(throwTo, {1: ThreadKilled()}, 2, ())), _coconut_lambda_0))  #198 (line in Coconut source)
    assert caught == "caught", TYPE_CHECKING or _coconut_assert_msg('caught == "caught"', 'caught', caught)  #202 (line in Coconut source)
    result = unIO(try_(throwIO(KeyboardInterrupt()), KeyboardInterrupt))  #203 (line in Coconut source)
    assert (isinstance)(result, Left) and (_coconut.isinstance)(result.x, KeyboardInterrupt)  #204 (line in Coconut source)
    assert (isinstance)(ThreadKilled(), AsyncException) and not ((_coconut.isinstance)(  #205 (line in Coconut source)
        ThreadKilled(), Exception))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwTo_self_and_catching_BaseExceptions)  #195 (line in Coconut source)


def test_catches_and_displayException() -> None:  #210 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def _coconut_lambda_1(e: KeyError):  #212 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "key")  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #211 (line in Coconut source)
        lambda: {"KeyError": lambda: KeyError})  #212 (line in Coconut source)



    @_coconut_tco  #211 (line in Coconut source)
    def _coconut_lambda_2(e: ArithmeticError):  #213 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "arith")  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #211 (line in Coconut source)
        lambda: {"ArithmeticError": lambda: ArithmeticError})  #213 (line in Coconut source)



    handlers = [  #211 (line in Coconut source)
        Handler(_coconut_lambda_1),  #212 (line in Coconut source)
        Handler(_coconut_lambda_2)]  #213 (line in Coconut source)
    assert unIO(catches(IO(lambda: 1 // 0), handlers)) == "arith"  #215 (line in Coconut source)
    assert unIO(catches(IO(lambda: {}[0]), handlers)) == "key"  #216 (line in Coconut source)
    assert unIO(catches(IO(lambda: 5), handlers)) == 5  #217 (line in Coconut source)
    assert (isinstance)(unIO(try_(catches(IO(lambda: int("x")), handlers))), Left)  #218 (line in Coconut source)
    assert displayException(ValueError("bad value")) == "bad value"  #219 (line in Coconut source)
    assert displayException(ThreadKilled()) == "thread killed"  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catches_and_displayException)  #210 (line in Coconut source)


def test_timeout_stops_the_action() -> None:  #223 (line in Coconut source)
    log: T.List[T.Any] = []  #224 (line in Coconut source)
    start = time.monotonic()  #225 (line in Coconut source)
    assert (  #226 (line in Coconut source)
        unIO(timeout(50000, (seqM)(threadDelay(10**7), _record(log, "not reached"))))  #227 (line in Coconut source)
        == nothing)  #228 (line in Coconut source)
    assert time.monotonic() - start < 1 and log == []  #230 (line in Coconut source)
    assert unIO(timeout(10**6, IO(lambda: 5))) == Just(5)  #231 (line in Coconut source)
    assert unIO(timeout(-1, IO(lambda: 6))) == Just(6)  #232 (line in Coconut source)
    assert unIO(timeout(0, IO(lambda: 7))) == nothing  #233 (line in Coconut source)
    assert unIO(timeout(10**6, timeout(50000, threadDelay(10**6)))) == Just(nothing)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout_stops_the_action)  #223 (line in Coconut source)


def test_async_wait_poll_cancel() -> None:  #237 (line in Coconut source)
    from prelude.Control.Concurrent.Async import async_  #238 (line in Coconut source)
    from prelude.Control.Concurrent.Async import wait  #238 (line in Coconut source)
    from prelude.Control.Concurrent.Async import waitCatch  #238 (line in Coconut source)
    from prelude.Control.Concurrent.Async import poll  #238 (line in Coconut source)
    from prelude.Control.Concurrent.Async import cancel  #238 (line in Coconut source)
    from prelude.Control.Concurrent.Async import AsyncCancelled  #238 (line in Coconut source)
    a = unIO(async_((seqM)(threadDelay(100000), IO(lambda: 42))))  #246 (line in Coconut source)
    assert unIO(poll(a)) == nothing  #247 (line in Coconut source)
    assert unIO(wait(a)) == 42  #248 (line in Coconut source)
    assert unIO(poll(a)) == Just(Right(42))  #249 (line in Coconut source)
    assert unIO(wait(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), a))) == 43  #250 (line in Coconut source)
    failed = unIO(waitCatch(unIO(async_(IO(lambda: 1 // 0)))))  #251 (line in Coconut source)
    assert (isinstance)(failed, Left) and (_coconut.isinstance)(failed.x, ZeroDivisionError)  #252 (line in Coconut source)
    c = unIO(async_(threadDelay(10**7)))  #253 (line in Coconut source)
    unIO(cancel(c))  #254 (line in Coconut source)
    assert unIO(waitCatch(c)) == Left(AsyncCancelled())  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_async_wait_poll_cancel)  #237 (line in Coconut source)


def test_race_and_concurrently_cancel() -> None:  #258 (line in Coconut source)
    from prelude.Control.Concurrent.Async import race  #259 (line in Coconut source)
    from prelude.Control.Concurrent.Async import concurrently  #259 (line in Coconut source)
    from prelude.Control.Concurrent.Async import withAsync  #259 (line in Coconut source)
    from prelude.Control.Concurrent.Async import wait  #259 (line in Coconut source)
    from prelude.Control.Concurrent.Async import waitAny  #259 (line in Coconut source)
    from prelude.Control.Concurrent.Async import async_  #259 (line in Coconut source)
    log: T.List[T.Any] = []  #267 (line in Coconut source)
    slow = (seqM)(threadDelay(10**7), _record(log, "loser finished"))  #268 (line in Coconut source)
    assert unIO(race(slow, (seqM)(threadDelay(20000), IO(lambda: "fast")))) == Right("fast")  #269 (line in Coconut source)
    start = time.monotonic()  #270 (line in Coconut source)
    assert (isinstance)(unIO(try_(concurrently(IO(lambda: 1 // 0), slow))), Left)  #271 (line in Coconut source)
    assert time.monotonic() - start < 1  #272 (line in Coconut source)
    time.sleep(0.05)  #273 (line in Coconut source)
    assert log == []  #274 (line in Coconut source)
    assert unIO(concurrently(IO(lambda: 1), IO(lambda: 2))) == (1, 2)  #275 (line in Coconut source)
    assert unIO(withAsync(IO(lambda: 3), wait)) == 3  #276 (line in Coconut source)
    assert (  #277 (line in Coconut source)
        unIO(  #278 (line in Coconut source)
            waitAny([  #279 (line in Coconut source)
                    unIO(async_((seqM)(threadDelay(10**6), pure("last")))),  #281 (line in Coconut source)
                    unIO(async_(IO(lambda: "first")))])  #282 (line in Coconut source)
        )[1]  #285 (line in Coconut source)
        == "first")  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_race_and_concurrently_cancel)  #258 (line in Coconut source)


def test_mvar_additions() -> None:  #290 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import newMVar  #291 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import swapMVar  #291 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import withMVar  #291 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import modifyMVar  #291 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import modifyMVar_  #291 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import tryReadMVar  #291 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import isEmptyMVar  #291 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import readMVar  #291 (line in Coconut source)
    m = unIO(newMVar(1))  #301 (line in Coconut source)
    assert unIO(swapMVar(m, 2)) == 1  #302 (line in Coconut source)
    assert unIO(withMVar(m, lambda x: IO(lambda: x * 10))) == 20  #303 (line in Coconut source)
    assert unIO(modifyMVar(m, lambda x: IO(lambda: (x + 1, "result")))) == "result"  #304 (line in Coconut source)
    assert unIO(tryReadMVar(m)) == Just(3)  #305 (line in Coconut source)
    assert (isinstance)(unIO(try_(modifyMVar_(m, lambda _: IO(lambda: 1 // 0)))), Left)  #306 (line in Coconut source)
    assert unIO(readMVar(m)) == 3  # restored after the exception  #307 (line in Coconut source)
    assert not unIO(isEmptyMVar(m))  #308 (line in Coconut source)
    assert unIO(isEmptyMVar(unIO(newEmptyMVar)))  #309 (line in Coconut source)
    assert unIO(tryReadMVar(unIO(newEmptyMVar))) == nothing  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mvar_additions)  #290 (line in Coconut source)


class SlowFinalizer():  #313 (line in Coconut source)
    """Something that takes a while to finalize, in Python code."""  #314 (line in Coconut source)

    def __init__(self, seconds: float) -> None:  #316 (line in Coconut source)
        self.seconds = seconds  # NOQA (initialization)  #317 (line in Coconut source)


    def __del__(self) -> None:  #319 (line in Coconut source)
        deadline = time.monotonic() + self.seconds  #320 (line in Coconut source)
        while time.monotonic() < deadline:  #321 (line in Coconut source)
            time.sleep(0.001)  #322 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #322 (line in Coconut source)

def test_exceptions_that_arrive_in_a_finalizer_are_not_lost() -> None:  #325 (line in Coconut source)
    # Python ignores an exception that's raised in __del__, so the timeout has to be thrown again
    start = time.monotonic()  #327 (line in Coconut source)
    slow = (seqM)(IO(lambda: (const(()))(SlowFinalizer(0.3))), threadDelay(10**7))  #328 (line in Coconut source)
    assert unIO(timeout(50000, slow)) == nothing  #329 (line in Coconut source)
    assert time.monotonic() - start < 5  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_that_arrive_in_a_finalizer_are_not_lost)  #325 (line in Coconut source)


def test_a_timeout_never_arrives_late() -> None:  #333 (line in Coconut source)
    # if the action finishes masked, after its time is up, then the exception is dropped with the timer
    busy = IO(lambda: time.sleep(0.05))  #335 (line in Coconut source)
    assert unIO(mask_((seqM)(timeout(10000, busy), IO.__pure__("done")))) == "done"  #336 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_timeout_never_arrives_late)  #333 (line in Coconut source)


def test_handlers_are_masked() -> None:  #340 (line in Coconut source)
    def state(_: ValueError) -> IO[T.Any]:  #341 (line in Coconut source)
        return getMaskingState  #341 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(state, None, lambda: {"ValueError": lambda: ValueError, "IO": lambda: IO, "T": lambda: T})  #341 (line in Coconut source)


    failing = throwIO(ValueError())  #342 (line in Coconut source)
    masked = MaskedInterruptible()  #343 (line in Coconut source)
    assert unIO((catch)(failing, state)) == masked  #344 (line in Coconut source)
    assert unIO((catches)(failing, [Handler(state),])) == masked  #345 (line in Coconut source)
    assert unIO(catchJust(Just, failing, state)) == masked  #346 (line in Coconut source)
    assert unIO(uninterruptibleMask_((catch)(failing, state))) == MaskedUninterruptible()  #347 (line in Coconut source)
    # (an exception of another type doesn't leave anything behind)
    assert (_coconut.isinstance)(raised(lambda: unIO((catch)(throwIO(KeyError()), state))), KeyError)  #349 (line in Coconut source)
    assert unIO((seqM)(try_(failing), getMaskingState)) == Unmasked()  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_handlers_are_masked)  #340 (line in Coconut source)


def test_a_handler_gets_to_its_end() -> None:  #353 (line in Coconut source)
    """killThread waits for a handler that doesn't."""  #354 (line in Coconut source)
    log: T.List[str] = []  #355 (line in Coconut source)

    @_coconut_tco  #357 (line in Coconut source)
    def slowly(_: ValueError) -> IO[T.Any]:  #357 (line in Coconut source)
        def work() -> None:  #358 (line in Coconut source)
            log.append("began")  # NOQA (test log)  #359 (line in Coconut source)
            time.sleep(0.1)  #360 (line in Coconut source)
            log.append("ended")  # NOQA (test log)  #361 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(work)  #358 (line in Coconut source)


        return _coconut_tail_call_of(IO)(work)  #363 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(slowly, None, lambda: {"ValueError": lambda: ValueError, "IO": lambda: IO, "T": lambda: T})  #357 (line in Coconut source)


    thread = unIO(forkIO(  #365 (line in Coconut source)
        (seqM)(catch(throwIO(ValueError()), slowly), _record(log, "went on"))))  #366 (line in Coconut source)
    while not log:  #368 (line in Coconut source)
        time.sleep(0.001)  #368 (line in Coconut source)
    unIO(killThread(thread))  #369 (line in Coconut source)
    thread.thread.join(10)  #370 (line in Coconut source)
    assert log == ["began", "ended"]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_handler_gets_to_its_end)  #353 (line in Coconut source)


def test_an_exception_never_leaves_a_thread_masked() -> None:  #374 (line in Coconut source)
    # many timeouts at different points of masking and unmasking
    churn = (lambda n: IO(lambda: consume((unIO(mask_(IO.__pure__(0))) for _ in range(n)))))  #376 (line in Coconut source)
    results = [unIO(timeout(100 + 37 * i, churn(10**5))) for i in range(100)]  #377 (line in Coconut source)
    assert results == [nothing,] * 100  #378 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_exception_never_leaves_a_thread_masked)  #374 (line in Coconut source)


def test_exceptions_that_python_ignores_are_not_lost(monkeypatch) -> None:  #382 (line in Coconut source)
    # Python ignores exceptions while it warns about a socket that was never closed, unless they're warnings
    warned = threading.Event()  #384 (line in Coconut source)

    def show(*_: T.Any, **_kwargs: T.Any) -> None:  #386 (line in Coconut source)
        warned.set()  #387 (line in Coconut source)
        while True:  #388 (line in Coconut source)
            time.sleep(0.001)  #389 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(show, None, lambda: {"T": lambda: T})  #386 (line in Coconut source)


    monkeypatch.setattr(warnings, "showwarning", show)  #391 (line in Coconut source)
    with warnings.catch_warnings():  #392 (line in Coconut source)
        warnings.simplefilter("always")  #393 (line in Coconut source)
        thread = unIO(forkIO((seqM)(IO(lambda: socket.socket() and ()), threadDelay(10**8))))  #394 (line in Coconut source)
        assert warned.wait(10)  #395 (line in Coconut source)
        unIO(killThread(thread))  #396 (line in Coconut source)
        thread.thread.join(10)  #397 (line in Coconut source)
    assert not thread.thread.is_alive()  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_that_python_ignores_are_not_lost)  #382 (line in Coconut source)


def test_a_caught_exception_does_not_come_back() -> None:  #401 (line in Coconut source)
    caught: T.List[str] = []  #402 (line in Coconut source)

    @_coconut_tco  #404 (line in Coconut source)
    def body(unmask: T.Any) -> T.Any:  #404 (line in Coconut source)
        @_coconut_tco  #405 (line in Coconut source)
        def _coconut_lambda_3(e: ThreadKilled):  #407 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: caught.append(type(e).__name__))  #407 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #405 (line in Coconut source)
            lambda: {"ThreadKilled": lambda: ThreadKilled})  #407 (line in Coconut source)



        wait_once = catch(  #405 (line in Coconut source)
            unmask(threadDelay(10000000)), _coconut_lambda_3)  #406 (line in Coconut source)
        return _coconut_tail_call_of((seqM))((seqM)(replicateM_(20, (seqM)(wait_once, allowInterrupt)), unmask(threadDelay(20000))), IO(  #409 (line in Coconut source)
            lambda: caught.append("done")))  #410 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"T": lambda: T})  #404 (line in Coconut source)


    thread = unIO(forkIOWithUnmask(body))  #413 (line in Coconut source)

    def throw_and_wait(i: int) -> None:  #415 (line in Coconut source)
        unIO(throwTo(thread, ThreadKilled()))  #416 (line in Coconut source)
        while len(caught) <= i:  #417 (line in Coconut source)
            time.sleep(0.0005)  #418 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw_and_wait, None, lambda: {"int": lambda: int})  #415 (line in Coconut source)


    consume(map(throw_and_wait, range(20)))  #420 (line in Coconut source)
    thread.thread.join(10)  #421 (line in Coconut source)
    assert caught == ["ThreadKilled",] * 20 + ["done",]  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_caught_exception_does_not_come_back)  #401 (line in Coconut source)


class _First(Exception):  #425 (line in Coconut source)
    ...  #425 (line in Coconut source)


class _Second(Exception):  #428 (line in Coconut source)
    ...  #428 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def _throwing_two(waits: IO[T.Any], masked: bool) -> T.List[str]:  #431 (line in Coconut source)
    """What a thread that waits, handling each _First, says about two exceptions at once."""  #432 (line in Coconut source)

    @do  #434 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #435 (line in Coconut source)
    async def go() -> IO[T.List[str]]:  #435 (line in Coconut source)
        said = await newIORef([])  #436 (line in Coconut source)
        started = await newEmptyMVar  #437 (line in Coconut source)
        done = await newEmptyMVar  #438 (line in Coconut source)

        @_coconut_tco  #440 (line in Coconut source)
        def say(what: str) -> IO[T.Any]:  #440 (line in Coconut source)
            return _coconut_tail_call_of(modifyIORef)(said, (_coconut_complex_partial(_coconut.operator.add, {1: [what,]}, 2, ())))  #440 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(say, None, lambda: {"str": lambda: str, "IO": lambda: IO, "T": lambda: T})  #440 (line in Coconut source)


        @_coconut_tco  #442 (line in Coconut source)
        def said_first(_: _First) -> IO[T.Any]:  #442 (line in Coconut source)
            return _coconut_tail_call_of(say)("first")  #442 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(said_first, None, lambda: {"_First": lambda: _First, "IO": lambda: IO, "T": lambda: T})  #442 (line in Coconut source)


        thread = (seqM)(putMVar(started, ()), forever((catch)(waits, said_first)))  #444 (line in Coconut source)
        tid = await (  #445 (line in Coconut source)
            forkFinally(  #446 (line in Coconut source)
                mask_(thread) if masked else thread,  #447 (line in Coconut source)
                lambda x: (seqM)(say(type(x.x).__name__), putMVar(done, ()))))  #448 (line in Coconut source)
        await takeMVar(started)  #451 (line in Coconut source)
        await threadDelay(20000)  #452 (line in Coconut source)
        await throwTo(tid, _First())  #453 (line in Coconut source)
        await throwTo(tid, _Second())  #454 (line in Coconut source)
        ended = await timeout(10 * 10**6, takeMVar(done))  #455 (line in Coconut source)
        assert ended == Just(())  #456 (line in Coconut source)
        return readIORef(said)  #457 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(go())  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing_two)  #431 (line in Coconut source)


@pytest.mark.parametrize("masked", [False, True])  #462 (line in Coconut source)
@_coconut_lazy_annotated  #463 (line in Coconut source)
def test_two_exceptions_at_once(masked: bool) -> None:  #463 (line in Coconut source)
    said = [_throwing_two(threadDelay(60 * 10**6), masked) for _ in range(10)]  #464 (line in Coconut source)
    # (unless it's masked, the second can come before the first's handler has said anything)
    assert all(  #466 (line in Coconut source)
        (x == ["first", "_Second"] or (not masked and x == ["_Second",]) for x in said))  #467 (line in Coconut source)



@pytest.mark.parametrize("value_first", [False, True])  #471 (line in Coconut source)
@_coconut_lazy_annotated  #472 (line in Coconut source)
def test_whichever_comes_first(value_first: bool) -> None:  #472 (line in Coconut source)
    """A masked thread that already has what it waited for isn't interrupted."""  #473 (line in Coconut source)

    @do  #475 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #476 (line in Coconut source)
    async def go() -> IO[T.Any]:  #476 (line in Coconut source)
        started = await newEmptyMVar  #477 (line in Coconut source)
        box = await newEmptyMVar  #478 (line in Coconut source)
        done = await newEmptyMVar  #479 (line in Coconut source)
        tid = await forkFinally(  #480 (line in Coconut source)
            mask_((bind)((seqM)(putMVar(started, ()), takeMVar(box)), _coconut_partial(putMVar, done))),  #481 (line in Coconut source)
            lambda _: pure(()))  #482 (line in Coconut source)
        await takeMVar(started)  #484 (line in Coconut source)
        await threadDelay(1000)  #485 (line in Coconut source)
        if value_first:  #486 (line in Coconut source)
            await putMVar(box, "value")  #487 (line in Coconut source)
            await throwTo(tid, ThreadKilled())  #488 (line in Coconut source)
        else:  #489 (line in Coconut source)
            await throwTo(tid, ThreadKilled())  #490 (line in Coconut source)
            await putMVar(box, "value")  #491 (line in Coconut source)
        return timeout(5 * 10**6 if value_first else 10**5, takeMVar(done))  #492 (line in Coconut source)

    # (they come right after each other, before the thread has woken up)

    got = [unIO(go()) for _ in range(20)]  #495 (line in Coconut source)
    assert got == [Just("value") if value_first else nothing,] * 20  #496 (line in Coconut source)



_looking = threading.Event()  #499 (line in Coconut source)


def _slow_type() -> T.Any:  #502 (line in Coconut source)
    """What a handler's annotation says, for a while."""  #503 (line in Coconut source)
    _looking.set()  #504 (line in Coconut source)
    end = time.monotonic() + 0.1  #505 (line in Coconut source)
    while time.monotonic() < end:  #506 (line in Coconut source)
        ...  #506 (line in Coconut source)
    return _First  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slow_type)  #502 (line in Coconut source)


def test_an_exception_while_a_handler_is_chosen() -> None:  #510 (line in Coconut source)
    """Looking at annotations ignores errors, but not what another thread throws."""  #511 (line in Coconut source)
    @_coconut_tco  #512 (line in Coconut source)
    def handler(e: T.Any) -> IO[T.Any]:  #512 (line in Coconut source)
        return _coconut_tail_call_of(threadDelay)(60 * 10**6)  #512 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #512 (line in Coconut source)


    handler.__annotations__["e"] = "_slow_type()"  # NOQA (as if it had been written there)  #513 (line in Coconut source)

    @do  #515 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #516 (line in Coconut source)
    async def go() -> IO[T.Any]:  #516 (line in Coconut source)
        done = await newEmptyMVar  #517 (line in Coconut source)
        tid = await forkFinally((catch)(throwIO(_First()), handler), _coconut_partial(putMVar, done))  #518 (line in Coconut source)
        await IO(_looking.wait)  #519 (line in Coconut source)
        await throwTo(tid, _Second())  #520 (line in Coconut source)
        return timeout(10 * 10**6, takeMVar(done))  #521 (line in Coconut source)


    ended: T.Any = unIO(go())  #523 (line in Coconut source)
    assert (isinstance)(ended, Just) and (_coconut.isinstance)(ended.x.x, _Second)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_exception_while_a_handler_is_chosen)  #510 (line in Coconut source)


def test_two_exceptions_at_once_in_a_busy_thread() -> None:  #527 (line in Coconut source)
    busy: IO[T.Any] = forever(IO(lambda: sum(range(100))))  #528 (line in Coconut source)
    said = [_throwing_two(busy, False) for _ in range(10)]  #529 (line in Coconut source)
    assert all((x in (["first", "_Second"], ["_Second",]) for x in said))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_two_exceptions_at_once_in_a_busy_thread)  #527 (line in Coconut source)


def test_killing_a_thread_that_is_starting_others() -> None:  #533 (line in Coconut source)
    """Until Python 3.12, the exception could end the new thread, and the old one waited for it."""  #534 (line in Coconut source)

    @do  #536 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #537 (line in Coconut source)
    async def go(_: int) -> IO[T.Any]:  #537 (line in Coconut source)
        done = await newEmptyMVar  #538 (line in Coconut source)
        tid = await forkFinally(forever(forkIO(pure(()))), _coconut_partial(putMVar, done))  #539 (line in Coconut source)
        await threadDelay(2000)  #540 (line in Coconut source)
        await killThread(tid)  #541 (line in Coconut source)
        return timeout(10 * 10**6, takeMVar(done))  #542 (line in Coconut source)


    ended: _coconut.typing.Sequence[T.Any] = [unIO(go(i)) for i in range(100)]  #544 (line in Coconut source)
    assert all(((isinstance)(x, Just) and (isinstance)(x.x.x, ThreadKilled) for x in ended))  #545 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_killing_a_thread_that_is_starting_others)  #533 (line in Coconut source)
