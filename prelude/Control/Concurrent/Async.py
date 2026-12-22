#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa1ff8a71

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Control/Concurrent/Async.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Async (from the async package): running IO actions
concurrently and waiting for their results.

An Async is a thread running an action, with an STM transaction that
waits for its result, as in the async package; cancel throws
AsyncCancelled to the thread (see Control.Exception's throwTo), so race
cancels the loser, concurrently cancels the other action if one fails, and
withAsync cancels its action when the inner action finishes.

mapConcurrently and its relatives are built on Coconut's thread_map,
which runs a function over an iterable in a thread pool: results come back
in order, and an exception in any action is re-raised when the results are
collected (but, unlike the async package's, the other actions run to
completion rather than being cancelled).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #19 (line in Coconut source)

from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Ordering  #22 (line in Coconut source)
from prelude.base.types import compare  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import either  #22 (line in Coconut source)
from prelude.base.classes import rebuild  #23 (line in Coconut source)
from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import seqM  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.foldable import toList  #24 (line in Coconut source)
from prelude.base.foldable import mapM_  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.base.io import unIO  #25 (line in Coconut source)
from prelude.base.newtype import Wrapper  #26 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #27 (line in Coconut source)
from prelude.Control.Exception import mask  #27 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #27 (line in Coconut source)
from prelude.Control.Exception import try_  #27 (line in Coconut source)
from prelude.Control.Exception import throwTo  #27 (line in Coconut source)
from prelude.Control.Exception import throwIO  #27 (line in Coconut source)
from prelude.Control.Exception import bracket  #27 (line in Coconut source)
from prelude.Control.Exception import onException  #27 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #37 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #37 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #37 (line in Coconut source)
from prelude.Control.Concurrent import forkOS  #37 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM import throwSTM  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVarIO  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTMVar  #38 (line in Coconut source)


class AsyncCancelled(SomeAsyncException):  #50 (line in Coconut source)
    """The exception cancel throws to an Async's thread."""  #51 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #53 (line in Coconut source)
        return (isinstance)(other, AsyncCancelled)  #53 (line in Coconut source)


    def __hash__(self) -> int:  #55 (line in Coconut source)
        return hash(AsyncCancelled)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #64 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.Tuple['ThreadId', 'STM[Either[BaseException, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __match_args__ = ('asyncThreadId', 'asyncWait')  #58 (line in Coconut source)
        def __new__(cls, asyncThreadId: 'ThreadId', asyncWait: 'STM[Either[BaseException, _coconut_typevar_A_0]]'):  #58 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def asyncThreadId(self) -> 'ThreadId':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def asyncWait(self) -> 'STM[Either[BaseException, _coconut_typevar_A_0]]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.NamedTuple("Async", [("asyncThreadId", 'ThreadId'), ("asyncWait", 'STM[Either[BaseException, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class Async(_coconut_data_fields_Async[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
    """
    data Async a = Async { asyncThreadId :: ThreadId, asyncWait :: STM (Either SomeException a) }
    -- a Functor, as in the async package (fmap applies to the result)
    """  #62 (line in Coconut source)

    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('asyncThreadId', 'asyncWait')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        asyncThreadId: ThreadId  #58 (line in Coconut source)
        asyncWait: STM[Either[BaseException, _coconut_typevar_A_0]]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (asyncThreadId, asyncWait,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Async[_coconut_typevar_B_0]:  #64 (line in Coconut source)
        return Async(self.asyncThreadId, fmap(_coconut_partial(fmap, func), self.asyncWait))  #64 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  # type: ignore  #66 (line in Coconut source)
        return (isinstance)(other, Async) and self.asyncThreadId == other.asyncThreadId  # type: ignore  #66 (line in Coconut source)


    def __hash__(self) -> int:  #68 (line in Coconut source)
        return hash(self.asyncThreadId)  #68 (line in Coconut source)


    def __repr__(self) -> str:  #70 (line in Coconut source)
        return "<Async " + repr(self.asyncThreadId) + ">"  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('asyncThreadId', 'asyncWait'))  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def _async_using(fork: _coconut.typing.Callable[[IO], IO], action: T.Any) -> IO:  #73 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var: (bind)(mask(lambda restore: fork((bind)(try_(restore(action), BaseException), (lambda result: atomically(putTMVar(var, result)))))), (lambda tid: pure(Async(tid, readTMVar(var)))))))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_using)  #73 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def async_(action: IO[_coconut_typevar_A_1]) -> IO[Async[_coconut_typevar_A_1]]:  #82 (line in Coconut source)
    """
    async :: IO a -> IO (Async a)
    -- starts action in a new thread
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(forkIO, action)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(async_)  #82 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def withAsync(action: IO[_coconut_typevar_A_2], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_2]], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #90 (line in Coconut source)
    """
    withAsync :: IO a -> (Async a -> IO b) -> IO b
    -- runs inner with action running in another thread, and cancels
    --  action when inner finishes (or raises)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(async_(action), uninterruptibleCancel, inner)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsync)  #90 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #99 (line in Coconut source)

