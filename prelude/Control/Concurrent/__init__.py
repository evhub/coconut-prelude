#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xceccbe0a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Control/Concurrent/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent: threads (Python threads) and communication between
them (MVars and Chans; see Control.Concurrent.MVar and .Chan).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import os as _os  #7 (line in Coconut source)
import select as _select  #8 (line in Coconut source)
import sys as _sys  #9 (line in Coconut source)
import threading as _threading  #10 (line in Coconut source)
import time as _time  #11 (line in Coconut source)

from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.classes import seqM  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import Unmasked  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import MaskingState  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import mask  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import try_  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import throwTo  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import _run_thread  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Mem.Weak import Weak  #28 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #29 (line in Coconut source)
from prelude.base.masking import _masked  #29 (line in Coconut source)
from prelude.base.masking import _wait_for_start  #29 (line in Coconut source)
from prelude.base.masking import _wait_until  #29 (line in Coconut source)
from prelude.base.masking import _with_mask  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Control.Concurrent.Chan import dupChan  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Control.Concurrent.Chan import getChanContents  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeList2Chan  # NOQA (re-exported)  #42 (line in Coconut source)


class ThreadId():  #45 (line in Coconut source)
    """
    data ThreadId
    """  #48 (line in Coconut source)
    __slots__ = ("thread",)  #49 (line in Coconut source)

    def __init__(self, thread: _threading.Thread) -> None:  #51 (line in Coconut source)
        self.thread = thread  # NOQA (initialization)  #52 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #54 (line in Coconut source)
        return (isinstance)(other, ThreadId) and self.thread is other.thread  # type: ignore  #55 (line in Coconut source)


    def __hash__(self) -> int:  #57 (line in Coconut source)
        return hash(self.thread)  #57 (line in Coconut source)

# (by identity, since the numbers of threads that have ended are reused)

    def __lt__(self, other: ThreadId) -> bool:  #60 (line in Coconut source)
        return id(self.thread) < id(other.thread)  #60 (line in Coconut source)

    def __le__(self, other: ThreadId) -> bool:  #61 (line in Coconut source)
        return id(self.thread) <= id(other.thread)  #61 (line in Coconut source)

    def __gt__(self, other: ThreadId) -> bool:  #62 (line in Coconut source)
        return id(self.thread) > id(other.thread)  #62 (line in Coconut source)

    def __ge__(self, other: ThreadId) -> bool:  #63 (line in Coconut source)
        return id(self.thread) >= id(other.thread)  #63 (line in Coconut source)


    def __repr__(self) -> str:  #65 (line in Coconut source)
        return "ThreadId " + str(self.thread.ident)  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #65 (line in Coconut source)

def _fork(action: T.Any) -> ThreadId:  #68 (line in Coconut source)
    thread = _threading.Thread(target=_coconut_partial(_run_thread, unIO(getMaskingState), action), daemon=True)  #69 (line in Coconut source)
    thread.start()  #70 (line in Coconut source)
    _wait_for_start(thread)  #71 (line in Coconut source)
    return ThreadId(thread)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fork)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def forkIO(action: IO[T.Any]) -> IO[ThreadId]:  #75 (line in Coconut source)
    """
    forkIO :: IO () -> IO ThreadId
    -- runs action in a new (daemon) thread, which starts with this thread's
    --  masking state; a thread that's killed (with killThread) ends quietly
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fork(action))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkIO)  #75 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def forkFinally(action: IO[_coconut_typevar_A_0], finalizer: _coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0]], IO[T.Any]]) -> IO[ThreadId]:  #84 (line in Coconut source)
    """
    forkFinally :: IO a -> (Either SomeException a -> IO ()) -> IO ThreadId
    -- forks action, then runs finalizer on its result or the exception that
    --  ended it (even ThreadKilled)
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: forkIO((bind)(try_(restore(action), BaseException), finalizer)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkFinally)  #84 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def forkIOWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]]) -> IO[ThreadId]:  #93 (line in Coconut source)
    """
    forkIOWithUnmask :: ((forall a . IO a -> IO a) -> IO ()) -> IO ThreadId
    -- forks body, passing it a function that runs an action unmasked
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(forkIO)(body(lambda action: IO(lambda: _with_mask(Unmasked(), lambda: unIO(action)))))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkIOWithUnmask)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def killThread(tid: ThreadId) -> IO[Unit]:  #101 (line in Coconut source)
    """
    killThread :: ThreadId -> IO ()
    -- throws ThreadKilled to the thread
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(throwTo)(tid, ThreadKilled())  #106 (line in Coconut source)


#: myThreadId :: IO ThreadId
if not TYPE_CHECKING: _coconut_lazy_annotate_def(killThread)  #101 (line in Coconut source)


myThreadId: IO[ThreadId] = IO(lambda: ThreadId(_threading.current_thread()))  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)


