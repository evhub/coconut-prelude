#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x95e212e2

# Compiled with Coconut version 3.4.0-post_dev130
# This file was compiled from ../../prelude-source/tests/test_async_exceptions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for asynchronous exceptions: throwTo, killThread, mask, and the bracket family under them."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev130', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude import do  #11 (line in Coconut source)
from prelude import Left  #11 (line in Coconut source)
from prelude import Right  #11 (line in Coconut source)
from prelude import Just  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import pure  #11 (line in Coconut source)
from prelude import seqM  #11 (line in Coconut source)
from prelude import bind  #11 (line in Coconut source)
from prelude import fmap  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #13 (line in Coconut source)
from prelude.Control.Concurrent import forkFinally  #13 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #13 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #13 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #13 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #13 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #22 (line in Coconut source)
from prelude.Control.Monad import forever  #23 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #23 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #24 (line in Coconut source)
from prelude.Data.IORef import newIORef  #24 (line in Coconut source)
from prelude.Data.IORef import readIORef  #24 (line in Coconut source)
from prelude.System.Timeout import timeout  #25 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #26 (line in Coconut source)
from prelude.Control.Exception import allowInterrupt  #26 (line in Coconut source)
from prelude.Control.Exception import AsyncException  #26 (line in Coconut source)
from prelude.Control.Exception import Handler  #26 (line in Coconut source)
from prelude.Control.Exception import catches  #26 (line in Coconut source)
from prelude.Control.Exception import catch  #26 (line in Coconut source)
from prelude.Control.Exception import try_  #26 (line in Coconut source)
from prelude.Control.Exception import throwTo  #26 (line in Coconut source)
from prelude.Control.Exception import displayException  #26 (line in Coconut source)
from prelude.Control.Exception import mask  #26 (line in Coconut source)
from prelude.Control.Exception import mask_  #26 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #26 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  #26 (line in Coconut source)
from prelude.Control.Exception import interruptible  #26 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #26 (line in Coconut source)
from prelude.Control.Exception import MaskedInterruptible  #26 (line in Coconut source)
from prelude.Control.Exception import MaskedUninterruptible  #26 (line in Coconut source)
from prelude.Control.Exception import bracket  #26 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #26 (line in Coconut source)
from prelude.Control.Exception import finally_  #26 (line in Coconut source)
from prelude.Control.Exception import throwIO  #26 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _record(log: T.List[T.Any], x: T.Any) -> IO:  #51 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: log.append(x) or ())  # NOQA (test log)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #51 (line in Coconut source)


def test_killThread_interrupts_threadDelay() -> None:  #55 (line in Coconut source)
    done = unIO(newEmptyMVar)  #56 (line in Coconut source)
    tid = unIO(forkFinally(threadDelay(10**7), _coconut_partial(putMVar, done)))  #57 (line in Coconut source)
    time.sleep(0.05)  #58 (line in Coconut source)
    start = time.monotonic()  #59 (line in Coconut source)
    unIO(killThread(tid))  #60 (line in Coconut source)
    result = unIO(takeMVar(done))  #61 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ThreadKilled)  #62 (line in Coconut source)
    assert time.monotonic() - start < 1  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_killThread_interrupts_threadDelay)  #55 (line in Coconut source)


def test_forkFinally_result() -> None:  #66 (line in Coconut source)
    done = unIO(newEmptyMVar)  #67 (line in Coconut source)
    unIO(forkFinally(IO(lambda: 42), _coconut_partial(putMVar, done)))  #68 (line in Coconut source)
    assert unIO(takeMVar(done)) == Right(42)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forkFinally_result)  #66 (line in Coconut source)