def waitCatchSTM(a: Async[_coconut_typevar_A_3]) -> STM[Either[BaseException, _coconut_typevar_A_3]]:  #99 (line in Coconut source)
    """
    waitCatchSTM :: Async a -> STM (Either SomeException a)
    """  #102 (line in Coconut source)
    return a.asyncWait  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatchSTM)  #99 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def waitSTM(a: Async[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #106 (line in Coconut source)
    """
    waitSTM :: Async a -> STM a
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((bind))(a.asyncWait, _coconut_partial(either, throwSTM, STM.__pure__))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitSTM)  #106 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def pollSTM(a: Async[_coconut_typevar_A_5]) -> STM[Maybe[Either[BaseException, _coconut_typevar_A_5]]]:  #113 (line in Coconut source)
    """
    pollSTM :: Async a -> STM (Maybe (Either SomeException a))
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(a.asyncWait.__fmap__(Just), STM.__pure__(nothing))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pollSTM)  #113 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def wait(a: Async[_coconut_typevar_A_6]) -> IO[_coconut_typevar_A_6]:  #120 (line in Coconut source)
    """
    wait :: Async a -> IO a
    -- waits for a's result, re-raising the exception that ended it, if any
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitSTM(a))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #120 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def waitCatch(a: Async[_coconut_typevar_A_7]) -> IO[Either[BaseException, _coconut_typevar_A_7]]:  #128 (line in Coconut source)
    """
    waitCatch :: Async a -> IO (Either SomeException a)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitCatchSTM(a))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatch)  #128 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def poll(a: Async[_coconut_typevar_A_8]) -> IO[Maybe[Either[BaseException, _coconut_typevar_A_8]]]:  #135 (line in Coconut source)
    """
    poll :: Async a -> IO (Maybe (Either SomeException a))
    -- Nothing if a hasn't finished
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(pollSTM(a))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poll)  #135 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def cancelWith(a: Async[T.Any], exc: BaseException) -> IO[Unit]:  #143 (line in Coconut source)
    """
    cancelWith :: Exception e => Async a -> e -> IO ()
    -- throws exc to a's thread and waits for it to finish
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(throwTo(a.asyncThreadId, exc), waitCatch(a)), pure(()))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelWith)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def cancel(a: Async[T.Any]) -> IO[Unit]:  #151 (line in Coconut source)
    """
    cancel :: Async a -> IO ()
    -- throws AsyncCancelled to a's thread and waits for it to finish
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(cancelWith)(a, AsyncCancelled())  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancel)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def uninterruptibleCancel(a: Async[T.Any]) -> IO[Unit]:  #159 (line in Coconut source)
    """
    uninterruptibleCancel :: Async a -> IO ()
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask_)(cancel(a))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleCancel)  #159 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def waitEitherSTM(a: Async[_coconut_typevar_A_9], b: Async[_coconut_typevar_B_2]) -> STM[Either[_coconut_typevar_A_9, _coconut_typevar_B_2]]:  #166 (line in Coconut source)
    """
    waitEitherSTM :: Async a -> Async b -> STM (Either a b)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(waitSTM(a).__fmap__(Left), waitSTM(b).__fmap__(Right))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherSTM)  #166 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def waitEither(a: Async[_coconut_typevar_A_10], b: Async[_coconut_typevar_B_3]) -> IO[Either[_coconut_typevar_A_10, _coconut_typevar_B_3]]:  #173 (line in Coconut source)
    """
    waitEither :: Async a -> Async b -> IO (Either a b)
    -- the result of whichever finishes first
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitEitherSTM(a, b))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither)  #173 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def waitEitherCatch(a: Async[_coconut_typevar_A_11], b: Async[_coconut_typevar_B_4]) -> IO[Either[Either[BaseException, _coconut_typevar_A_11], Either[BaseException, _coconut_typevar_B_4]]]:  #181 (line in Coconut source)
    """
    waitEitherCatch :: Async a -> Async b -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitEitherCatchSTM(a, b))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatch)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def waitEither_(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #188 (line in Coconut source)
    """
    waitEither_ :: Async a -> Async b -> IO ()
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(waitEither(a, b), pure(()))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither_)  #188 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #195 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def waitBothSTM(a: Async[_coconut_typevar_A_12], b: Async[_coconut_typevar_B_5]) -> STM[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_B_5])]:  #195 (line in Coconut source)
    """
    waitBothSTM :: Async a -> Async b -> STM (a, b)
    -- re-raises the first exception from either, without waiting for the
    --  other
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of((bind))(orElse(waitSTM(a), (seqM)(waitSTM(b), retry)), (lambda x: (bind)(waitSTM(b), (lambda y: STM.__pure__((x, y))))))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBothSTM)  #195 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def waitBoth(a: Async[_coconut_typevar_A_13], b: Async[_coconut_typevar_B_6]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_6])]:  #204 (line in Coconut source)
    """
    waitBoth :: Async a -> Async b -> IO (a, b)
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitBothSTM(a, b))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBoth)  #204 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #211 (line in Coconut source)

