#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x267399bb

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../prelude-source/Control/Concurrent/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent: threads (Python threads) and communication between
them (MVars and Chans; see Control.Concurrent.MVar and .Chan).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import threading as _threading  #7 (line in Coconut source)
import time as _time  #8 (line in Coconut source)

from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import Unmasked  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import MaskingState  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import mask  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import try_  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import throwTo  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import _run_thread  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #24 (line in Coconut source)
from prelude.base.masking import _masked  #24 (line in Coconut source)
from prelude.base.masking import _wait_for_start  #24 (line in Coconut source)
from prelude.base.masking import _wait_until  #24 (line in Coconut source)
from prelude.base.masking import _with_mask  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Concurrent.Chan import dupChan  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Concurrent.Chan import getChanContents  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeList2Chan  # NOQA (re-exported)  #37 (line in Coconut source)


class ThreadId():  #40 (line in Coconut source)
    """
    data ThreadId
    """  #43 (line in Coconut source)
    __slots__ = ("thread",)  #44 (line in Coconut source)

    def __init__(self, thread: _threading.Thread) -> None:  #46 (line in Coconut source)
        self.thread = thread  # NOQA (initialization)  #47 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #49 (line in Coconut source)
        return (isinstance)(other, ThreadId) and self.thread is other.thread  # type: ignore  #50 (line in Coconut source)


    def __hash__(self) -> int:  #52 (line in Coconut source)
        return hash(self.thread)  #52 (line in Coconut source)


    def __repr__(self) -> str:  #54 (line in Coconut source)
        return "ThreadId " + str(self.thread.ident)  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def _fork(action: T.Any) -> ThreadId:  #57 (line in Coconut source)
    thread = _threading.Thread(target=_coconut_partial(_run_thread, unIO(getMaskingState), action), daemon=True)  #58 (line in Coconut source)
    thread.start()  #59 (line in Coconut source)
    _wait_for_start(thread)  #60 (line in Coconut source)
    return _coconut_tail_call_of(ThreadId)(thread)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fork)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def forkIO(action: IO[T.Any]) -> IO[ThreadId]:  #64 (line in Coconut source)
    """
    forkIO :: IO () -> IO ThreadId
    -- runs action in a new (daemon) thread, which starts with this thread's
    --  masking state; a thread that's killed (with killThread) ends quietly
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fork(action))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkIO)  #64 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def forkFinally(action: IO[_coconut_typevar_A_0], finalizer: _coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0]], IO[T.Any]]) -> IO[ThreadId]:  #73 (line in Coconut source)
    """
    forkFinally :: IO a -> (Either SomeException a -> IO ()) -> IO ThreadId
    -- forks action, then runs finalizer on its result or the exception that
    --  ended it (even ThreadKilled)
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: forkIO((bind)(try_(restore(action), BaseException), finalizer)))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkFinally)  #73 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def forkIOWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]]) -> IO[ThreadId]:  #82 (line in Coconut source)
    """
    forkIOWithUnmask :: ((forall a . IO a -> IO a) -> IO ()) -> IO ThreadId
    -- forks body, passing it a function that runs an action unmasked
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(forkIO)(body(lambda action: IO(lambda: _with_mask(Unmasked(), lambda: unIO(action)))))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkIOWithUnmask)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def killThread(tid: ThreadId) -> IO[Unit]:  #90 (line in Coconut source)
    """
    killThread :: ThreadId -> IO ()
    -- throws ThreadKilled to the thread
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(throwTo)(tid, ThreadKilled())  #95 (line in Coconut source)


#: myThreadId :: IO ThreadId
if not TYPE_CHECKING: _coconut_lazy_annotate_def(killThread)  #90 (line in Coconut source)


myThreadId: IO[ThreadId] = IO(lambda: ThreadId(_threading.current_thread()))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


def _nap(left: float) -> None:  #102 (line in Coconut source)
    """One step of _sleep_until, with left seconds to go."""  #103 (line in Coconut source)
    _interruptible_point()  #104 (line in Coconut source)
    _time.sleep(min(left, 0.01))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nap)  #102 (line in Coconut source)


def _sleep_until(deadline: float) -> None:  #108 (line in Coconut source)
    """Sleeps in short steps, so that an exception thrown to the thread arrives promptly."""  #109 (line in Coconut source)
    ((consume)((map)(_nap, (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), (deadline - _time.monotonic() for _ in count())))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sleep_until)  #108 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def threadDelay(microseconds: int) -> IO[Unit]:  #118 (line in Coconut source)
    """
    threadDelay :: Int -> IO ()
    -- interruptible by throwTo and killThread (even inside mask), as in GHC
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sleep_until(_time.monotonic() + microseconds / 10**6) or ())  #123 (line in Coconut source)


#: yield :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadDelay)  #118 (line in Coconut source)


yield_: IO[Unit] = IO(lambda: _time.sleep(0) or ())  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def waitThread(tid: ThreadId) -> IO[Unit]:  #130 (line in Coconut source)
    """
    waitThread :: ThreadId -> IO ()
    -- waits for a thread to finish (not in Haskell, where you'd use an MVar)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: _wait_until(lambda: tid.thread.join(0.05), lambda: not tid.thread.is_alive(), BlockedIndefinitelyOnMVar)) or ())  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitThread)  #130 (line in Coconut source)


__all__ = ["ThreadId", "forkIO", "forkFinally", "forkIOWithUnmask", "killThread", "throwTo", "myThreadId", "threadDelay", "yield_", "waitThread", "MVar", "newMVar", "newEmptyMVar", "takeMVar", "putMVar", "readMVar", "modifyMVar_", "modifyMVar", "tryTakeMVar", "tryPutMVar", "Chan", "newChan", "writeChan", "readChan", "dupChan", "getChanContents", "writeList2Chan"]  #140 (line in Coconut source)
