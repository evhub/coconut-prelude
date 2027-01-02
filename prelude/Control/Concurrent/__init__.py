#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd603840a

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import os as _os  #7 (line in Coconut source)
import select as _select  #8 (line in Coconut source)
import sys as _sys  #9 (line in Coconut source)
import threading as _threading  #10 (line in Coconut source)
import time as _time  #11 (line in Coconut source)

from prelude.base.windows import can_read  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import unIO  #15 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import seqM  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #18 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #18 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  #18 (line in Coconut source)
from prelude.Control.Exception import mask  #18 (line in Coconut source)
from prelude.Control.Exception import try_  #18 (line in Coconut source)
from prelude.Control.Exception import throwTo  #18 (line in Coconut source)
from prelude.Control.Exception import _run_thread  #18 (line in Coconut source)
from prelude.Control.Exception import _running_with_mask  #18 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #18 (line in Coconut source)
from prelude.System.Mem.Weak import Weak  #29 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #30 (line in Coconut source)
from prelude.base.masking import _masked  #30 (line in Coconut source)
from prelude.base.masking import _start  #30 (line in Coconut source)
from prelude.base.masking import _wait_for_start  #30 (line in Coconut source)
from prelude.base.masking import _wait_until  #30 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #49 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #49 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #49 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #49 (line in Coconut source)
from prelude.Control.Concurrent.Chan import dupChan  #49 (line in Coconut source)
from prelude.Control.Concurrent.Chan import getChanContents  #49 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeList2Chan  #49 (line in Coconut source)


class ThreadId():  #60 (line in Coconut source)
    """
    data ThreadId
    """  #63 (line in Coconut source)
    __slots__ = ("thread",)  #64 (line in Coconut source)

    def __init__(self, thread: _threading.Thread) -> None:  #66 (line in Coconut source)
        self.thread = thread  # NOQA (initialization)  #67 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #69 (line in Coconut source)
        return (_coconut.isinstance)(other, ThreadId) and self.thread == other.thread  # type: ignore  #70 (line in Coconut source)


    def __hash__(self) -> int:  #72 (line in Coconut source)
        return hash(self.thread)  #72 (line in Coconut source)

    # (by identity, since the numbers of threads that have ended are reused)

    def __lt__(self, other: ThreadId) -> bool:  #75 (line in Coconut source)
        return id(self.thread) < id(other.thread)  #75 (line in Coconut source)

    def __le__(self, other: ThreadId) -> bool:  #76 (line in Coconut source)
        return id(self.thread) <= id(other.thread)  #76 (line in Coconut source)

    def __gt__(self, other: ThreadId) -> bool:  #77 (line in Coconut source)
        return id(self.thread) > id(other.thread)  #77 (line in Coconut source)

    def __ge__(self, other: ThreadId) -> bool:  #78 (line in Coconut source)
        return id(self.thread) >= id(other.thread)  #78 (line in Coconut source)


    def __repr__(self) -> str:  #80 (line in Coconut source)
        return "ThreadId " + str(self.thread.ident)  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #80 (line in Coconut source)

def _fork(action: T.Any) -> ThreadId:  #83 (line in Coconut source)
    thread = _threading.Thread(  #84 (line in Coconut source)
        target=_coconut_partial(_run_thread, unIO(getMaskingState), action), daemon=True)  #85 (line in Coconut source)
    _start(thread)  #87 (line in Coconut source)
    _wait_for_start(thread)  #88 (line in Coconut source)
    return ThreadId(thread)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fork)  #83 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def forkIO(action: IO[T.Any]) -> IO[ThreadId]:  #92 (line in Coconut source)
    """
    forkIO :: IO () -> IO ThreadId
    -- runs action in a new (daemon) thread, which starts with this thread's
    --  masking state; a thread that's killed (with killThread) ends quietly
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_fork, action))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkIO)  #92 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def forkFinally(  #101 (line in Coconut source)
    action: IO[_coconut_typevar_A_0],  #102 (line in Coconut source)
    finalizer: _coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0]], IO[T.Any]]  #103 (line in Coconut source)
    ) -> IO[ThreadId]:  #104 (line in Coconut source)
    """
    forkFinally :: IO a -> (Either SomeException a -> IO ()) -> IO ThreadId
    -- forks action, then runs finalizer on its result or the exception that
    --  ended it (even ThreadKilled)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: forkIO((bind)(try_(restore(action), BaseException), finalizer)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkFinally)  #101 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def forkIOWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]]) -> IO[ThreadId]:  #113 (line in Coconut source)
    """
    forkIOWithUnmask :: ((forall a . IO a -> IO a) -> IO ()) -> IO ThreadId
    -- forks body, passing it a function that runs an action unmasked
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(forkIO)(body(lambda action: IO(_coconut_partial(_running_with_mask, Unmasked(), action))))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkIOWithUnmask)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def killThread(tid: ThreadId) -> IO[Unit]:  #121 (line in Coconut source)
    """
    killThread :: ThreadId -> IO ()
    -- throws ThreadKilled to the thread
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(throwTo)(tid, ThreadKilled())  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killThread)  #121 (line in Coconut source)