def waitAnySTM(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_14]]) -> STM[(_coconut.typing.Tuple[Async[_coconut_typevar_A_14], _coconut_typevar_A_14])]:  #211 (line in Coconut source)
    """
    waitAnySTM :: [Async a] -> STM (Async a, a)
    """  #214 (line in Coconut source)
    return reduce(orElse, [waitSTM(a).__fmap__(lambda x: (a, x)) for a in asyncs], retry)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnySTM)  #211 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def waitAny(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_15]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_15], _coconut_typevar_A_15])]:  #218 (line in Coconut source)
    """
    waitAny :: [Async a] -> IO (Async a, a)
    -- the first of asyncs to finish, and its result
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitAnySTM(asyncs))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAny)  #218 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def waitAnyCatch(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_16]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_16], Either[BaseException, _coconut_typevar_A_16]])]:  #226 (line in Coconut source)
    """
    waitAnyCatch :: [Async a] -> IO (Async a, Either SomeException a)
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitAnyCatchSTM(asyncs))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatch)  #226 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def waitAnyCancel(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_17]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_17], _coconut_typevar_A_17])]:  #233 (line in Coconut source)
    """
    waitAnyCancel :: [Async a] -> IO (Async a, a)
    -- waitAny, then cancels all of asyncs
    """  #237 (line in Coconut source)
    xs = tuple(asyncs)  #238 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitAny(xs), xs)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCancel)  #233 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def _then_cancel(waiting: IO[_coconut_typevar_A_18], asyncs: _coconut.typing.Iterable[Async[T.Any]]) -> IO[_coconut_typevar_A_18]:  #242 (line in Coconut source)
    """waiting, and then (whether or not it raises) cancelMany(asyncs)."""  #243 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def _coconut_lambda_0(result: _coconut_typevar_A_18):  #244 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(cancelMany(asyncs), pure(result))  #244 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"_coconut_typevar_A_18": lambda: _coconut_typevar_A_18})  #244 (line in Coconut source)



    return _coconut_tail_call_of((bind))(onException(waiting, cancelMany(asyncs)), (_coconut_lambda_0))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then_cancel)  #242 (line in Coconut source)


def cancelMany(asyncs: _coconut.typing.Iterable[Async[T.Any]]) -> IO[Unit]:  #247 (line in Coconut source)
    """
    cancelMany :: [Async a] -> IO ()
    -- cancels them all, and then waits for them all to finish
    """  #251 (line in Coconut source)
    _coconut_where_xs_0 = tuple(asyncs)  #253 (line in Coconut source)


    return (seqM)(mapM_(lambda a: throwTo(a.asyncThreadId, AsyncCancelled()), _coconut_where_xs_0), mapM_(waitCatch, _coconut_where_xs_0))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelMany)  #247 (line in Coconut source)


class ExceptionInLinkedThread(Exception):  #256 (line in Coconut source)
    """
    data ExceptionInLinkedThread = forall a . ExceptionInLinkedThread (Async a) SomeException
    -- what link throws to the linking thread (a class rather than a data
    --  type, since a data type, being a tuple, can't also be an Exception)
    """  #261 (line in Coconut source)

    def __init__(self, linked: Async, exc: BaseException) -> None:  #263 (line in Coconut source)
        super().__init__(linked, exc)  #264 (line in Coconut source)


    @property  #266 (line in Coconut source)
    def linked(self) -> Async:  #267 (line in Coconut source)
        return self.args[0]  #267 (line in Coconut source)


    @property  #269 (line in Coconut source)
    def exc(self) -> BaseException:  #270 (line in Coconut source)
        return self.args[1]  #270 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #270 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def _link_to(target: ThreadId, pred: _coconut.typing.Callable[[BaseException], bool], a: Async[T.Any]) -> IO[Unit]:  #273 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(forkIO((bind)(waitCatch(a), (lambda result: (throwTo(target, ExceptionInLinkedThread(a, result.x)) if (isinstance)(result, Left) and pred(result.x) else pure(()))))), pure(()))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_link_to)  #273 (line in Coconut source)


def _not_cancelled(exc: BaseException) -> bool:  #280 (line in Coconut source)
    return not ((isinstance)(exc, AsyncCancelled))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_cancelled)  #280 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def linkOnly(pred: _coconut.typing.Callable[[BaseException], bool], a: Async[T.Any]) -> IO[Unit]:  #283 (line in Coconut source)
    """
    linkOnly :: (SomeException -> Bool) -> Async a -> IO ()
    -- re-raises any exception that ends a and satisfies pred in this
    --  thread, wrapped in ExceptionInLinkedThread
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of((bind))(myThreadId, (lambda me: _link_to(me, pred, a)))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkOnly)  #283 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def link(a: Async[T.Any]) -> IO[Unit]:  #292 (line in Coconut source)
    """
    link :: Async a -> IO ()
    -- linkOnly, for every exception but AsyncCancelled
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(linkOnly)(_not_cancelled, a)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def link2Only(pred: _coconut.typing.Callable[[BaseException], bool], a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #300 (line in Coconut source)
    """
    link2Only :: (SomeException -> Bool) -> Async a -> Async b -> IO ()
    -- an exception that ends one of them and satisfies pred is thrown to
    --  the other, wrapped in ExceptionInLinkedThread
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_link_to(b.asyncThreadId, pred, a), _link_to(a.asyncThreadId, pred, b))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link2Only)  #300 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def link2(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #309 (line in Coconut source)
    """
    link2 :: Async a -> Async b -> IO ()
    -- link2Only, for every exception but AsyncCancelled
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(link2Only)(_not_cancelled, a, b)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link2)  #309 (line in Coconut source)


def _run_all(actions: _coconut.typing.Iterable[T.Any]) -> T.Tuple[T.Any, ...]:  #317 (line in Coconut source)
    return (tuple)(thread_map(unIO, actions))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #317 (line in Coconut source)


