#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43748b92

# Compiled with Coconut version 3.4.0-post_dev121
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
    _coconut_header_info = ('3.4.0-post_dev121', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #18 (line in Coconut source)
from prelude.System.Mem.Weak import Weak  #28 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #29 (line in Coconut source)
from prelude.base.masking import _masked  #29 (line in Coconut source)
from prelude.base.masking import _wait_for_start  #29 (line in Coconut source)
from prelude.base.masking import _wait_until  #29 (line in Coconut source)
from prelude.base.masking import _with_mask  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #48 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #48 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #48 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #48 (line in Coconut source)
from prelude.Control.Concurrent.Chan import dupChan  #48 (line in Coconut source)
from prelude.Control.Concurrent.Chan import getChanContents  #48 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeList2Chan  #48 (line in Coconut source)


class ThreadId():  #59 (line in Coconut source)
    """
    data ThreadId
    """  #62 (line in Coconut source)
    __slots__ = ("thread",)  #63 (line in Coconut source)

    def __init__(self, thread: _threading.Thread) -> None:  #65 (line in Coconut source)
        self.thread = thread  # NOQA (initialization)  #66 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #68 (line in Coconut source)
        return (isinstance)(other, ThreadId) and self.thread is other.thread  # type: ignore  #69 (line in Coconut source)


    def __hash__(self) -> int:  #71 (line in Coconut source)
        return hash(self.thread)  #71 (line in Coconut source)

    # (by identity, since the numbers of threads that have ended are reused)

    def __lt__(self, other: ThreadId) -> bool:  #74 (line in Coconut source)
        return id(self.thread) < id(other.thread)  #74 (line in Coconut source)

    def __le__(self, other: ThreadId) -> bool:  #75 (line in Coconut source)
        return id(self.thread) <= id(other.thread)  #75 (line in Coconut source)

    def __gt__(self, other: ThreadId) -> bool:  #76 (line in Coconut source)
        return id(self.thread) > id(other.thread)  #76 (line in Coconut source)

    def __ge__(self, other: ThreadId) -> bool:  #77 (line in Coconut source)
        return id(self.thread) >= id(other.thread)  #77 (line in Coconut source)


    def __repr__(self) -> str:  #79 (line in Coconut source)
        return "ThreadId " + str(self.thread.ident)  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

def _fork(action: T.Any) -> ThreadId:  #82 (line in Coconut source)
    thread = _threading.Thread(  #83 (line in Coconut source)
        target=_coconut_partial(_run_thread, unIO(getMaskingState), action), daemon=True)  #84 (line in Coconut source)
    thread.start()  #86 (line in Coconut source)
    _wait_for_start(thread)  #87 (line in Coconut source)
    return ThreadId(thread)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fork)  #82 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def forkIO(action: IO[T.Any]) -> IO[ThreadId]:  #91 (line in Coconut source)
    """
    forkIO :: IO () -> IO ThreadId
    -- runs action in a new (daemon) thread, which starts with this thread's
    --  masking state; a thread that's killed (with killThread) ends quietly
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fork(action))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkIO)  #91 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def forkFinally(  #100 (line in Coconut source)
    action: IO[_coconut_typevar_A_0],  #101 (line in Coconut source)
    finalizer: _coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0]], IO[T.Any]]  #102 (line in Coconut source)
    ) -> IO[ThreadId]:  #103 (line in Coconut source)
    """
    forkFinally :: IO a -> (Either SomeException a -> IO ()) -> IO ThreadId
    -- forks action, then runs finalizer on its result or the exception that
    --  ended it (even ThreadKilled)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: forkIO((bind)(try_(restore(action), BaseException), finalizer)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkFinally)  #100 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def forkIOWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]]) -> IO[ThreadId]:  #112 (line in Coconut source)
    """
    forkIOWithUnmask :: ((forall a . IO a -> IO a) -> IO ()) -> IO ThreadId
    -- forks body, passing it a function that runs an action unmasked
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(forkIO)(  #117 (line in Coconut source)
        body(  #118 (line in Coconut source)
            lambda action: IO(  #119 (line in Coconut source)
                lambda: _with_mask(Unmasked(), lambda: unIO(action)))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkIOWithUnmask)  #112 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def killThread(tid: ThreadId) -> IO[Unit]:  #126 (line in Coconut source)
    """
    killThread :: ThreadId -> IO ()
    -- throws ThreadKilled to the thread
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(throwTo)(tid, ThreadKilled())  #131 (line in Coconut source)


#: myThreadId :: IO ThreadId
if not TYPE_CHECKING: _coconut_lazy_annotate_def(killThread)  #126 (line in Coconut source)


myThreadId: IO[ThreadId] = IO(lambda: ThreadId(_threading.current_thread()))  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)


def _nap(left: float) -> None:  #138 (line in Coconut source)
    """One step of _sleep_until, with left seconds to go."""  #139 (line in Coconut source)
    _interruptible_point()  #140 (line in Coconut source)
    _time.sleep(min(left, 0.01))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nap)  #138 (line in Coconut source)


