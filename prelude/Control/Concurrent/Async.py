#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb86cd8c1

# Compiled with Coconut version 3.4.0-post_dev10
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
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.base.io import unIO  #25 (line in Coconut source)
from prelude.base.newtype import Wrapper  #26 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #27 (line in Coconut source)
from prelude.Control.Exception import mask  #27 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #27 (line in Coconut source)
from prelude.Control.Exception import try_  #27 (line in Coconut source)
from prelude.Control.Exception import throwTo  #27 (line in Coconut source)
from prelude.Control.Exception import bracket  #27 (line in Coconut source)
from prelude.Control.Exception import onException  #27 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #36 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #36 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM import throwSTM  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVarIO  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTMVar  #37 (line in Coconut source)


class AsyncCancelled(SomeAsyncException):  #49 (line in Coconut source)
    """The exception cancel throws to an Async's thread."""  #50 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #52 (line in Coconut source)
        return (isinstance)(other, AsyncCancelled)  #52 (line in Coconut source)


    def __hash__(self) -> int:  #54 (line in Coconut source)
        return hash(AsyncCancelled)  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.Tuple['ThreadId', 'STM[Either[BaseException, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __match_args__ = ('asyncThreadId', 'asyncWait')  #57 (line in Coconut source)
        def __new__(cls, asyncThreadId: 'ThreadId', asyncWait: 'STM[Either[BaseException, _coconut_typevar_A_0]]'):  #57 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def asyncThreadId(self) -> 'ThreadId':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def asyncWait(self) -> 'STM[Either[BaseException, _coconut_typevar_A_0]]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.NamedTuple("Async", [("asyncThreadId", 'ThreadId'), ("asyncWait", 'STM[Either[BaseException, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class Async(_coconut_data_fields_Async[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
    """
    data Async a = Async { asyncThreadId :: ThreadId, asyncWait :: STM (Either SomeException a) }
    -- a Functor, as in the async package (fmap applies to the result)
    """  #61 (line in Coconut source)

    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('asyncThreadId', 'asyncWait')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        asyncThreadId: ThreadId  #57 (line in Coconut source)
        asyncWait: STM[Either[BaseException, _coconut_typevar_A_0]]  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (asyncThreadId, asyncWait,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

    @_coconut_tco  #63 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Async[_coconut_typevar_B_0]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(Async)(self.asyncThreadId, fmap(_coconut_partial(fmap, func), self.asyncWait))  #63 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  # type: ignore  #65 (line in Coconut source)
        return (isinstance)(other, Async) and self.asyncThreadId == other.asyncThreadId  # type: ignore  #65 (line in Coconut source)


    def __hash__(self) -> int:  #67 (line in Coconut source)
        return hash(self.asyncThreadId)  #67 (line in Coconut source)


    def __repr__(self) -> str:  #69 (line in Coconut source)
        return "<Async " + repr(self.asyncThreadId) + ">"  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('asyncThreadId', 'asyncWait'))  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def _async_using(fork: _coconut.typing.Callable[[IO], IO], action: T.Any) -> IO:  #72 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var: (bind)(mask(lambda restore: fork((bind)(try_(restore(action), BaseException), (lambda result: atomically(putTMVar(var, result)))))), (lambda tid: pure(Async(tid, readTMVar(var)))))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_using)  #72 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def async_(action: IO[_coconut_typevar_A_1]) -> IO[Async[_coconut_typevar_A_1]]:  #81 (line in Coconut source)
    """
    async :: IO a -> IO (Async a)
    -- starts action in a new thread
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(forkIO, action)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(async_)  #81 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def withAsync(action: IO[_coconut_typevar_A_2], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_2]], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #89 (line in Coconut source)
    """
    withAsync :: IO a -> (Async a -> IO b) -> IO b
    -- runs inner with action running in another thread, and cancels
    --  action when inner finishes (or raises)
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(async_(action), uninterruptibleCancel, inner)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsync)  #89 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #98 (line in Coconut source)