if TYPE_CHECKING:  #321 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    def _map_concurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #321 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #321 (line in Coconut source)
else:  #321 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "xs": 'T.Any', "return": 'T.Any'})  #322 (line in Coconut source)
    def _map_concurrently(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #321 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #321 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #321 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #321 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #321 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #321 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #321 (line in Coconut source)
        if not _coconut_match_check_0:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #323 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #323 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                func = _coconut_sentinel  #323 (line in Coconut source)
                xs = _coconut_sentinel  #323 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #323 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #323 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, _Mapping):  #323 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_0  #323 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #323 (line in Coconut source)
                    if not _coconut_match_kwargs:  #323 (line in Coconut source)
                        _coconut_match_check_0 = True  #323 (line in Coconut source)
            if _coconut_match_check_0:  #323 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #323 (line in Coconut source)
                    func = _coconut_match_set_name_func  #323 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #323 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #323 (line in Coconut source)

            if _coconut_match_check_0:  #323 (line in Coconut source)

                    return _coconut_frozendict({k: v for k, v in zip(xs.keys(), _run_all((map)(func, xs.values())))})  #324 (line in Coconut source)

        if not _coconut_match_check_0:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #325 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #325 (line in Coconut source)
                func = _coconut_sentinel  #325 (line in Coconut source)
                xs = _coconut_sentinel  #325 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #325 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #325 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #325 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #325 (line in Coconut source)
                if not _coconut_match_kwargs:  #325 (line in Coconut source)
                    _coconut_match_check_0 = True  #325 (line in Coconut source)
            if _coconut_match_check_0:  #325 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #325 (line in Coconut source)
                    func = _coconut_match_set_name_func  #325 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #325 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #325 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(xs, "__traverse__")):  #325 (line in Coconut source)
                _coconut_match_check_0 = False  #325 (line in Coconut source)

            if _coconut_match_check_0:  #325 (line in Coconut source)

                    if TYPE_CHECKING:  #325 (line in Coconut source)
                        assert (defines)(xs, "__traverse__")  #325 (line in Coconut source)
                    from prelude.Control.Monad.State import evalState  # rebuild a general Traversable by traversing it with a supply of results  #326 (line in Coconut source)
                    from prelude.Control.Monad.State import state  #327 (line in Coconut source)
                    results = _run_all((map)(func, toList(xs)))  #328 (line in Coconut source)
                    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #329 (line in Coconut source)
                        if TYPE_CHECKING:  #329 (line in Coconut source)
                            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #329 (line in Coconut source)
                        else:  #329 (line in Coconut source)
                            try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #329 (line in Coconut source)
                            except _coconut.NameError: pass  #329 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #329 (line in Coconut source)
                        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)
                            _coconut_match_check_1 = False  #329 (line in Coconut source)
                            _coconut_match_temp_4 = False  #329 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #329 (line in Coconut source)
                            _coconut_match_set_name_rs = _coconut_sentinel  #329 (line in Coconut source)
                            if TYPE_CHECKING:  #329 (line in Coconut source)
                                r = _coconut_sentinel  #329 (line in Coconut source)
                                rs = _coconut_sentinel  #329 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #329 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #329 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #329 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable):  #329 (line in Coconut source)
                                    _coconut_match_temp_4 = not (_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #329 (line in Coconut source)
                                    _coconut_match_temp_5 = _coconut.list(_coconut_match_args[0])  #329 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_5) >= 1:  #329 (line in Coconut source)
                                        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #329 (line in Coconut source)
                                        _coconut_match_temp_6 = _coconut_match_temp_5[1:]  #329 (line in Coconut source)
                                        _coconut_match_set_name_rs = _coconut_match_temp_6  #329 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                            _coconut_match_check_1 = True  #329 (line in Coconut source)
                            if _coconut_match_check_1:  #329 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #329 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #329 (line in Coconut source)
                                if _coconut_match_set_name_rs is not _coconut_sentinel:  #329 (line in Coconut source)
                                    rs = _coconut_match_set_name_rs  #329 (line in Coconut source)
                            if _coconut_match_check_1 and (_coconut_match_temp_4):  #329 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'evalState(method(xs, "__traverse__")(_ => state(def ((r, *rs)) => (r, rs))), results)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)
                            if _coconut_match_check_1 is False:  #329 (line in Coconut source)
                                raise _coconut_FunctionMatchError('evalState(method(xs, "__traverse__")(_ => state(def ((r, *rs)) => (r, rs))), results)', _coconut_match_args)  #329 (line in Coconut source)
                            return (r, rs)  #329 (line in Coconut source)

                        return _coconut_lambda_1  #329 (line in Coconut source)
                    return _coconut_tail_call_of(evalState)(method(xs, "__traverse__")(lambda _: state(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))), results)  #329 (line in Coconut source)

        if not _coconut_match_check_0:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #330 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #330 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #330 (line in Coconut source)
            if TYPE_CHECKING:  #330 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #330 (line in Coconut source)
                func = _coconut_sentinel  #330 (line in Coconut source)
                xs = _coconut_sentinel  #330 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #330 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #330 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #330 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #330 (line in Coconut source)
                if not _coconut_match_kwargs:  #330 (line in Coconut source)
                    _coconut_match_check_0 = True  #330 (line in Coconut source)
            if _coconut_match_check_0:  #330 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #330 (line in Coconut source)
                    func = _coconut_match_set_name_func  #330 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #330 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #330 (line in Coconut source)

            if _coconut_match_check_0:  #330 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(xs, _run_all((map)(func, toList(xs))))  #330 (line in Coconut source)



        if _coconut_match_check_0 is False:  #321 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_concurrently:', _coconut_match_args)  #321 (line in Coconut source)