def test_mask_defers_until_restore() -> None:  #72 (line in Coconut source)
    log: T.List[T.Any] = []  #73 (line in Coconut source)
    started = unIO(newEmptyMVar)  #74 (line in Coconut source)
    done = unIO(newEmptyMVar)  #75 (line in Coconut source)
    body = lambda restore: (  #76 (line in Coconut source)
        (seqM)(  #81 (line in Coconut source)
        (seqM)(  #80 (line in Coconut source)
        (seqM)(  #79 (line in Coconut source)
        (seqM)(  #78 (line in Coconut source)
        putMVar(started, ()),  #77 (line in Coconut source)
        _busy(0.2)),  #78 (line in Coconut source)
        _record(log, "masked part finished")),  #79 (line in Coconut source)
        restore(threadDelay(10**7))),  #80 (line in Coconut source)
        _record(log, "not reached")))  #81 (line in Coconut source)
    tid = unIO(forkFinally(mask(body), _coconut_partial(putMVar, done)))  #83 (line in Coconut source)
    unIO(takeMVar(started))  #84 (line in Coconut source)
    unIO(killThread(tid))  #85 (line in Coconut source)
    result = unIO(takeMVar(done))  #86 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ThreadKilled)  #87 (line in Coconut source)
    assert log == ["masked part finished",]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mask_defers_until_restore)  #72 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _busy(seconds: float) -> IO:  #91 (line in Coconut source)
    """Work that isn't an interruptible operation (an ordinary Python call)."""  #92 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: time.sleep(seconds) or ())  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_busy)  #91 (line in Coconut source)


def _killed_while(masking: _coconut.typing.Callable[[IO], IO], blocking: IO) -> T.List[T.Any]:  #96 (line in Coconut source)
    """Kills a thread blocked in blocking (inside masking), and returns what it logged."""  #97 (line in Coconut source)
    log: T.List[T.Any] = []  #98 (line in Coconut source)
    started = unIO(newEmptyMVar)  #99 (line in Coconut source)
    done = unIO(newEmptyMVar)  #100 (line in Coconut source)
    tid = unIO(  #101 (line in Coconut source)
        forkFinally(  #102 (line in Coconut source)
            masking(  #103 (line in Coconut source)
                (seqM)((seqM)(putMVar(started, ()), blocking), _record(log, "unblocked"))),  #104 (line in Coconut source)
            _coconut_partial(putMVar, done)))  #106 (line in Coconut source)
    unIO(takeMVar(started))  #109 (line in Coconut source)
    unIO(killThread(tid))  #110 (line in Coconut source)
    unIO(takeMVar(done))  #111 (line in Coconut source)
    return log  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_killed_while)  #96 (line in Coconut source)


def test_blocking_operations_are_interruptible() -> None:  #115 (line in Coconut source)
    # as in GHC, a blocked threadDelay, takeMVar, or atomically gets an
    # exception thrown to its thread even inside mask, but not inside
    # uninterruptibleMask
    from prelude.Control.Concurrent.STM import atomically  #119 (line in Coconut source)
    from prelude.Control.Concurrent.STM import retry  #119 (line in Coconut source)
    assert _killed_while(mask_, threadDelay(10**7)) == []  #120 (line in Coconut source)
    assert _killed_while(mask_, (bind)(newEmptyMVar, takeMVar)) == []  #121 (line in Coconut source)
    assert _killed_while(mask_, atomically(retry)) == []  #122 (line in Coconut source)
    assert _killed_while(uninterruptibleMask_, threadDelay(300000)) == ["unblocked",]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocking_operations_are_interruptible)  #115 (line in Coconut source)


def test_bracket_releases_when_killed() -> None:  #126 (line in Coconut source)
    released: T.List[T.Any] = []  #127 (line in Coconut source)
    started = unIO(newEmptyMVar)  #128 (line in Coconut source)
    done = unIO(newEmptyMVar)  #129 (line in Coconut source)
    action = bracket(  #130 (line in Coconut source)
        IO(lambda: "resource"),  #131 (line in Coconut source)
        _coconut_partial(_record, released),  #132 (line in Coconut source)
        lambda _: (seqM)(putMVar(started, ()), threadDelay(10**7)))  #133 (line in Coconut source)
    tid = unIO(forkFinally(action, _coconut_partial(putMVar, done)))  #135 (line in Coconut source)
    unIO(takeMVar(started))  #136 (line in Coconut source)
    unIO(killThread(tid))  #137 (line in Coconut source)
    assert (isinstance)(unIO(takeMVar(done)), Left)  #138 (line in Coconut source)
    assert released == ["resource",]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_releases_when_killed)  #126 (line in Coconut source)