def waitCatchSTM(a: Async[_coconut_typevar_A_3]) -> STM[Either[BaseException, _coconut_typevar_A_3]]:  #98 (line in Coconut source)
    """
    waitCatchSTM :: Async a -> STM (Either SomeException a)
    """  #101 (line in Coconut source)
    return a.asyncWait  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatchSTM)  #98 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def waitSTM(a: Async[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #105 (line in Coconut source)
    """
    waitSTM :: Async a -> STM a
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((bind))(a.asyncWait, _coconut_partial(either, throwSTM, STM.__pure__))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitSTM)  #105 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def pollSTM(a: Async[_coconut_typevar_A_5]) -> STM[Maybe[Either[BaseException, _coconut_typevar_A_5]]]:  #112 (line in Coconut source)
    """
    pollSTM :: Async a -> STM (Maybe (Either SomeException a))
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(a.asyncWait.__fmap__(Just), STM.__pure__(nothing))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pollSTM)  #112 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def wait(a: Async[_coconut_typevar_A_6]) -> IO[_coconut_typevar_A_6]:  #119 (line in Coconut source)
    """
    wait :: Async a -> IO a
    -- waits for a's result, re-raising the exception that ended it, if any
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitSTM(a))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #119 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def waitCatch(a: Async[_coconut_typevar_A_7]) -> IO[Either[BaseException, _coconut_typevar_A_7]]:  #127 (line in Coconut source)
    """
    waitCatch :: Async a -> IO (Either SomeException a)
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitCatchSTM(a))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatch)  #127 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def poll(a: Async[_coconut_typevar_A_8]) -> IO[Maybe[Either[BaseException, _coconut_typevar_A_8]]]:  #134 (line in Coconut source)
    """
    poll :: Async a -> IO (Maybe (Either SomeException a))
    -- Nothing if a hasn't finished
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(pollSTM(a))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poll)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def cancelWith(a: Async[T.Any], exc: BaseException) -> IO[Unit]:  #142 (line in Coconut source)
    """
    cancelWith :: Exception e => Async a -> e -> IO ()
    -- throws exc to a's thread and waits for it to finish
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(throwTo(a.asyncThreadId, exc), waitCatch(a)), pure(()))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelWith)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def cancel(a: Async[T.Any]) -> IO[Unit]:  #150 (line in Coconut source)
    """
    cancel :: Async a -> IO ()
    -- throws AsyncCancelled to a's thread and waits for it to finish
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(cancelWith)(a, AsyncCancelled())  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancel)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def uninterruptibleCancel(a: Async[T.Any]) -> IO[Unit]:  #158 (line in Coconut source)
    """
    uninterruptibleCancel :: Async a -> IO ()
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask_)(cancel(a))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleCancel)  #158 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #165 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def waitEitherSTM(a: Async[_coconut_typevar_A_9], b: Async[_coconut_typevar_B_2]) -> STM[Either[_coconut_typevar_A_9, _coconut_typevar_B_2]]:  #165 (line in Coconut source)
    """
    waitEitherSTM :: Async a -> Async b -> STM (Either a b)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(waitSTM(a).__fmap__(Left), waitSTM(b).__fmap__(Right))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherSTM)  #165 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def waitEither(a: Async[_coconut_typevar_A_10], b: Async[_coconut_typevar_B_3]) -> IO[Either[_coconut_typevar_A_10, _coconut_typevar_B_3]]:  #172 (line in Coconut source)
    """
    waitEither :: Async a -> Async b -> IO (Either a b)
    -- the result of whichever finishes first
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitEitherSTM(a, b))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither)  #172 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def waitEitherCatch(a: Async[_coconut_typevar_A_11], b: Async[_coconut_typevar_B_4]) -> IO[Either[Either[BaseException, _coconut_typevar_A_11], Either[BaseException, _coconut_typevar_B_4]]]:  #180 (line in Coconut source)
    """
    waitEitherCatch :: Async a -> Async b -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(orElse(waitCatchSTM(a).__fmap__(Left), waitCatchSTM(b).__fmap__(Right)))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatch)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def waitEither_(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #187 (line in Coconut source)
    """
    waitEither_ :: Async a -> Async b -> IO ()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(waitEither(a, b), pure(()))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither_)  #187 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def waitBothSTM(a: Async[_coconut_typevar_A_12], b: Async[_coconut_typevar_B_5]) -> STM[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_B_5])]:  #194 (line in Coconut source)
    """
    waitBothSTM :: Async a -> Async b -> STM (a, b)
    -- re-raises the first exception from either, without waiting for the
    --  other
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of((bind))(orElse(waitSTM(a), (seqM)(waitSTM(b), retry)), (lambda x: (bind)(waitSTM(b), (lambda y: STM.__pure__((x, y))))))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBothSTM)  #194 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def waitBoth(a: Async[_coconut_typevar_A_13], b: Async[_coconut_typevar_B_6]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_6])]:  #203 (line in Coconut source)
    """
    waitBoth :: Async a -> Async b -> IO (a, b)
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitBothSTM(a, b))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBoth)  #203 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #210 (line in Coconut source)