@_coconut_tco  #333 (line in Coconut source)
def mapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> IO:  #333 (line in Coconut source)
    """
    mapConcurrently :: Traversable t => (a -> IO b) -> t a -> IO (t b)
    -- runs func(x) for every x at once, and collects the results in the
    --  shape of xs
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _map_concurrently(func, xs))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently)  #333 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def mapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #342 (line in Coconut source)
    """
    mapConcurrently_ :: Foldable f => (a -> IO b) -> f a -> IO ()
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_all((map)(func, toList(xs))) and ())  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently_)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def forConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #349 (line in Coconut source)
    """
    forConcurrently :: Traversable t => t a -> (a -> IO b) -> IO (t b)
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently)(func, xs)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently)  #349 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def forConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[Unit]:  #356 (line in Coconut source)
    """
    forConcurrently_ :: Foldable f => f a -> (a -> IO b) -> IO ()
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently_)(func, xs)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently_)  #356 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def replicateConcurrently(n: int, action: IO[_coconut_typevar_A_19]) -> IO[T.List[_coconut_typevar_A_19]]:  #363 (line in Coconut source)
    """
    replicateConcurrently :: Int -> IO a -> IO [a]
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (list)(_run_all((action,) * max(n, 0))))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently)  #363 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def replicateConcurrently_(n: int, action: IO[T.Any]) -> IO[Unit]:  #370 (line in Coconut source)
    """
    replicateConcurrently_ :: Int -> IO a -> IO ()
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_all((action,) * max(n, 0)) and ())  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently_)  #370 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def concurrently(a: IO[_coconut_typevar_A_20], b: IO[_coconut_typevar_B_7]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_7])]:  #377 (line in Coconut source)
    """
    concurrently :: IO a -> IO b -> IO (a, b)
    -- runs a and b at once; if either raises, the other is cancelled and
    --  the exception re-raised
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitBoth(aa, bb)))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently)  #377 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def concurrently_(a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #386 (line in Coconut source)
    """
    concurrently_ :: IO a -> IO b -> IO ()
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(concurrently(a, b), pure(()))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently_)  #386 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #393 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def race(a: IO[_coconut_typevar_A_21], b: IO[_coconut_typevar_B_8]) -> IO[Either[_coconut_typevar_A_21, _coconut_typevar_B_8]]:  #393 (line in Coconut source)
    """
    race :: IO a -> IO b -> IO (Either a b)
    -- runs a and b at once, and returns Left(result of a) or
    --  Right(result of b), whichever finishes first, cancelling the other
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitEither(aa, bb)))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race)  #393 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def race_(a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #402 (line in Coconut source)
    """
    race_ :: IO a -> IO b -> IO ()
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(race(a, b), pure(()))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race_)  #402 (line in Coconut source)