def _sleep_until(deadline: float) -> None:  #144 (line in Coconut source)
    """Sleeps in short steps, so that an exception thrown to the thread arrives promptly."""  #145 (line in Coconut source)
    ((  #146 (line in Coconut source)
        consume)(  #150 (line in Coconut source)
        (map)(_nap,  #149 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()),  #148 (line in Coconut source)
        (deadline - _time.monotonic() for _ in count())))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sleep_until)  #144 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def threadDelay(microseconds: int) -> IO[Unit]:  #154 (line in Coconut source)
    """
    threadDelay :: Int -> IO ()
    -- interruptible by throwTo and killThread (even inside mask), as in GHC
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sleep_until(_time.monotonic() + microseconds / 10**6) or ())  #159 (line in Coconut source)


#: yield :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadDelay)  #154 (line in Coconut source)


yield_: IO[Unit] = IO(lambda: _time.sleep(0) or ())  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def waitThread(tid: ThreadId) -> IO[Unit]:  #166 (line in Coconut source)
    """
    waitThread :: ThreadId -> IO ()
    -- waits for a thread to finish (not in Haskell, where you'd use an MVar)
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(  #171 (line in Coconut source)
        lambda: _wait_until(  #172 (line in Coconut source)
            lambda: tid.thread.join(0.05),  #173 (line in Coconut source)
            lambda: not tid.thread.is_alive(),  #174 (line in Coconut source)
            BlockedIndefinitelyOnMVar)  #175 (line in Coconut source)
        ) or ())  #177 (line in Coconut source)


# Capabilities and OS threads (every Python thread is an OS thread, and
# the OS decides where it runs):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitThread)  #166 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def forkOn(_: int, action: IO[T.Any]) -> IO[ThreadId]:  #184 (line in Coconut source)
    """
    forkOn :: Int -> IO () -> IO ThreadId
    -- the same as forkIO, since the OS picks the processor
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(forkIO)(action)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkOn)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def forkOnWithUnmask(_: int, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]]) -> IO[ThreadId]:  #192 (line in Coconut source)
    """
    forkOnWithUnmask :: Int -> ((forall a . IO a -> IO a) -> IO ()) -> IO ThreadId
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(forkIOWithUnmask)(body)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkOnWithUnmask)  #192 (line in Coconut source)


forkOS = forkIO  #199 (line in Coconut source)
forkOSWithUnmask = forkIOWithUnmask  #200 (line in Coconut source)

rtsSupportsBoundThreads: bool = True  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)

#: isCurrentThreadBound :: IO Bool
isCurrentThreadBound: IO[bool] = IO.__pure__(True)  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #208 (line in Coconut source)

def runInBoundThread(action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #208 (line in Coconut source)
    """
    runInBoundThread :: IO a -> IO a
    """  #211 (line in Coconut source)
    return action  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInBoundThread)  #208 (line in Coconut source)


runInUnboundThread = runInBoundThread  #215 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _gil_enabled() -> bool:  #218 (line in Coconut source)
    return _coconut_tail_call_of(getattr(_sys, "_is_gil_enabled", lambda: True))()  #218 (line in Coconut source)


#: getNumCapabilities :: IO Int
#: -- how many threads can run Python code at once: 1, unless Python was
#: --  built without its global lock (there's no setNumCapabilities)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gil_enabled)  #218 (line in Coconut source)