def waitAnySTM(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_14]]) -> STM[(_coconut.typing.Tuple[Async[_coconut_typevar_A_14], _coconut_typevar_A_14])]:  #210 (line in Coconut source)
    """
    waitAnySTM :: [Async a] -> STM (Async a, a)
    """  #213 (line in Coconut source)
    return reduce(orElse, [waitSTM(a).__fmap__(lambda x: (a, x)) for a in asyncs], retry)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnySTM)  #210 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def waitAny(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_15]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_15], _coconut_typevar_A_15])]:  #217 (line in Coconut source)
    """
    waitAny :: [Async a] -> IO (Async a, a)
    -- the first of asyncs to finish, and its result
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitAnySTM(asyncs))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAny)  #217 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def waitAnyCatch(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_16]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_16], Either[BaseException, _coconut_typevar_A_16]])]:  #225 (line in Coconut source)
    """
    waitAnyCatch :: [Async a] -> IO (Async a, Either SomeException a)
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(reduce(orElse, [waitCatchSTM(a).__fmap__(lambda x: (a, x)) for a in asyncs], retry))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatch)  #225 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def waitAnyCancel(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_17]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_17], _coconut_typevar_A_17])]:  #232 (line in Coconut source)
    """
    waitAnyCancel :: [Async a] -> IO (Async a, a)
    -- waitAny, then cancels all of asyncs
    """  #236 (line in Coconut source)
    xs = tuple(asyncs)  #237 (line in Coconut source)
    return _coconut_tail_call_of((bind))(onException(waitAny(xs), _cancel_all(xs)), (lambda result: (seqM)(_cancel_all(xs), pure(result))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCancel)  #232 (line in Coconut source)


def _cancel_all(asyncs: T.Tuple[Async, ...]) -> IO:  #241 (line in Coconut source)
    return reduce(seqM, [cancel(a) for a in asyncs], pure(()))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cancel_all)  #241 (line in Coconut source)