class Concurrently(_coconut.collections.namedtuple("Concurrently", ('runConcurrently',)), Wrapper):  #409 (line in Coconut source)
    """
    newtype Concurrently a = Concurrently {runConcurrently :: IO a}
    -- an Applicative whose (<*>) runs both sides concurrently, and an
    --  Alternative whose (<|>) races them, so that e.g.
    --  traverse(Concurrently ..> ..., xs) runs everything at once
    """  #415 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Concurrently:  #416 (line in Coconut source)
        return Concurrently(fmap(func, self.runConcurrently))  #416 (line in Coconut source)


    @staticmethod  #418 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #419 (line in Coconut source)
        return Concurrently(IO(lambda: x))  #419 (line in Coconut source)


    def __ap__(self, other: Concurrently) -> Concurrently:  #421 (line in Coconut source)
        if TYPE_CHECKING:  #422 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #422 (line in Coconut source)
        else:  #422 (line in Coconut source)
            @_coconut_tco  #422 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #422 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)
                _coconut_match_check_2 = False  #422 (line in Coconut source)
                _coconut_match_temp_9 = False  #422 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #422 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #422 (line in Coconut source)
                if TYPE_CHECKING:  #422 (line in Coconut source)
                    f = _coconut_sentinel  #422 (line in Coconut source)
                    x = _coconut_sentinel  #422 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #422 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #422 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #422 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
                if _coconut_match_args_len == 1:  #422 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #422 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #422 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)  #422 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_10[0]  #422 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[1]  #422 (line in Coconut source)
                        if not _coconut_match_kwargs:  #422 (line in Coconut source)
                            _coconut_match_check_2 = True  #422 (line in Coconut source)
                if _coconut_match_check_2:  #422 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #422 (line in Coconut source)
                        f = _coconut_match_set_name_f  #422 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #422 (line in Coconut source)
                        x = _coconut_match_set_name_x  #422 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_9):  #422 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #422 (line in Coconut source)
                if _coconut_match_check_2 is False:  #422 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))', _coconut_match_args)  #422 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #422 (line in Coconut source)

        return Concurrently((fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), concurrently(self.runConcurrently, other.runConcurrently)))  #422 (line in Coconut source)


    def __alt__(self, other: Concurrently) -> Concurrently:  #424 (line in Coconut source)
        return Concurrently((fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #425 (line in Coconut source)


    def __mappend__(self, other: Concurrently) -> Concurrently:  #427 (line in Coconut source)
        from prelude.base.classes import mappend  #428 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #429 (line in Coconut source)
        else:  #429 (line in Coconut source)
            @_coconut_tco  #429 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #429 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
                _coconut_match_check_3 = False  #429 (line in Coconut source)
                _coconut_match_temp_11 = False  #429 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #429 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #429 (line in Coconut source)
                if TYPE_CHECKING:  #429 (line in Coconut source)
                    x = _coconut_sentinel  #429 (line in Coconut source)
                    y = _coconut_sentinel  #429 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #429 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #429 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #429 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
                if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #429 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #429 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)  #429 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #429 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_12[1]  #429 (line in Coconut source)
                        if not _coconut_match_kwargs:  #429 (line in Coconut source)
                            _coconut_match_check_3 = True  #429 (line in Coconut source)
                if _coconut_match_check_3:  #429 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #429 (line in Coconut source)
                        x = _coconut_match_set_name_x  #429 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #429 (line in Coconut source)
                        y = _coconut_match_set_name_y  #429 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_11):  #429 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
                if _coconut_match_check_3 is False:  #429 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))', _coconut_match_args)  #429 (line in Coconut source)
                return _coconut_tail_call_of(mappend)(x, y)  #429 (line in Coconut source)

        return Concurrently((fmap)(((lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3), concurrently(self.runConcurrently, other.runConcurrently)))  #429 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #429 (line in Coconut source)

runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #432 (line in Coconut source)
asyncThreadId = ((lambda _coconut_obj: _coconut_obj.asyncThreadId) if TYPE_CHECKING else _coconut.operator.attrgetter("asyncThreadId"))  #433 (line in Coconut source)


# Variations:


@_coconut_tco  #439 (line in Coconut source)
def compareAsyncs(a: Async[T.Any], b: Async[T.Any]) -> Ordering:  #439 (line in Coconut source)
    """
    compareAsyncs :: Async a -> Async b -> Ordering
    -- compares their ThreadIds
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(compare)(a.asyncThreadId, b.asyncThreadId)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareAsyncs)  #439 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #447 (line in Coconut source)

def waitAnyCatchSTM(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_22]]) -> STM[(_coconut.typing.Tuple[Async[_coconut_typevar_A_22], Either[BaseException, _coconut_typevar_A_22]])]:  #447 (line in Coconut source)
    """
    waitAnyCatchSTM :: [Async a] -> STM (Async a, Either SomeException a)
    """  #450 (line in Coconut source)
    return reduce(orElse, [waitCatchSTM(a).__fmap__(lambda x: (a, x)) for a in asyncs], retry)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatchSTM)  #447 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #454 (line in Coconut source)

def waitAnyCatchCancel(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_23]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_23], Either[BaseException, _coconut_typevar_A_23]])]:  #454 (line in Coconut source)
    """
    waitAnyCatchCancel :: [Async a] -> IO (Async a, Either SomeException a)
    -- waitAnyCatch, then cancels all of asyncs
    """  #458 (line in Coconut source)
    _coconut_where_xs_1 = tuple(asyncs)  #460 (line in Coconut source)


    return _then_cancel(waitAnyCatch(_coconut_where_xs_1), _coconut_where_xs_1)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatchCancel)  #454 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def waitEitherCancel(a: Async[_coconut_typevar_A_24], b: Async[_coconut_typevar_B_9]) -> IO[Either[_coconut_typevar_A_24, _coconut_typevar_B_9]]:  #463 (line in Coconut source)
    """
    waitEitherCancel :: Async a -> Async b -> IO (Either a b)
    -- waitEither, then cancels both
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitEither(a, b), (a, b))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCancel)  #463 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #471 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #471 (line in Coconut source)

@_coconut_tco  #471 (line in Coconut source)
def waitEitherCatchCancel(a: Async[_coconut_typevar_A_25], b: Async[_coconut_typevar_B_10]) -> IO[Either[Either[BaseException, _coconut_typevar_A_25], Either[BaseException, _coconut_typevar_B_10]]]:  #471 (line in Coconut source)
    """
    waitEitherCatchCancel :: Async a -> Async b -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitEitherCatch(a, b), (a, b))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatchCancel)  #471 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #480 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #480 (line in Coconut source)

@_coconut_tco  #480 (line in Coconut source)
def waitEitherCatchSTM(a: Async[_coconut_typevar_A_26], b: Async[_coconut_typevar_B_11]) -> STM[Either[Either[BaseException, _coconut_typevar_A_26], Either[BaseException, _coconut_typevar_B_11]]]:  #480 (line in Coconut source)
    """
    waitEitherCatchSTM :: Async a -> Async b -> STM (Either (Either SomeException a) (Either SomeException b))
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(waitCatchSTM(a).__fmap__(Left), waitCatchSTM(b).__fmap__(Right))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatchSTM)  #480 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def waitEitherSTM_(a: Async[T.Any], b: Async[T.Any]) -> STM[Unit]:  #489 (line in Coconut source)
    """
    waitEitherSTM_ :: Async a -> Async b -> STM ()
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(waitEitherSTM(a, b), STM.__pure__(()))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherSTM_)  #489 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #496 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def asyncBound(action: IO[_coconut_typevar_A_27]) -> IO[Async[_coconut_typevar_A_27]]:  #496 (line in Coconut source)
    """
    asyncBound :: IO a -> IO (Async a)
    -- async using forkOS (every Python thread is an OS thread anyway)
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(forkOS, action)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncBound)  #496 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #504 (line in Coconut source)