def _nap(left: float) -> None:  #113 (line in Coconut source)
    """One step of _sleep_until, with left seconds to go."""  #114 (line in Coconut source)
    _interruptible_point()  #115 (line in Coconut source)
    _time.sleep(min(left, 0.01))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nap)  #113 (line in Coconut source)


def _sleep_until(deadline: float) -> None:  #119 (line in Coconut source)
    """Sleeps in short steps, so that an exception thrown to the thread arrives promptly."""  #120 (line in Coconut source)
    ((  #121 (line in Coconut source)
        consume)(  #125 (line in Coconut source)
        (map)(_nap,  #124 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()),  #123 (line in Coconut source)
        (deadline - _time.monotonic() for _ in count())))))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sleep_until)  #119 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def threadDelay(microseconds: int) -> IO[Unit]:  #129 (line in Coconut source)
    """
    threadDelay :: Int -> IO ()
    -- interruptible by throwTo and killThread (even inside mask), as in GHC
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sleep_until(_time.monotonic() + microseconds / 10**6) or ())  #134 (line in Coconut source)


#: yield :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadDelay)  #129 (line in Coconut source)


yield_: IO[Unit] = IO(lambda: _time.sleep(0) or ())  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def waitThread(tid: ThreadId) -> IO[Unit]:  #141 (line in Coconut source)
    """
    waitThread :: ThreadId -> IO ()
    -- waits for a thread to finish (not in Haskell, where you'd use an MVar)
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(  #146 (line in Coconut source)
        lambda: _wait_until(lambda: tid.thread.join(0.05), lambda: not tid.thread.is_alive(), BlockedIndefinitelyOnMVar)  #147 (line in Coconut source)
        ) or ())  #148 (line in Coconut source)


# Capabilities and OS threads (every Python thread is an OS thread, and
# the OS decides where it runs):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitThread)  #141 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def forkOn(_: int, action: IO[T.Any]) -> IO[ThreadId]:  #155 (line in Coconut source)
    """
    forkOn :: Int -> IO () -> IO ThreadId
    -- the same as forkIO, since the OS picks the processor
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(forkIO)(action)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkOn)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def forkOnWithUnmask(_: int, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]]) -> IO[ThreadId]:  #163 (line in Coconut source)
    """
    forkOnWithUnmask :: Int -> ((forall a . IO a -> IO a) -> IO ()) -> IO ThreadId
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(forkIOWithUnmask)(body)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkOnWithUnmask)  #163 (line in Coconut source)


forkOS = forkIO  #170 (line in Coconut source)
forkOSWithUnmask = forkIOWithUnmask  #171 (line in Coconut source)

rtsSupportsBoundThreads: bool = True  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)

#: isCurrentThreadBound :: IO Bool
isCurrentThreadBound: IO[bool] = IO.__pure__(True)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #179 (line in Coconut source)

def runInBoundThread(action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #179 (line in Coconut source)
    """
    runInBoundThread :: IO a -> IO a
    """  #182 (line in Coconut source)
    return action  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInBoundThread)  #179 (line in Coconut source)


runInUnboundThread = runInBoundThread  #186 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _gil_enabled() -> bool:  #189 (line in Coconut source)
    return _coconut_tail_call_of(getattr(_sys, "_is_gil_enabled", lambda: True))()  #189 (line in Coconut source)


#: getNumCapabilities :: IO Int
#: -- how many threads can run Python code at once: 1, unless Python was
#: --  built without its global lock (there's no setNumCapabilities)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gil_enabled)  #189 (line in Coconut source)