def _my_thread_id() -> ThreadId:  #129 (line in Coconut source)
    return ThreadId(_threading.current_thread())  #129 (line in Coconut source)


#: myThreadId :: IO ThreadId
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_my_thread_id)  #129 (line in Coconut source)


myThreadId: IO[ThreadId] = IO(_my_thread_id)  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)


def _nap(left: float) -> None:  #136 (line in Coconut source)
    """One step of _sleep_until, with left seconds to go."""  #137 (line in Coconut source)
    _interruptible_point()  #138 (line in Coconut source)
    _time.sleep(min(left, 0.01))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nap)  #136 (line in Coconut source)


def _sleep_until(deadline: float) -> None:  #142 (line in Coconut source)
    """Sleeps in short steps, so that an exception thrown to the thread arrives promptly."""  #143 (line in Coconut source)
    ((  #144 (line in Coconut source)
        consume)(  #148 (line in Coconut source)
        (map)(_nap,  #147 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()),  #146 (line in Coconut source)
        (deadline - _time.monotonic() for _ in count())))))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sleep_until)  #142 (line in Coconut source)


def _delay(microseconds: int) -> Unit:  #152 (line in Coconut source)
    return _sleep_until(_time.monotonic() + microseconds / 10**6) or ()  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delay)  #152 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def threadDelay(microseconds: int) -> IO[Unit]:  #156 (line in Coconut source)
    """
    threadDelay :: Int -> IO ()
    -- interruptible by throwTo and killThread (even inside mask), as in GHC
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_delay, microseconds))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadDelay)  #156 (line in Coconut source)


def _yield() -> Unit:  #164 (line in Coconut source)
    return _time.sleep(0) or ()  #164 (line in Coconut source)


#: yield :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield)  #164 (line in Coconut source)


yield_: IO[Unit] = IO(_yield)  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)


def _wait_for_thread(tid: ThreadId) -> Unit:  #171 (line in Coconut source)
    return _masked(  #172 (line in Coconut source)
        lambda: _wait_until(  #173 (line in Coconut source)
            lambda: tid.thread.join(0.05),  #174 (line in Coconut source)
            lambda: not tid.thread.is_alive(),  #175 (line in Coconut source)
            BlockedIndefinitelyOnMVar)  #176 (line in Coconut source)
        ) or ()  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_thread)  #171 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def waitThread(tid: ThreadId) -> IO[Unit]:  #181 (line in Coconut source)
    """
    waitThread :: ThreadId -> IO ()
    -- waits for a thread to finish (not in Haskell, where you'd use an MVar)
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_wait_for_thread, tid))  #186 (line in Coconut source)


# Capabilities and OS threads (every Python thread is an OS thread, and
# the OS decides where it runs):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitThread)  #181 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def forkOn(_: int, action: IO[T.Any]) -> IO[ThreadId]:  #193 (line in Coconut source)
    """
    forkOn :: Int -> IO () -> IO ThreadId
    -- the same as forkIO, since the OS picks the processor
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(forkIO)(action)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkOn)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def forkOnWithUnmask(_: int, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]]) -> IO[ThreadId]:  #201 (line in Coconut source)
    """
    forkOnWithUnmask :: Int -> ((forall a . IO a -> IO a) -> IO ()) -> IO ThreadId
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(forkIOWithUnmask)(body)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkOnWithUnmask)  #201 (line in Coconut source)