getNumCapabilities: IO[int] = IO(lambda: 1 if _gil_enabled() else _os.cpu_count() or 1)  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def threadCapability(tid: ThreadId) -> IO[(_coconut.typing.Tuple[int, bool])]:  #227 (line in Coconut source)
    """
    threadCapability :: ThreadId -> IO (Int, Bool)
    -- which capability a thread is on (always 0), and whether it's pinned there
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)((0, False))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadCapability)  #227 (line in Coconut source)


def _wait_for_fd(reading: T.List[T.Any], writing: T.List[T.Any]) -> Unit:  #235 (line in Coconut source)
    while not _is_ready(reading, writing):  #236 (line in Coconut source)
        _interruptible_point()  #237 (line in Coconut source)
    return ()  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_fd)  #235 (line in Coconut source)


def _is_ready(reading: T.List[T.Any], writing: T.List[T.Any]) -> bool:  #241 (line in Coconut source)
    try:  #242 (line in Coconut source)
        return any(_select.select(reading, writing, [], 0.05))  #243 (line in Coconut source)
    except OSError:  #244 (line in Coconut source)
        if _os.name != "nt":  #245 (line in Coconut source)
            raise  #246 (line in Coconut source)
    # (it isn't a socket, which is all that select takes on Windows; what can
    #  be written to there always says that it's ready)
    return bool(writing) or all(  #249 (line in Coconut source)
        (can_read(fd if (isinstance)(fd, int) else fd.fileno(), 0.05) for fd in reading))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ready)  #241 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def threadWaitRead(fd: T.Any) -> IO[Unit]:  #254 (line in Coconut source)
    """
    threadWaitRead :: Fd -> IO ()
    -- waits until fd (a file descriptor, socket, or pipe) has something to read
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_fd([fd,], []))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitRead)  #254 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def threadWaitWrite(fd: T.Any) -> IO[Unit]:  #262 (line in Coconut source)
    """
    threadWaitWrite :: Fd -> IO ()
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _wait_for_fd([], [fd,]))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitWrite)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def mkWeakThreadId(tid: ThreadId) -> IO[Weak[ThreadId]]:  #269 (line in Coconut source)
    """
    mkWeakThreadId :: ThreadId -> IO (Weak ThreadId)
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Weak(tid.thread, ThreadId, nothing))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakThreadId)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _wait_in_stm(wait: IO[Unit]) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #276 (line in Coconut source)
    """A transaction that retries until wait is done, and an action to stop waiting."""  #277 (line in Coconut source)
    from prelude.Control.Monad.STM import newTVarIO  #278 (line in Coconut source)
    from prelude.Control.Monad.STM import readTVar  #278 (line in Coconut source)
    from prelude.Control.Monad.STM import writeTVar  #278 (line in Coconut source)
    from prelude.Control.Monad.STM import atomically  #278 (line in Coconut source)
    from prelude.Control.Monad.STM import check  #278 (line in Coconut source)
    from prelude.Control.Monad.STM import STM  #278 (line in Coconut source)

    @do  #287 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "STM": lambda: not TYPE_CHECKING and STM, "Unit": lambda: not TYPE_CHECKING and Unit})  #288 (line in Coconut source)
    async def start() -> IO[(_coconut.typing.Tuple[STM[Unit], IO[Unit]])]:  #288 (line in Coconut source)
        ready = await newTVarIO(False)  #289 (line in Coconut source)
        tid = await forkIO((seqM)(wait, atomically(writeTVar(ready, True))))  #290 (line in Coconut source)
        return IO.__pure__(((bind)(readTVar(ready), check), killThread(tid)))  #291 (line in Coconut source)


    return _coconut_tail_call_of(start)()  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_in_stm)  #276 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def threadWaitReadSTM(fd: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #296 (line in Coconut source)
    """
    threadWaitReadSTM :: Fd -> IO (STM (), IO ())
    -- starts waiting for fd to have something to read, and gives a
    --  transaction that retries until it does, and an action to stop waiting
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(_wait_in_stm)(threadWaitRead(fd))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitReadSTM)  #296 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def threadWaitWriteSTM(fd: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, IO[Unit]])]:  #305 (line in Coconut source)
    """
    threadWaitWriteSTM :: Fd -> IO (STM (), IO ())
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(_wait_in_stm)(threadWaitWrite(fd))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadWaitWriteSTM)  #305 (line in Coconut source)


__all__ = [  #312 (line in Coconut source)
    "ThreadId",  #313 (line in Coconut source)
    "forkIO",  #314 (line in Coconut source)
    "forkFinally",  #315 (line in Coconut source)
    "forkIOWithUnmask",  #316 (line in Coconut source)
    "killThread",  #317 (line in Coconut source)
    "throwTo",  #318 (line in Coconut source)
    "myThreadId",  #319 (line in Coconut source)
    "threadDelay",  #320 (line in Coconut source)
    "yield_",  #321 (line in Coconut source)
    "waitThread",  #322 (line in Coconut source)
    "MVar",  #323 (line in Coconut source)
    "newMVar",  #324 (line in Coconut source)
    "newEmptyMVar",  #325 (line in Coconut source)
    "takeMVar",  #326 (line in Coconut source)
    "putMVar",  #327 (line in Coconut source)
    "readMVar",  #328 (line in Coconut source)
    "modifyMVar_",  #329 (line in Coconut source)
    "modifyMVar",  #330 (line in Coconut source)
    "tryTakeMVar",  #331 (line in Coconut source)
    "tryPutMVar",  #332 (line in Coconut source)
    "Chan",  #333 (line in Coconut source)
    "newChan",  #334 (line in Coconut source)
    "writeChan",  #335 (line in Coconut source)
    "readChan",  #336 (line in Coconut source)
    "dupChan",  #337 (line in Coconut source)
    "getChanContents",  #338 (line in Coconut source)
    "writeList2Chan",  #339 (line in Coconut source)
    "forkOn",  #340 (line in Coconut source)
    "forkOnWithUnmask",  #341 (line in Coconut source)
    "forkOS",  #342 (line in Coconut source)
    "forkOSWithUnmask",  #343 (line in Coconut source)
    "rtsSupportsBoundThreads",  #344 (line in Coconut source)
    "isCurrentThreadBound",  #345 (line in Coconut source)
    "runInBoundThread",  #346 (line in Coconut source)
    "runInUnboundThread",  #347 (line in Coconut source)
    "getNumCapabilities",  #348 (line in Coconut source)
    "threadCapability",  #349 (line in Coconut source)
    "threadWaitRead",  #350 (line in Coconut source)
    "threadWaitWrite",  #351 (line in Coconut source)
    "mkWeakThreadId",  #352 (line in Coconut source)
    "threadWaitReadSTM",  #353 (line in Coconut source)
    "threadWaitWriteSTM"]  #354 (line in Coconut source)