getNumCapabilities: IO[int] = IO(lambda: 1 if _gil_enabled() else _os.cpu_count() or 1)  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def threadCapability(tid: ThreadId) -> IO[(_coconut.typing.Tuple[int, bool])]:  #198 (line in Coconut source)
    """
    threadCapability :: ThreadId -> IO (Int, Bool)
    -- which capability a thread is on (always 0), and whether it's pinned there
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)((0, False))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadCapability)  #198 (line in Coconut source)


def _wait_for_fd(reading: T.List[T.Any], writing: T.List[T.Any]) -> Unit:  #206 (line in Coconut source)
    while not any(_select.select(reading, writing, [], 0.05)):  #207 (line in Coconut source)
        _interruptible_point()  #208 (line in Coconut source)
    return ()  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_fd)  #206 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def threadWaitRead(fd: T.Any) -> IO[Unit]:  #212 (line in Coconut source)
    """
    threadWaitRead :: Fd -> IO ()
    -- waits until fd (a file descriptor, socket, or pipe) has something to read
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_fd([fd,], []))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitRead)  #212 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def threadWaitWrite(fd: T.Any) -> IO[Unit]:  #220 (line in Coconut source)
    """
    threadWaitWrite :: Fd -> IO ()
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_fd([], [fd,]))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitWrite)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def mkWeakThreadId(tid: ThreadId) -> IO[Weak[ThreadId]]:  #227 (line in Coconut source)
    """
    mkWeakThreadId :: ThreadId -> IO (Weak ThreadId)
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Weak(tid.thread, ThreadId, nothing))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakThreadId)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _wait_in_stm(wait: IO[Unit]) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #234 (line in Coconut source)
    """A transaction that retries until wait is done, and an action to stop waiting."""  #235 (line in Coconut source)
    from prelude.Control.Monad.STM import newTVarIO  #236 (line in Coconut source)
    from prelude.Control.Monad.STM import readTVar  #236 (line in Coconut source)
    from prelude.Control.Monad.STM import writeTVar  #236 (line in Coconut source)
    from prelude.Control.Monad.STM import atomically  #236 (line in Coconut source)
    from prelude.Control.Monad.STM import check  #236 (line in Coconut source)
    from prelude.Control.Monad.STM import STM  #236 (line in Coconut source)

    @do  #238 (line in Coconut source)
    async def start() -> IO[(_coconut.typing.Tuple[STM[Unit], IO[Unit]])]:  #239 (line in Coconut source)
        ready = await newTVarIO(False)  #240 (line in Coconut source)
        tid = await forkIO((seqM)(wait, atomically(writeTVar(ready, True))))  #241 (line in Coconut source)
        return IO.__pure__(((bind)(readTVar(ready), check), killThread(tid)))  #242 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"IO": lambda: IO, "_coconut": lambda: _coconut, "STM": lambda: STM, "Unit": lambda: Unit})  #238 (line in Coconut source)


    return _coconut_tail_call_of(start)()  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_in_stm)  #234 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def threadWaitReadSTM(fd: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #247 (line in Coconut source)
    """
    threadWaitReadSTM :: Fd -> IO (STM (), IO ())
    -- starts waiting for fd to have something to read, and gives a
    --  transaction that retries until it does, and an action to stop waiting
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_wait_in_stm)(threadWaitRead(fd))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitReadSTM)  #247 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def threadWaitWriteSTM(fd: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #256 (line in Coconut source)
    """
    threadWaitWriteSTM :: Fd -> IO (STM (), IO ())
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(_wait_in_stm)(threadWaitWrite(fd))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitWriteSTM)  #256 (line in Coconut source)


__all__ = [  #263 (line in Coconut source)
    "ThreadId",  #264 (line in Coconut source)
    "forkIO",  #265 (line in Coconut source)
    "forkFinally",  #266 (line in Coconut source)
    "forkIOWithUnmask",  #267 (line in Coconut source)
    "killThread",  #268 (line in Coconut source)
    "throwTo",  #269 (line in Coconut source)
    "myThreadId",  #270 (line in Coconut source)
    "threadDelay",  #271 (line in Coconut source)
    "yield_",  #272 (line in Coconut source)
    "waitThread",  #273 (line in Coconut source)
    "MVar",  #274 (line in Coconut source)
    "newMVar",  #275 (line in Coconut source)
    "newEmptyMVar",  #276 (line in Coconut source)
    "takeMVar",  #277 (line in Coconut source)
    "putMVar",  #278 (line in Coconut source)
    "readMVar",  #279 (line in Coconut source)
    "modifyMVar_",  #280 (line in Coconut source)
    "modifyMVar",  #281 (line in Coconut source)
    "tryTakeMVar",  #282 (line in Coconut source)
    "tryPutMVar",  #283 (line in Coconut source)
    "Chan",  #284 (line in Coconut source)
    "newChan",  #285 (line in Coconut source)
    "writeChan",  #286 (line in Coconut source)
    "readChan",  #287 (line in Coconut source)
    "dupChan",  #288 (line in Coconut source)
    "getChanContents",  #289 (line in Coconut source)
    "writeList2Chan",  #290 (line in Coconut source)
    "forkOn",  #291 (line in Coconut source)
    "forkOnWithUnmask",  #292 (line in Coconut source)
    "forkOS",  #293 (line in Coconut source)
    "forkOSWithUnmask",  #294 (line in Coconut source)
    "rtsSupportsBoundThreads",  #295 (line in Coconut source)
    "isCurrentThreadBound",  #296 (line in Coconut source)
    "runInBoundThread",  #297 (line in Coconut source)
    "runInUnboundThread",  #298 (line in Coconut source)
    "getNumCapabilities",  #299 (line in Coconut source)
    "threadCapability",  #300 (line in Coconut source)
    "threadWaitRead",  #301 (line in Coconut source)
    "threadWaitWrite",  #302 (line in Coconut source)
    "mkWeakThreadId",  #303 (line in Coconut source)
    "threadWaitReadSTM",  #304 (line in Coconut source)
    "threadWaitWriteSTM"]  #305 (line in Coconut source)