forkOS = forkIO  #208 (line in Coconut source)
forkOSWithUnmask = forkIOWithUnmask  #209 (line in Coconut source)

rtsSupportsBoundThreads: bool = True  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)

#: isCurrentThreadBound :: IO Bool
isCurrentThreadBound: IO[bool] = IO.__pure__(True)  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #217 (line in Coconut source)

def runInBoundThread(action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #217 (line in Coconut source)
    """
    runInBoundThread :: IO a -> IO a
    """  #220 (line in Coconut source)
    return action  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInBoundThread)  #217 (line in Coconut source)


runInUnboundThread = runInBoundThread  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _gil_enabled() -> bool:  #227 (line in Coconut source)
    return _coconut_tail_call_of(getattr(_sys, "_is_gil_enabled", lambda: True))()  #227 (line in Coconut source)


#: getNumCapabilities :: IO Int
#: -- how many threads can run Python code at once: 1, unless Python was
#: --  built without its global lock (there's no setNumCapabilities)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gil_enabled)  #227 (line in Coconut source)


getNumCapabilities: IO[int] = IO(lambda: 1 if _gil_enabled() else _os.cpu_count() or 1)  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def threadCapability(tid: ThreadId) -> IO[(_coconut.typing.Tuple[int, bool])]:  #236 (line in Coconut source)
    """
    threadCapability :: ThreadId -> IO (Int, Bool)
    -- which capability a thread is on (always 0), and whether it's pinned there
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)((0, False))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadCapability)  #236 (line in Coconut source)


def _wait_for_fd(reading: T.List[T.Any], writing: T.List[T.Any]) -> Unit:  #244 (line in Coconut source)
    while not _is_ready(reading, writing):  #245 (line in Coconut source)
        _interruptible_point()  #246 (line in Coconut source)
    return ()  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_fd)  #244 (line in Coconut source)


def _is_ready(reading: T.List[T.Any], writing: T.List[T.Any]) -> bool:  #250 (line in Coconut source)
    try:  #251 (line in Coconut source)
        return any(_select.select(reading, writing, [], 0.05))  #252 (line in Coconut source)
    except OSError:  #253 (line in Coconut source)
        if _os.name != "nt":  #254 (line in Coconut source)
            raise  #255 (line in Coconut source)
    # (it isn't a socket, which is all that select takes on Windows; what can
    #  be written to there always says that it's ready)
    return bool(writing) or all(  #258 (line in Coconut source)
        (can_read(fd if (_coconut.isinstance)(fd, int) else fd.fileno(), 0.05) for fd in reading))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ready)  #250 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def threadWaitRead(fd: T.Any) -> IO[Unit]:  #263 (line in Coconut source)
    """
    threadWaitRead :: Fd -> IO ()
    -- waits until fd (a file descriptor, socket, or pipe) has something to read
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_fd([fd,], []))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitRead)  #263 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def threadWaitWrite(fd: T.Any) -> IO[Unit]:  #271 (line in Coconut source)
    """
    threadWaitWrite :: Fd -> IO ()
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_fd([], [fd,]))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitWrite)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def mkWeakThreadId(tid: ThreadId) -> IO[Weak[ThreadId]]:  #278 (line in Coconut source)
    """
    mkWeakThreadId :: ThreadId -> IO (Weak ThreadId)
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Weak(tid.thread, ThreadId, nothing))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakThreadId)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _wait_in_stm(wait: IO[Unit]) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #285 (line in Coconut source)
    """A transaction that retries until wait is done, and an action to stop waiting."""  #286 (line in Coconut source)
    from prelude.Control.Monad.STM import newTVarIO  #287 (line in Coconut source)
    from prelude.Control.Monad.STM import readTVar  #287 (line in Coconut source)
    from prelude.Control.Monad.STM import writeTVar  #287 (line in Coconut source)
    from prelude.Control.Monad.STM import atomically  #287 (line in Coconut source)
    from prelude.Control.Monad.STM import check  #287 (line in Coconut source)
    from prelude.Control.Monad.STM import STM  #287 (line in Coconut source)

    @do  #296 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "STM": lambda: not TYPE_CHECKING and STM, "Unit": lambda: not TYPE_CHECKING and Unit})  #297 (line in Coconut source)
    async def start() -> IO[(_coconut.typing.Tuple[STM[Unit], IO[Unit]])]:  #297 (line in Coconut source)
        ready = await newTVarIO(False)  #298 (line in Coconut source)
        tid = await forkIO((seqM)(wait, atomically(writeTVar(ready, True))))  #299 (line in Coconut source)
        return IO.__pure__(((bind)(readTVar(ready), check), killThread(tid)))  #300 (line in Coconut source)


    return _coconut_tail_call_of(start)()  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_in_stm)  #285 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def threadWaitReadSTM(fd: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #305 (line in Coconut source)
    """
    threadWaitReadSTM :: Fd -> IO (STM (), IO ())
    -- starts waiting for fd to have something to read, and gives a
    --  transaction that retries until it does, and an action to stop waiting
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_wait_in_stm)(threadWaitRead(fd))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitReadSTM)  #305 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def threadWaitWriteSTM(fd: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #314 (line in Coconut source)
    """
    threadWaitWriteSTM :: Fd -> IO (STM (), IO ())
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(_wait_in_stm)(threadWaitWrite(fd))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitWriteSTM)  #314 (line in Coconut source)