@_coconut_tco  #504 (line in Coconut source)
def asyncOn(_: int, action: IO[_coconut_typevar_A_28]) -> IO[Async[_coconut_typevar_A_28]]:  #504 (line in Coconut source)
    """
    asyncOn :: Int -> IO a -> IO (Async a)
    -- (Python doesn't pin threads to cores, so this is async)
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(async_)(action)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncOn)  #504 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #512 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def asyncWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_29]]) -> IO[Async[_coconut_typevar_A_29]]:  #512 (line in Coconut source)
    """
    asyncWithUnmask :: ((forall b. IO b -> IO b) -> IO a) -> IO (Async a)
    -- body runs masked if this thread is, and gets a function that
    --  unmasks asynchronous exceptions
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var: (bind)(mask(lambda _: forkIOWithUnmask(lambda unmask: (bind)(try_(body(unmask), BaseException), (lambda result: atomically(putTMVar(var, result)))))), (lambda tid: pure(Async(tid, readTMVar(var)))))))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncWithUnmask)  #512 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #526 (line in Coconut source)

@_coconut_tco  #526 (line in Coconut source)
def asyncOnWithUnmask(_: int, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_30]]) -> IO[Async[_coconut_typevar_A_30]]:  #526 (line in Coconut source)
    """
    asyncOnWithUnmask :: Int -> ((forall b. IO b -> IO b) -> IO a) -> IO (Async a)
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(asyncWithUnmask)(body)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncOnWithUnmask)  #526 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #533 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #533 (line in Coconut source)

@_coconut_tco  #533 (line in Coconut source)
def withAsyncBound(action: IO[_coconut_typevar_A_31], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_31]], IO[_coconut_typevar_B_12]]) -> IO[_coconut_typevar_B_12]:  #533 (line in Coconut source)
    """
    withAsyncBound :: IO a -> (Async a -> IO b) -> IO b
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(asyncBound(action), uninterruptibleCancel, inner)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncBound)  #533 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #540 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #540 (line in Coconut source)

@_coconut_tco  #540 (line in Coconut source)
def withAsyncOn(_: int, action: IO[_coconut_typevar_A_32], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_32]], IO[_coconut_typevar_B_13]]) -> IO[_coconut_typevar_B_13]:  #540 (line in Coconut source)
    """
    withAsyncOn :: Int -> IO a -> (Async a -> IO b) -> IO b
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(action, inner)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncOn)  #540 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #547 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #547 (line in Coconut source)

@_coconut_tco  #547 (line in Coconut source)
def withAsyncWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_33]], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_33]], IO[_coconut_typevar_B_14]]) -> IO[_coconut_typevar_B_14]:  #547 (line in Coconut source)
    """
    withAsyncWithUnmask :: ((forall c. IO c -> IO c) -> IO a) -> (Async a -> IO b) -> IO b
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(asyncWithUnmask(body), uninterruptibleCancel, inner)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncWithUnmask)  #547 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #554 (line in Coconut source)