class ExceptionInLinkedThread(Exception):  #245 (line in Coconut source)
    """
    data ExceptionInLinkedThread = forall a . ExceptionInLinkedThread (Async a) SomeException
    -- what link throws to the linking thread (a class rather than a data
    --  type, since a data type, being a tuple, can't also be an Exception)
    """  #250 (line in Coconut source)

    def __init__(self, linked: Async, exc: BaseException) -> None:  #252 (line in Coconut source)
        super().__init__(linked, exc)  #253 (line in Coconut source)


    @property  #255 (line in Coconut source)
    def linked(self) -> Async:  #256 (line in Coconut source)
        return self.args[0]  #256 (line in Coconut source)


    @property  #258 (line in Coconut source)
    def exc(self) -> BaseException:  #259 (line in Coconut source)
        return self.args[1]  #259 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #259 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def link(a: Async[T.Any]) -> IO[Unit]:  #262 (line in Coconut source)
    """
    link :: Async a -> IO ()
    -- re-raises any exception that ends a (except AsyncCancelled) in this
    --  thread, wrapped in ExceptionInLinkedThread
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(myThreadId, (lambda me: forkIO((bind)(waitCatch(a), (lambda result: (throwTo(me, ExceptionInLinkedThread(a, result.x)) if (isinstance)(result, Left) and not ((isinstance)(result.x, AsyncCancelled)) else pure(()))))))), pure(()))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #262 (line in Coconut source)


def _run_all(actions: _coconut.typing.Iterable[T.Any]) -> T.Tuple[T.Any, ...]:  #275 (line in Coconut source)
    return (tuple)(thread_map(unIO, actions))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #275 (line in Coconut source)


if TYPE_CHECKING:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    def _map_concurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #279 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #279 (line in Coconut source)
else:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    @_coconut_mark_as_match  #280 (line in Coconut source)
    def _map_concurrently(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #279 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #279 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #279 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #279 (line in Coconut source)
        if not _coconut_match_check_0:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #281 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                func = _coconut_sentinel  #281 (line in Coconut source)
                xs = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #281 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #281 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, _Mapping):  #281 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_0  #281 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #281 (line in Coconut source)
                    func = _coconut_match_set_name_func  #281 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #281 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #281 (line in Coconut source)

            if _coconut_match_check_0:  #281 (line in Coconut source)

                    return _coconut_frozendict({k: v for k, v in zip(xs.keys(), _run_all((map)(func, xs.values())))})  #282 (line in Coconut source)

        if not _coconut_match_check_0:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #283 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #283 (line in Coconut source)
                func = _coconut_sentinel  #283 (line in Coconut source)
                xs = _coconut_sentinel  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #283 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #283 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #283 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_0 = True  #283 (line in Coconut source)
            if _coconut_match_check_0:  #283 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #283 (line in Coconut source)
                    func = _coconut_match_set_name_func  #283 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #283 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #283 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(xs, "__traverse__")):  #283 (line in Coconut source)
                _coconut_match_check_0 = False  #283 (line in Coconut source)

            if _coconut_match_check_0:  #283 (line in Coconut source)

                    if TYPE_CHECKING:  #283 (line in Coconut source)
                        assert (defines)(xs, "__traverse__")  #283 (line in Coconut source)
                    from prelude.Control.Monad.State import evalState  # rebuild a general Traversable by traversing it with a supply of results  #284 (line in Coconut source)
                    from prelude.Control.Monad.State import state  #285 (line in Coconut source)
                    results = _run_all((map)(func, toList(xs)))  #286 (line in Coconut source)
                    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #287 (line in Coconut source)
                        if TYPE_CHECKING:  #287 (line in Coconut source)
                            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #287 (line in Coconut source)
                        else:  #287 (line in Coconut source)
                            try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #287 (line in Coconut source)
                            except _coconut.NameError: pass  #287 (line in Coconut source)
                        @_coconut_mark_as_match  #287 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)
                            _coconut_match_check_1 = False  #287 (line in Coconut source)
                            _coconut_match_temp_4 = False  #287 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #287 (line in Coconut source)
                            _coconut_match_set_name_rs = _coconut_sentinel  #287 (line in Coconut source)
                            if TYPE_CHECKING:  #287 (line in Coconut source)
                                r = _coconut_sentinel  #287 (line in Coconut source)
                                rs = _coconut_sentinel  #287 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #287 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #287 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #287 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable):  #287 (line in Coconut source)
                                    _coconut_match_temp_4 = not (_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #287 (line in Coconut source)
                                    _coconut_match_temp_5 = _coconut.list(_coconut_match_args[0])  #287 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_5) >= 1:  #287 (line in Coconut source)
                                        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #287 (line in Coconut source)
                                        _coconut_match_temp_6 = _coconut_match_temp_5[1:]  #287 (line in Coconut source)
                                        _coconut_match_set_name_rs = _coconut_match_temp_6  #287 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                            _coconut_match_check_1 = True  #287 (line in Coconut source)
                            if _coconut_match_check_1:  #287 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #287 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #287 (line in Coconut source)
                                if _coconut_match_set_name_rs is not _coconut_sentinel:  #287 (line in Coconut source)
                                    rs = _coconut_match_set_name_rs  #287 (line in Coconut source)
                            if _coconut_match_check_1 and (_coconut_match_temp_4):  #287 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'evalState(method(xs, "__traverse__")(_ => state(def ((r, *rs)) => (r, rs))), results)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #287 (line in Coconut source)
                            if _coconut_match_check_1 is False:  #287 (line in Coconut source)
                                raise _coconut_FunctionMatchError('evalState(method(xs, "__traverse__")(_ => state(def ((r, *rs)) => (r, rs))), results)', _coconut_match_args)  #287 (line in Coconut source)
                            return (r, rs)  #287 (line in Coconut source)

                        return _coconut_lambda_0  #287 (line in Coconut source)
                    return _coconut_tail_call_of(evalState)(method(xs, "__traverse__")(lambda _: state(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))), results)  #287 (line in Coconut source)

        if not _coconut_match_check_0:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #288 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #288 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #288 (line in Coconut source)
                func = _coconut_sentinel  #288 (line in Coconut source)
                xs = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #288 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #288 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #288 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_0 = True  #288 (line in Coconut source)
            if _coconut_match_check_0:  #288 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #288 (line in Coconut source)
                    func = _coconut_match_set_name_func  #288 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #288 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #288 (line in Coconut source)

            if _coconut_match_check_0:  #288 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(xs, _run_all((map)(func, toList(xs))))  #288 (line in Coconut source)



        if _coconut_match_check_0 is False:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_concurrently:', _coconut_match_args)  #279 (line in Coconut source)




@_coconut_tco  #291 (line in Coconut source)
def mapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> IO:  #291 (line in Coconut source)
    """
    mapConcurrently :: Traversable t => (a -> IO b) -> t a -> IO (t b)
    -- runs func(x) for every x at once, and collects the results in the
    --  shape of xs
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _map_concurrently(func, xs))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently)  #291 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def mapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #300 (line in Coconut source)
    """
    mapConcurrently_ :: Foldable f => (a -> IO b) -> f a -> IO ()
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_all((map)(func, toList(xs))) and ())  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently_)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def forConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #307 (line in Coconut source)
    """
    forConcurrently :: Traversable t => t a -> (a -> IO b) -> IO (t b)
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently)(func, xs)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def forConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[Unit]:  #314 (line in Coconut source)
    """
    forConcurrently_ :: Foldable f => f a -> (a -> IO b) -> IO ()
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently_)(func, xs)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently_)  #314 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def replicateConcurrently(n: int, action: IO[_coconut_typevar_A_18]) -> IO[T.List[_coconut_typevar_A_18]]:  #321 (line in Coconut source)
    """
    replicateConcurrently :: Int -> IO a -> IO [a]
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (list)(_run_all((action,) * max(n, 0))))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently)  #321 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def replicateConcurrently_(n: int, action: IO[T.Any]) -> IO[Unit]:  #328 (line in Coconut source)
    """
    replicateConcurrently_ :: Int -> IO a -> IO ()
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_all((action,) * max(n, 0)) and ())  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently_)  #328 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def concurrently(a: IO[_coconut_typevar_A_19], b: IO[_coconut_typevar_B_7]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_19, _coconut_typevar_B_7])]:  #335 (line in Coconut source)
    """
    concurrently :: IO a -> IO b -> IO (a, b)
    -- runs a and b at once; if either raises, the other is cancelled and
    --  the exception re-raised
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitBoth(aa, bb)))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently)  #335 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def concurrently_(a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #344 (line in Coconut source)
    """
    concurrently_ :: IO a -> IO b -> IO ()
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(concurrently(a, b), pure(()))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently_)  #344 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #351 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def race(a: IO[_coconut_typevar_A_20], b: IO[_coconut_typevar_B_8]) -> IO[Either[_coconut_typevar_A_20, _coconut_typevar_B_8]]:  #351 (line in Coconut source)
    """
    race :: IO a -> IO b -> IO (Either a b)
    -- runs a and b at once, and returns Left(result of a) or
    --  Right(result of b), whichever finishes first, cancelling the other
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitEither(aa, bb)))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race)  #351 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def race_(a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #360 (line in Coconut source)
    """
    race_ :: IO a -> IO b -> IO ()
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(race(a, b), pure(()))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race_)  #360 (line in Coconut source)


class Concurrently(_coconut.collections.namedtuple("Concurrently", ('runConcurrently',)), Wrapper):  #367 (line in Coconut source)
    """
    newtype Concurrently a = Concurrently {runConcurrently :: IO a}
    -- an Applicative whose (<*>) runs both sides concurrently, and an
    --  Alternative whose (<|>) races them, so that e.g.
    --  traverse(Concurrently ..> ..., xs) runs everything at once
    """  #373 (line in Coconut source)
    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)

    @_coconut_tco  #374 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Concurrently:  #374 (line in Coconut source)
        return _coconut_tail_call_of(Concurrently)(fmap(func, self.runConcurrently))  #374 (line in Coconut source)


    @staticmethod  #376 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #377 (line in Coconut source)
        return _coconut_tail_call_of(Concurrently)(IO(lambda: x))  #377 (line in Coconut source)


    @_coconut_tco  #379 (line in Coconut source)
    def __ap__(self, other: Concurrently) -> Concurrently:  #379 (line in Coconut source)
        if TYPE_CHECKING:  #380 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #380 (line in Coconut source)
        else:  #380 (line in Coconut source)
            @_coconut_tco  #380 (line in Coconut source)
            @_coconut_mark_as_match  #380 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #380 (line in Coconut source)
                _coconut_match_check_2 = False  #380 (line in Coconut source)
                _coconut_match_temp_9 = False  #380 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #380 (line in Coconut source)
                if TYPE_CHECKING:  #380 (line in Coconut source)
                    f = _coconut_sentinel  #380 (line in Coconut source)
                    x = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #380 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #380 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #380 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #380 (line in Coconut source)
                if _coconut_match_args_len == 1:  #380 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #380 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #380 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)  #380 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_10[0]  #380 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[1]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_2 = True  #380 (line in Coconut source)
                if _coconut_match_check_2:  #380 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #380 (line in Coconut source)
                        f = _coconut_match_set_name_f  #380 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #380 (line in Coconut source)
                        x = _coconut_match_set_name_x  #380 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_9):  #380 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #380 (line in Coconut source)
                if _coconut_match_check_2 is False:  #380 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))', _coconut_match_args)  #380 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #380 (line in Coconut source)

        return _coconut_tail_call_of(Concurrently)((fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), concurrently(self.runConcurrently, other.runConcurrently)))  #380 (line in Coconut source)


    @_coconut_tco  #382 (line in Coconut source)
    def __alt__(self, other: Concurrently) -> Concurrently:  #382 (line in Coconut source)
        return _coconut_tail_call_of(Concurrently)((fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #383 (line in Coconut source)


    @_coconut_tco  #385 (line in Coconut source)
    def __mappend__(self, other: Concurrently) -> Concurrently:  #385 (line in Coconut source)
        from prelude.base.classes import mappend  #386 (line in Coconut source)
        if TYPE_CHECKING:  #387 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #387 (line in Coconut source)
        else:  #387 (line in Coconut source)
            @_coconut_tco  #387 (line in Coconut source)
            @_coconut_mark_as_match  #387 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #387 (line in Coconut source)
                _coconut_match_check_3 = False  #387 (line in Coconut source)
                _coconut_match_temp_11 = False  #387 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #387 (line in Coconut source)
                if TYPE_CHECKING:  #387 (line in Coconut source)
                    x = _coconut_sentinel  #387 (line in Coconut source)
                    y = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #387 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #387 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #387 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #387 (line in Coconut source)
                if _coconut_match_args_len == 1:  #387 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #387 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #387 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)  #387 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #387 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_12[1]  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_3 = True  #387 (line in Coconut source)
                if _coconut_match_check_3:  #387 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #387 (line in Coconut source)
                        x = _coconut_match_set_name_x  #387 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #387 (line in Coconut source)
                        y = _coconut_match_set_name_y  #387 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_11):  #387 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #387 (line in Coconut source)
                if _coconut_match_check_3 is False:  #387 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))', _coconut_match_args)  #387 (line in Coconut source)
                return _coconut_tail_call_of(mappend)(x, y)  #387 (line in Coconut source)

        return _coconut_tail_call_of(Concurrently)((fmap)(((lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), concurrently(self.runConcurrently, other.runConcurrently)))  #387 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #387 (line in Coconut source)

runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #390 (line in Coconut source)
asyncThreadId = ((lambda _coconut_obj: _coconut_obj.asyncThreadId) if TYPE_CHECKING else _coconut.operator.attrgetter("asyncThreadId"))  #391 (line in Coconut source)


__all__ = ["Async", "AsyncCancelled", "async_", "withAsync", "asyncThreadId", "wait", "waitCatch", "poll", "cancel", "cancelWith", "uninterruptibleCancel", "waitSTM", "waitCatchSTM", "pollSTM", "waitEither", "waitEitherCatch", "waitEither_", "waitEitherSTM", "waitBoth", "waitBothSTM", "waitAny", "waitAnyCatch", "waitAnyCancel", "waitAnySTM", "link", "ExceptionInLinkedThread", "mapConcurrently", "mapConcurrently_", "forConcurrently", "forConcurrently_", "replicateConcurrently", "replicateConcurrently_", "concurrently", "concurrently_", "race", "race_", "Concurrently", "runConcurrently"]  #394 (line in Coconut source)