__all__ = [  #321 (line in Coconut source)
    "ThreadId",  #322 (line in Coconut source)
    "forkIO",  #323 (line in Coconut source)
    "forkFinally",  #324 (line in Coconut source)
    "forkIOWithUnmask",  #325 (line in Coconut source)
    "killThread",  #326 (line in Coconut source)
    "throwTo",  #327 (line in Coconut source)
    "myThreadId",  #328 (line in Coconut source)
    "threadDelay",  #329 (line in Coconut source)
    "yield_",  #330 (line in Coconut source)
    "waitThread",  #331 (line in Coconut source)
    "MVar",  #332 (line in Coconut source)
    "newMVar",  #333 (line in Coconut source)
    "newEmptyMVar",  #334 (line in Coconut source)
    "takeMVar",  #335 (line in Coconut source)
    "putMVar",  #336 (line in Coconut source)
    "readMVar",  #337 (line in Coconut source)
    "modifyMVar_",  #338 (line in Coconut source)
    "modifyMVar",  #339 (line in Coconut source)
    "tryTakeMVar",  #340 (line in Coconut source)
    "tryPutMVar",  #341 (line in Coconut source)
    "Chan",  #342 (line in Coconut source)
    "newChan",  #343 (line in Coconut source)
    "writeChan",  #344 (line in Coconut source)
    "readChan",  #345 (line in Coconut source)
    "dupChan",  #346 (line in Coconut source)
    "getChanContents",  #347 (line in Coconut source)
    "writeList2Chan",  #348 (line in Coconut source)
    "forkOn",  #349 (line in Coconut source)
    "forkOnWithUnmask",  #350 (line in Coconut source)
    "forkOS",  #351 (line in Coconut source)
    "forkOSWithUnmask",  #352 (line in Coconut source)
    "rtsSupportsBoundThreads",  #353 (line in Coconut source)
    "isCurrentThreadBound",  #354 (line in Coconut source)
    "runInBoundThread",  #355 (line in Coconut source)
    "runInUnboundThread",  #356 (line in Coconut source)
    "getNumCapabilities",  #357 (line in Coconut source)
    "threadCapability",  #358 (line in Coconut source)
    "threadWaitRead",  #359 (line in Coconut source)
    "threadWaitWrite",  #360 (line in Coconut source)
    "mkWeakThreadId",  #361 (line in Coconut source)
    "threadWaitReadSTM",  #362 (line in Coconut source)
    "threadWaitWriteSTM"]  #363 (line in Coconut source)