@_coconut_tco  #554 (line in Coconut source)
def withAsyncOnWithUnmask(_: int, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_34]], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_34]], IO[_coconut_typevar_B_15]]) -> IO[_coconut_typevar_B_15]:  #554 (line in Coconut source)
    """
    withAsyncOnWithUnmask :: Int -> ((forall c. IO c -> IO c) -> IO a) -> (Async a -> IO b) -> IO b
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(withAsyncWithUnmask)(body, inner)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncOnWithUnmask)  #554 (line in Coconut source)


class _LeftResult(Exception):  #561 (line in Coconut source)
    """What concurrentlyE raises to stop as soon as one side returns a Left."""  #562 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #565 (line in Coconut source)
_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #565 (line in Coconut source)

@_coconut_tco  #565 (line in Coconut source)
def _right_or_raise(result: Either[_coconut_typevar_E_0, _coconut_typevar_A_35]) -> IO[_coconut_typevar_A_35]:  #565 (line in Coconut source)
    @_coconut_tco  #566 (line in Coconut source)
    def _coconut_lambda_4(e: _coconut_typevar_E_0) -> IO[_coconut_typevar_A_35]:  #566 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(_LeftResult(e))  #566 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, {"_coconut_typevar_E_0": lambda: _coconut_typevar_E_0, "IO": lambda: IO, "_coconut_typevar_A_35": lambda: _coconut_typevar_A_35})  #566 (line in Coconut source)



    @_coconut_tco  #567 (line in Coconut source)
    def _coconut_lambda_5(x: _coconut_typevar_A_35) -> IO[_coconut_typevar_A_35]:  #567 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: x)  #567 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, {"_coconut_typevar_A_35": lambda: _coconut_typevar_A_35, "IO": lambda: IO})  #566 (line in Coconut source)



    return _coconut_tail_call_of(either)((_coconut_lambda_4), (_coconut_lambda_5), result)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right_or_raise)  #565 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #569 (line in Coconut source)

@_coconut_tco  #569 (line in Coconut source)
def concurrentlyE(a: IO[Either[_coconut_typevar_E_1, _coconut_typevar_A_36]], b: IO[Either[_coconut_typevar_E_1, _coconut_typevar_B_16]]) -> IO[Either[_coconut_typevar_E_1, (_coconut.typing.Tuple[_coconut_typevar_A_36, _coconut_typevar_B_16])]]:  #569 (line in Coconut source)
    """
    concurrentlyE :: IO (Either e a) -> IO (Either e b) -> IO (Either e (a, b))
    -- concurrently, stopping (and cancelling the other) as soon as either
    --  returns a Left
    """  #574 (line in Coconut source)
    @_coconut_tco  #575 (line in Coconut source)
    def _coconut_lambda_6(result: T.Any):  #575 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Left(result.x.args[0]) if (isinstance)(result, Left) else result)  #575 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, {"T": lambda: T})  #575 (line in Coconut source)



    return _coconut_tail_call_of((bind))(try_(concurrently((bind)(a, _right_or_raise), (bind)(b, _right_or_raise)), _LeftResult), (_coconut_lambda_6))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrentlyE)  #569 (line in Coconut source)


class ConcurrentlyE(_coconut.collections.namedtuple("ConcurrentlyE", ('runConcurrentlyE',)), Wrapper):  #580 (line in Coconut source)
    """
    newtype ConcurrentlyE e a = ConcurrentlyE {runConcurrentlyE :: IO (Either e a)}
    -- Concurrently for actions that return an Either, whose (<*>) stops
    --  as soon as either side returns a Left
    """  #585 (line in Coconut source)
    __slots__ = ()  #580 (line in Coconut source)
    _coconut_is_data = True  #580 (line in Coconut source)
    __match_args__ = ('runConcurrentlyE',)  #580 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #580 (line in Coconut source)
    def __eq__(self, other):  #580 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #580 (line in Coconut source)
    def __hash__(self):  #580 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #580 (line in Coconut source)
    if not TYPE_CHECKING:  #580 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #580 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #580 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #580 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #580 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #580 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrentlyE,) = _coconut.data_field_getters(1)  #580 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #580 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> ConcurrentlyE:  #586 (line in Coconut source)
        return ConcurrentlyE(fmap(_coconut_partial(fmap, func), self.runConcurrentlyE))  #586 (line in Coconut source)


    @staticmethod  #588 (line in Coconut source)
    def __pure__(x: T.Any) -> ConcurrentlyE:  #589 (line in Coconut source)
        return ConcurrentlyE(IO(lambda: Right(x)))  #589 (line in Coconut source)


    def __ap__(self, other: ConcurrentlyE) -> ConcurrentlyE:  #591 (line in Coconut source)
        if TYPE_CHECKING:  #592 (line in Coconut source)
            _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #592 (line in Coconut source)
        else:  #592 (line in Coconut source)
            @_coconut_tco  #592 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #592 (line in Coconut source)
            def _coconut_lambda_7(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #592 (line in Coconut source)
                _coconut_match_check_4 = False  #592 (line in Coconut source)
                _coconut_match_temp_13 = False  #592 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #592 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #592 (line in Coconut source)
                if TYPE_CHECKING:  #592 (line in Coconut source)
                    f = _coconut_sentinel  #592 (line in Coconut source)
                    x = _coconut_sentinel  #592 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #592 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #592 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #592 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #592 (line in Coconut source)
                if _coconut_match_args_len == 1:  #592 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #592 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #592 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)  #592 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_14[0]  #592 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[1]  #592 (line in Coconut source)
                        if not _coconut_match_kwargs:  #592 (line in Coconut source)
                            _coconut_match_check_4 = True  #592 (line in Coconut source)
                if _coconut_match_check_4:  #592 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #592 (line in Coconut source)
                        f = _coconut_match_set_name_f  #592 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #592 (line in Coconut source)
                        x = _coconut_match_set_name_x  #592 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_13):  #592 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'|> fmap$(fmap$(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #592 (line in Coconut source)
                if _coconut_match_check_4 is False:  #592 (line in Coconut source)
                    raise _coconut_FunctionMatchError('|> fmap$(fmap$(def ((f, x)) => f(x)))', _coconut_match_args)  #592 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #592 (line in Coconut source)

        return ConcurrentlyE((fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)), concurrentlyE(self.runConcurrentlyE, other.runConcurrentlyE)))  #592 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #592 (line in Coconut source)

runConcurrentlyE = ((lambda _coconut_obj: _coconut_obj.runConcurrentlyE) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrentlyE"))  #598 (line in Coconut source)


__all__ = ["Async", "AsyncCancelled", "async_", "withAsync", "asyncThreadId", "wait", "waitCatch", "poll", "cancel", "cancelWith", "uninterruptibleCancel", "waitSTM", "waitCatchSTM", "pollSTM", "waitEither", "waitEitherCatch", "waitEither_", "waitEitherSTM", "waitBoth", "waitBothSTM", "waitAny", "waitAnyCatch", "waitAnyCancel", "waitAnySTM", "link", "ExceptionInLinkedThread", "mapConcurrently", "mapConcurrently_", "forConcurrently", "forConcurrently_", "replicateConcurrently", "replicateConcurrently_", "concurrently", "concurrently_", "race", "race_", "Concurrently", "runConcurrently", "cancelMany", "compareAsyncs", "linkOnly", "link2", "link2Only", "waitAnyCatchCancel", "waitAnyCatchSTM", "waitEitherCancel", "waitEitherCatchCancel", "waitEitherCatchSTM", "waitEitherSTM_", "asyncBound", "asyncOn", "asyncWithUnmask", "asyncOnWithUnmask", "withAsyncBound", "withAsyncOn", "withAsyncWithUnmask", "withAsyncOnWithUnmask", "concurrentlyE", "ConcurrentlyE", "runConcurrentlyE"]  #601 (line in Coconut source)