def test_bracket_family_without_exceptions() -> None:  #142 (line in Coconut source)
    log: T.List[T.Any] = []  #143 (line in Coconut source)
    assert unIO(bracket(IO(lambda: 1), _coconut_partial(_record, log), lambda x: IO(lambda: x + 1))) == 2  #144 (line in Coconut source)
    assert unIO(bracketOnError(IO(lambda: 1), _coconut_partial(_record, log), lambda x: IO(lambda: x + 1))) == 2  #145 (line in Coconut source)
    assert unIO(finally_(IO(lambda: 3), _record(log, "finally"))) == 3  #146 (line in Coconut source)
    assert log == [1, "finally"]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_family_without_exceptions)  #142 (line in Coconut source)


def test_masking_state() -> None:  #150 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #151 (line in Coconut source)
    assert unIO(mask_(getMaskingState)) == MaskedInterruptible()  #152 (line in Coconut source)
    assert unIO(uninterruptibleMask_(getMaskingState)) == MaskedUninterruptible()  #153 (line in Coconut source)
    assert unIO(mask(lambda restore: restore(getMaskingState))) == Unmasked()  #154 (line in Coconut source)
    assert unIO(mask_(interruptible(getMaskingState))) == Unmasked()  #155 (line in Coconut source)
    assert unIO(uninterruptibleMask_(mask_(getMaskingState))) == MaskedUninterruptible()  #156 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking_state)  #150 (line in Coconut source)


def test_forked_thread_inherits_mask() -> None:  #160 (line in Coconut source)
    done = unIO(newEmptyMVar)  #161 (line in Coconut source)
    unIO(mask_(forkIO((bind)(getMaskingState, _coconut_partial(putMVar, done)))))  #162 (line in Coconut source)
    assert unIO(takeMVar(done)) == MaskedInterruptible()  #163 (line in Coconut source)
    unmasked = unIO(newEmptyMVar)  #164 (line in Coconut source)
    unIO(  #165 (line in Coconut source)
        mask_(  #166 (line in Coconut source)
            forkIOWithUnmask(lambda unmask: (bind)(unmask(getMaskingState), _coconut_partial(putMVar, unmasked)))))  #167 (line in Coconut source)
    assert unIO(takeMVar(unmasked)) == Unmasked()  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forked_thread_inherits_mask)  #160 (line in Coconut source)


def test_throwTo_a_finishing_thread_is_dropped() -> None:  #173 (line in Coconut source)
    # an exception thrown to a masked thread that finishes without unmasking
    #  never arrives (as in GHC), rather than escaping the thread at its end
    escaped: T.List[T.Any] = []  #176 (line in Coconut source)
    started, release = threading.Event(), threading.Event()  #177 (line in Coconut source)
    old_hook = threading.excepthook  #178 (line in Coconut source)
    threading.excepthook = escaped.append  # NOQA (capturing uncaught thread exceptions)  #179 (line in Coconut source)
    try:  #180 (line in Coconut source)
        tid = unIO(mask_(forkIO(IO(lambda: started.set() or release.wait() and ()))))  #181 (line in Coconut source)
        started.wait()  #182 (line in Coconut source)
        unIO(throwTo(tid, ValueError("too late")))  #183 (line in Coconut source)
        release.set()  #184 (line in Coconut source)
        unIO(waitThread(tid))  #185 (line in Coconut source)
        unIO(throwTo(tid, ValueError("after it finished")))  #186 (line in Coconut source)
    finally:  #187 (line in Coconut source)
        threading.excepthook = old_hook  # NOQA (restoring the hook)  #188 (line in Coconut source)
    assert escaped == []  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwTo_a_finishing_thread_is_dropped)  #173 (line in Coconut source)


def test_throwTo_self_and_catching_BaseExceptions() -> None:  #192 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def _coconut_lambda_0(e: ThreadKilled):  #196 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "caught")  #196 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ThreadKilled": lambda: ThreadKilled})  #193 (line in Coconut source)



    caught = unIO(  #193 (line in Coconut source)
        catch(  #194 (line in Coconut source)
            (bind)(myThreadId, _coconut_complex_partial(throwTo, {1: ThreadKilled()}, 2, ())), _coconut_lambda_0))  #195 (line in Coconut source)
    assert caught == "caught", TYPE_CHECKING or _coconut_assert_msg('caught == "caught"', 'caught', caught)  #199 (line in Coconut source)
    result = unIO(try_(throwIO(KeyboardInterrupt()), KeyboardInterrupt))  #200 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, KeyboardInterrupt)  #201 (line in Coconut source)
    assert (isinstance)(ThreadKilled(), AsyncException) and not (  #202 (line in Coconut source)
        (isinstance)(ThreadKilled(), Exception))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwTo_self_and_catching_BaseExceptions)  #192 (line in Coconut source)


def test_catches_and_displayException() -> None:  #207 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _coconut_lambda_1(e: KeyError):  #209 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "key")  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #208 (line in Coconut source)
        lambda: {"KeyError": lambda: KeyError})  #209 (line in Coconut source)



    @_coconut_tco  #208 (line in Coconut source)
    def _coconut_lambda_2(e: ArithmeticError):  #210 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: "arith")  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #208 (line in Coconut source)
        lambda: {"ArithmeticError": lambda: ArithmeticError})  #210 (line in Coconut source)



    handlers = [  #208 (line in Coconut source)
        Handler(_coconut_lambda_1),  #209 (line in Coconut source)
        Handler(_coconut_lambda_2)]  #210 (line in Coconut source)
    assert unIO(catches(IO(lambda: 1 // 0), handlers)) == "arith"  #212 (line in Coconut source)
    assert unIO(catches(IO(lambda: {}[0]), handlers)) == "key"  #213 (line in Coconut source)
    assert unIO(catches(IO(lambda: 5), handlers)) == 5  #214 (line in Coconut source)
    assert (isinstance)(unIO(try_(catches(IO(lambda: int("x")), handlers))), Left)  #215 (line in Coconut source)
    assert displayException(ValueError("bad value")) == "bad value"  #216 (line in Coconut source)
    assert displayException(ThreadKilled()) == "thread killed"  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catches_and_displayException)  #207 (line in Coconut source)


def test_timeout_stops_the_action() -> None:  #220 (line in Coconut source)
    log: T.List[T.Any] = []  #221 (line in Coconut source)
    start = time.monotonic()  #222 (line in Coconut source)
    assert (  #223 (line in Coconut source)
        unIO(timeout(50000, (seqM)(threadDelay(10**7), _record(log, "not reached"))))  #224 (line in Coconut source)
        == nothing)  #225 (line in Coconut source)
    assert time.monotonic() - start < 1 and log == []  #227 (line in Coconut source)
    assert unIO(timeout(10**6, IO(lambda: 5))) == Just(5)  #228 (line in Coconut source)
    assert unIO(timeout(-1, IO(lambda: 6))) == Just(6)  #229 (line in Coconut source)
    assert unIO(timeout(0, IO(lambda: 7))) == nothing  #230 (line in Coconut source)
    assert unIO(timeout(10**6, timeout(50000, threadDelay(10**6)))) == Just(nothing)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout_stops_the_action)  #220 (line in Coconut source)


def test_async_wait_poll_cancel() -> None:  #234 (line in Coconut source)
    from prelude.Control.Concurrent.Async import async_  #235 (line in Coconut source)
    from prelude.Control.Concurrent.Async import wait  #235 (line in Coconut source)
    from prelude.Control.Concurrent.Async import waitCatch  #235 (line in Coconut source)
    from prelude.Control.Concurrent.Async import poll  #235 (line in Coconut source)
    from prelude.Control.Concurrent.Async import cancel  #235 (line in Coconut source)
    from prelude.Control.Concurrent.Async import AsyncCancelled  #235 (line in Coconut source)
    a = unIO(async_((seqM)(threadDelay(100000), IO(lambda: 42))))  #243 (line in Coconut source)
    assert unIO(poll(a)) == nothing  #244 (line in Coconut source)
    assert unIO(wait(a)) == 42  #245 (line in Coconut source)
    assert unIO(poll(a)) == Just(Right(42))  #246 (line in Coconut source)
    assert unIO(wait(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), a))) == 43  #247 (line in Coconut source)
    failed = unIO(waitCatch(unIO(async_(IO(lambda: 1 // 0)))))  #248 (line in Coconut source)
    assert (isinstance)(failed, Left) and (isinstance)(failed.x, ZeroDivisionError)  #249 (line in Coconut source)
    c = unIO(async_(threadDelay(10**7)))  #250 (line in Coconut source)
    unIO(cancel(c))  #251 (line in Coconut source)
    assert unIO(waitCatch(c)) == Left(AsyncCancelled())  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_async_wait_poll_cancel)  #234 (line in Coconut source)


def test_race_and_concurrently_cancel() -> None:  #255 (line in Coconut source)
    from prelude.Control.Concurrent.Async import race  #256 (line in Coconut source)
    from prelude.Control.Concurrent.Async import concurrently  #256 (line in Coconut source)
    from prelude.Control.Concurrent.Async import withAsync  #256 (line in Coconut source)
    from prelude.Control.Concurrent.Async import wait  #256 (line in Coconut source)
    from prelude.Control.Concurrent.Async import waitAny  #256 (line in Coconut source)
    from prelude.Control.Concurrent.Async import async_  #256 (line in Coconut source)
    log: T.List[T.Any] = []  #264 (line in Coconut source)
    slow = (seqM)(threadDelay(10**7), _record(log, "loser finished"))  #265 (line in Coconut source)
    assert unIO(race(slow, (seqM)(threadDelay(20000), IO(lambda: "fast")))) == Right("fast")  #266 (line in Coconut source)
    start = time.monotonic()  #267 (line in Coconut source)
    assert (isinstance)(unIO(try_(concurrently(IO(lambda: 1 // 0), slow))), Left)  #268 (line in Coconut source)
    assert time.monotonic() - start < 1  #269 (line in Coconut source)
    time.sleep(0.05)  #270 (line in Coconut source)
    assert log == []  #271 (line in Coconut source)
    assert unIO(concurrently(IO(lambda: 1), IO(lambda: 2))) == (1, 2)  #272 (line in Coconut source)
    assert unIO(withAsync(IO(lambda: 3), wait)) == 3  #273 (line in Coconut source)
    assert (  #274 (line in Coconut source)
        unIO(  #275 (line in Coconut source)
            waitAny([  #276 (line in Coconut source)
                    unIO(async_((seqM)(threadDelay(10**6), pure("last")))),  #278 (line in Coconut source)
                    unIO(async_(IO(lambda: "first")))])  #279 (line in Coconut source)
        )[1]  #282 (line in Coconut source)
        == "first")  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_race_and_concurrently_cancel)  #255 (line in Coconut source)


def test_mvar_additions() -> None:  #287 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import newMVar  #288 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import swapMVar  #288 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import withMVar  #288 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import modifyMVar  #288 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import modifyMVar_  #288 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import tryReadMVar  #288 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import isEmptyMVar  #288 (line in Coconut source)
    from prelude.Control.Concurrent.MVar import readMVar  #288 (line in Coconut source)
    m = unIO(newMVar(1))  #298 (line in Coconut source)
    assert unIO(swapMVar(m, 2)) == 1  #299 (line in Coconut source)
    assert unIO(withMVar(m, lambda x: IO(lambda: x * 10))) == 20  #300 (line in Coconut source)
    assert unIO(modifyMVar(m, lambda x: IO(lambda: (x + 1, "result")))) == "result"  #301 (line in Coconut source)
    assert unIO(tryReadMVar(m)) == Just(3)  #302 (line in Coconut source)
    assert (isinstance)(unIO(try_(modifyMVar_(m, lambda _: IO(lambda: 1 // 0)))), Left)  #303 (line in Coconut source)
    assert unIO(readMVar(m)) == 3  # restored after the exception  #304 (line in Coconut source)
    assert not unIO(isEmptyMVar(m))  #305 (line in Coconut source)
    assert unIO(isEmptyMVar(unIO(newEmptyMVar)))  #306 (line in Coconut source)
    assert unIO(tryReadMVar(unIO(newEmptyMVar))) == nothing  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mvar_additions)  #287 (line in Coconut source)


class SlowFinalizer():  #310 (line in Coconut source)
    """Something that takes a while to finalize, in Python code."""  #311 (line in Coconut source)

    def __init__(self, seconds: float) -> None:  #313 (line in Coconut source)
        self.seconds = seconds  # NOQA (initialization)  #314 (line in Coconut source)


    def __del__(self) -> None:  #316 (line in Coconut source)
        deadline = time.monotonic() + self.seconds  #317 (line in Coconut source)
        while time.monotonic() < deadline:  #318 (line in Coconut source)
            time.sleep(0.001)  #319 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #319 (line in Coconut source)

def test_exceptions_that_arrive_in_a_finalizer_are_not_lost() -> None:  #322 (line in Coconut source)
    # Python ignores an exception that's raised in __del__, so the timeout has to be thrown again
    start = time.monotonic()  #324 (line in Coconut source)
    slow = (seqM)(IO(lambda: (const(()))(SlowFinalizer(0.3))), threadDelay(10**7))  #325 (line in Coconut source)
    assert unIO(timeout(50000, slow)) == nothing  #326 (line in Coconut source)
    assert time.monotonic() - start < 5  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_that_arrive_in_a_finalizer_are_not_lost)  #322 (line in Coconut source)


def test_a_timeout_never_arrives_late() -> None:  #330 (line in Coconut source)
    # if the action finishes masked, after its time is up, then the exception is dropped with the timer
    busy = IO(lambda: time.sleep(0.05))  #332 (line in Coconut source)
    assert unIO(mask_((seqM)(timeout(10000, busy), IO.__pure__("done")))) == "done"  #333 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_timeout_never_arrives_late)  #330 (line in Coconut source)


def test_an_exception_never_leaves_a_thread_masked() -> None:  #337 (line in Coconut source)
    # many timeouts at different points of masking and unmasking
    churn = (lambda n: IO(lambda: consume((unIO(mask_(IO.__pure__(0))) for _ in range(n)))))  #339 (line in Coconut source)
    results = [unIO(timeout(100 + 37 * i, churn(10**5))) for i in range(100)]  #340 (line in Coconut source)
    assert results == [nothing,] * 100  #341 (line in Coconut source)
    assert unIO(getMaskingState) == Unmasked()  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_exception_never_leaves_a_thread_masked)  #337 (line in Coconut source)


def test_exceptions_that_python_ignores_are_not_lost(monkeypatch) -> None:  #345 (line in Coconut source)
    # Python ignores exceptions while it warns about a socket that was never closed, unless they're warnings
    warned = threading.Event()  #347 (line in Coconut source)

    def show(*_: T.Any, **_kwargs: T.Any) -> None:  #349 (line in Coconut source)
        warned.set()  #350 (line in Coconut source)
        while True:  #351 (line in Coconut source)
            time.sleep(0.001)  #352 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(show, None, lambda: {"T": lambda: T})  #349 (line in Coconut source)


    monkeypatch.setattr(warnings, "showwarning", show)  #354 (line in Coconut source)
    with warnings.catch_warnings():  #355 (line in Coconut source)
        warnings.simplefilter("always")  #356 (line in Coconut source)
        thread = unIO(forkIO((seqM)(IO(lambda: socket.socket() and ()), threadDelay(10**8))))  #357 (line in Coconut source)
        assert warned.wait(10)  #358 (line in Coconut source)
        unIO(killThread(thread))  #359 (line in Coconut source)
        thread.thread.join(10)  #360 (line in Coconut source)
    assert not thread.thread.is_alive()  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_that_python_ignores_are_not_lost)  #345 (line in Coconut source)


def test_a_caught_exception_does_not_come_back() -> None:  #364 (line in Coconut source)
    caught: T.List[str] = []  #365 (line in Coconut source)

    @_coconut_tco  #367 (line in Coconut source)
    def body(unmask: T.Any) -> T.Any:  #367 (line in Coconut source)
        @_coconut_tco  #368 (line in Coconut source)
        def _coconut_lambda_3(e: ThreadKilled):  #370 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: caught.append(type(e).__name__))  #370 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #368 (line in Coconut source)
            lambda: {"ThreadKilled": lambda: ThreadKilled})  #370 (line in Coconut source)



        wait_once = catch(  #368 (line in Coconut source)
            unmask(threadDelay(10000000)), _coconut_lambda_3)  #369 (line in Coconut source)
        return _coconut_tail_call_of((seqM))((seqM)(replicateM_(20, (seqM)(wait_once, allowInterrupt)), unmask(threadDelay(20000))), IO(  #372 (line in Coconut source)
            lambda: caught.append("done")))  #373 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"T": lambda: T})  #367 (line in Coconut source)


    thread = unIO(forkIOWithUnmask(body))  #376 (line in Coconut source)

    def throw_and_wait(i: int) -> None:  #378 (line in Coconut source)
        unIO(throwTo(thread, ThreadKilled()))  #379 (line in Coconut source)
        while len(caught) <= i:  #380 (line in Coconut source)
            time.sleep(0.0005)  #381 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw_and_wait, None, lambda: {"int": lambda: int})  #378 (line in Coconut source)


    consume(map(throw_and_wait, range(20)))  #383 (line in Coconut source)
    thread.thread.join(10)  #384 (line in Coconut source)
    assert caught == ["ThreadKilled",] * 20 + ["done",]  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_caught_exception_does_not_come_back)  #364 (line in Coconut source)


class _First(Exception):  #388 (line in Coconut source)
    ...  #388 (line in Coconut source)


class _Second(Exception):  #391 (line in Coconut source)
    ...  #391 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _throwing_two(waits: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]], masked: bool) -> T.List[str]:  #394 (line in Coconut source)
    """What a thread that waits, handling each _First, says about two exceptions at once."""  #395 (line in Coconut source)

    @do  #397 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #398 (line in Coconut source)
    async def go() -> IO[T.List[str]]:  #398 (line in Coconut source)
        said = await newIORef([])  #399 (line in Coconut source)
        started = await newEmptyMVar  #400 (line in Coconut source)
        done = await newEmptyMVar  #401 (line in Coconut source)

        @_coconut_tco  #403 (line in Coconut source)
        def say(what: str) -> IO[T.Any]:  #403 (line in Coconut source)
            return _coconut_tail_call_of(modifyIORef)(said, (_coconut_complex_partial(_coconut.operator.add, {1: [what,]}, 2, ())))  #403 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(say, None, lambda: {"str": lambda: str, "IO": lambda: IO, "T": lambda: T})  #403 (line in Coconut source)


        @_coconut_tco  #405 (line in Coconut source)
        def handled(action: IO[T.Any]) -> IO[T.Any]:  #405 (line in Coconut source)
            @_coconut_tco  #406 (line in Coconut source)
            def _coconut_lambda_4(_: _First):  #406 (line in Coconut source)
                return _coconut_tail_call_of((seqM))(say("first"), waits(handled))  #406 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"_First": lambda: _First})  #406 (line in Coconut source)



            return _coconut_tail_call_of((catch))(action, (_coconut_lambda_4))  #406 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(handled, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #405 (line in Coconut source)


        thread = (seqM)(putMVar(started, ()), handled(waits(ident)))  #408 (line in Coconut source)
        tid = await (  #409 (line in Coconut source)
            forkFinally(  #410 (line in Coconut source)
                mask_(thread) if masked else thread,  #411 (line in Coconut source)
                lambda x: (seqM)(say(type(x.x).__name__), putMVar(done, ()))))  #412 (line in Coconut source)
        await takeMVar(started)  #415 (line in Coconut source)
        await threadDelay(20000)  #416 (line in Coconut source)
        await throwTo(tid, _First())  #417 (line in Coconut source)
        await throwTo(tid, _Second())  #418 (line in Coconut source)
        ended = await timeout(10 * 10**6, takeMVar(done))  #419 (line in Coconut source)
        assert ended == Just(())  #420 (line in Coconut source)
        return readIORef(said)  #421 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(go())  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing_two)  #394 (line in Coconut source)


@pytest.mark.parametrize("masked", [False, True])  #426 (line in Coconut source)
@_coconut_lazy_annotated  #427 (line in Coconut source)
def test_two_exceptions_at_once(masked: bool) -> None:  #427 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    def blocked(_: T.Any) -> IO[T.Any]:  #428 (line in Coconut source)
        return _coconut_tail_call_of(threadDelay)(60 * 10**6)  #428 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(blocked, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #428 (line in Coconut source)


    said = [_throwing_two(blocked, masked) for _ in range(10)]  #429 (line in Coconut source)
    # (unless it's masked, the second can come before the first's handler has said anything)
    assert all(  #431 (line in Coconut source)
        (x == ["first", "_Second"] or (not masked and x == ["_Second",]) for x in said))  #432 (line in Coconut source)



@pytest.mark.parametrize("value_first", [False, True])  #436 (line in Coconut source)
@_coconut_lazy_annotated  #437 (line in Coconut source)
def test_whichever_comes_first(value_first: bool) -> None:  #437 (line in Coconut source)
    """A masked thread that already has what it waited for isn't interrupted."""  #438 (line in Coconut source)

    @do  #440 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #441 (line in Coconut source)
    async def go() -> IO[T.Any]:  #441 (line in Coconut source)
        started = await newEmptyMVar  #442 (line in Coconut source)
        box = await newEmptyMVar  #443 (line in Coconut source)
        done = await newEmptyMVar  #444 (line in Coconut source)
        tid = await forkFinally(  #445 (line in Coconut source)
            mask_((bind)((seqM)(putMVar(started, ()), takeMVar(box)), _coconut_partial(putMVar, done))),  #446 (line in Coconut source)
            lambda _: pure(()))  #447 (line in Coconut source)
        await takeMVar(started)  #449 (line in Coconut source)
        await threadDelay(1000)  #450 (line in Coconut source)
        if value_first:  #451 (line in Coconut source)
            await putMVar(box, "value")  #452 (line in Coconut source)
            await throwTo(tid, ThreadKilled())  #453 (line in Coconut source)
        else:  #454 (line in Coconut source)
            await throwTo(tid, ThreadKilled())  #455 (line in Coconut source)
            await putMVar(box, "value")  #456 (line in Coconut source)
        return timeout(5 * 10**6 if value_first else 10**5, takeMVar(done))  #457 (line in Coconut source)

    # (they come right after each other, before the thread has woken up)

    got = [unIO(go()) for _ in range(20)]  #460 (line in Coconut source)
    assert got == [Just("value") if value_first else nothing,] * 20  #461 (line in Coconut source)



_looking = threading.Event()  #464 (line in Coconut source)


def _slow_type() -> T.Any:  #467 (line in Coconut source)
    """What a handler's annotation says, for a while."""  #468 (line in Coconut source)
    _looking.set()  #469 (line in Coconut source)
    end = time.monotonic() + 0.1  #470 (line in Coconut source)
    while time.monotonic() < end:  #471 (line in Coconut source)
        ...  #471 (line in Coconut source)
    return _First  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slow_type)  #467 (line in Coconut source)


def test_an_exception_while_a_handler_is_chosen() -> None:  #475 (line in Coconut source)
    """Looking at annotations ignores errors, but not what another thread throws."""  #476 (line in Coconut source)
    @_coconut_tco  #477 (line in Coconut source)
    def handler(e: T.Any) -> IO[T.Any]:  #477 (line in Coconut source)
        return _coconut_tail_call_of(threadDelay)(60 * 10**6)  #477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #477 (line in Coconut source)


    handler.__annotations__["e"] = "_slow_type()"  # NOQA (as if it had been written there)  #478 (line in Coconut source)

    @do  #480 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #481 (line in Coconut source)
    async def go() -> IO[T.Any]:  #481 (line in Coconut source)
        done = await newEmptyMVar  #482 (line in Coconut source)
        tid = await forkFinally((catch)(throwIO(_First()), handler), _coconut_partial(putMVar, done))  #483 (line in Coconut source)
        await IO(_looking.wait)  #484 (line in Coconut source)
        await throwTo(tid, _Second())  #485 (line in Coconut source)
        return timeout(10 * 10**6, takeMVar(done))  #486 (line in Coconut source)


    ended: T.Any = unIO(go())  #488 (line in Coconut source)
    assert (isinstance)(ended, Just) and (isinstance)(ended.x.x, _Second)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_exception_while_a_handler_is_chosen)  #475 (line in Coconut source)


def test_two_exceptions_at_once_in_a_busy_thread() -> None:  #492 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    def busy(_: T.Any) -> IO[T.Any]:  #493 (line in Coconut source)
        return _coconut_tail_call_of(forever)(IO(lambda: sum(range(100))))  #493 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(busy, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #493 (line in Coconut source)


    said = [_throwing_two(busy, False) for _ in range(10)]  #494 (line in Coconut source)
    assert all((x in (["first", "_Second"], ["_Second",]) for x in said))  #495 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_two_exceptions_at_once_in_a_busy_thread)  #492 (line in Coconut source)
