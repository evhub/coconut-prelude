#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x38df6afb

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.base.foldable import mapM  #24 (line in Coconut source)
from prelude.base.foldable import mapM_  #24 (line in Coconut source)
from prelude.base.do_notation import do  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.newtype import Wrapper  #27 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #28 (line in Coconut source)
from prelude.Control.Exception import mask  #28 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #28 (line in Coconut source)
from prelude.Control.Exception import try_  #28 (line in Coconut source)
from prelude.Control.Exception import throwTo  #28 (line in Coconut source)
from prelude.Control.Exception import throwIO  #28 (line in Coconut source)
from prelude.Control.Exception import bracket  #28 (line in Coconut source)
from prelude.Control.Exception import onException  #28 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #38 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #38 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #38 (line in Coconut source)
from prelude.Control.Concurrent import forkOS  #38 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #38 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #39 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #39 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #39 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #39 (line in Coconut source)
from prelude.Control.Monad import replicateM  #40 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #41 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #41 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #41 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #41 (line in Coconut source)
from prelude.Control.Concurrent.STM import throwSTM  #41 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVarIO  #41 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  #41 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTMVar  #41 (line in Coconut source)


class AsyncCancelled(SomeAsyncException):  #53 (line in Coconut source)
    """The exception cancel throws to an Async's thread."""  #54 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #56 (line in Coconut source)
        return (isinstance)(other, AsyncCancelled)  #56 (line in Coconut source)


    def __hash__(self) -> int:  #58 (line in Coconut source)
        return hash(AsyncCancelled)  #58 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #58 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #61 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.Tuple['ThreadId', 'STM[Either[BaseException, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __match_args__ = ('asyncThreadId', 'asyncWait')  #61 (line in Coconut source)
        def __new__(cls, asyncThreadId: 'ThreadId', asyncWait: 'STM[Either[BaseException, _coconut_typevar_A_0]]'):  #61 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def asyncThreadId(self) -> 'ThreadId':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def asyncWait(self) -> 'STM[Either[BaseException, _coconut_typevar_A_0]]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.NamedTuple("Async", [("asyncThreadId", 'ThreadId'), ("asyncWait", 'STM[Either[BaseException, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class Async(_coconut_data_fields_Async[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
    """
    data Async a = Async { asyncThreadId :: ThreadId, asyncWait :: STM (Either SomeException a) }
    -- a Functor, as in the async package (fmap applies to the result)
    """  #65 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('asyncThreadId', 'asyncWait')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        asyncThreadId: ThreadId  #61 (line in Coconut source)
        asyncWait: STM[Either[BaseException, _coconut_typevar_A_0]]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (asyncThreadId, asyncWait,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Async[_coconut_typevar_B_0]:  #67 (line in Coconut source)
        return Async(self.asyncThreadId, fmap(_coconut_partial(fmap, func), self.asyncWait))  #67 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  # type: ignore  #69 (line in Coconut source)
        return (isinstance)(other, Async) and self.asyncThreadId == other.asyncThreadId  # type: ignore  #69 (line in Coconut source)


    def __hash__(self) -> int:  #71 (line in Coconut source)
        return hash(self.asyncThreadId)  #71 (line in Coconut source)


    def __repr__(self) -> str:  #73 (line in Coconut source)
        return "<Async " + repr(self.asyncThreadId) + ">"  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('asyncThreadId', 'asyncWait'))  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def _async_using(fork: _coconut.typing.Callable[[IO], IO], action: T.Any) -> IO:  #76 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var: (bind)(  #77 (line in Coconut source)
        mask(  #78 (line in Coconut source)
            lambda restore: fork((bind)(try_(restore(action), BaseException), (lambda result: atomically(putTMVar(var, result)))))),  #79 (line in Coconut source)
        (lambda tid: pure(Async(tid, readTMVar(var)))))))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_using)  #76 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def async_(action: IO[_coconut_typevar_A_1]) -> IO[Async[_coconut_typevar_A_1]]:  #85 (line in Coconut source)
    """
    async :: IO a -> IO (Async a)
    -- starts action in a new thread
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(forkIO, action)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(async_)  #85 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def withAsync(action: IO[_coconut_typevar_A_2], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_2]], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #93 (line in Coconut source)
    """
    withAsync :: IO a -> (Async a -> IO b) -> IO b
    -- runs inner with action running in another thread, and cancels
    --  action when inner finishes (or raises)
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: bracket(async_(restore(action)), uninterruptibleCancel, lambda a: restore(inner(a))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsync)  #93 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #102 (line in Coconut source)

def waitCatchSTM(a: Async[_coconut_typevar_A_3]) -> STM[Either[BaseException, _coconut_typevar_A_3]]:  #102 (line in Coconut source)
    """
    waitCatchSTM :: Async a -> STM (Either SomeException a)
    """  #105 (line in Coconut source)
    return a.asyncWait  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatchSTM)  #102 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def waitSTM(a: Async[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #109 (line in Coconut source)
    """
    waitSTM :: Async a -> STM a
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of((bind))(a.asyncWait, _coconut_partial(either, throwSTM, STM.__pure__))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitSTM)  #109 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def pollSTM(a: Async[_coconut_typevar_A_5]) -> STM[Maybe[Either[BaseException, _coconut_typevar_A_5]]]:  #116 (line in Coconut source)
    """
    pollSTM :: Async a -> STM (Maybe (Either SomeException a))
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(a.asyncWait.__fmap__(Just), STM.__pure__(nothing))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pollSTM)  #116 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def wait(a: Async[_coconut_typevar_A_6]) -> IO[_coconut_typevar_A_6]:  #123 (line in Coconut source)
    """
    wait :: Async a -> IO a
    -- waits for a's result, re-raising the exception that ended it, if any
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitSTM(a))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #123 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def waitCatch(a: Async[_coconut_typevar_A_7]) -> IO[Either[BaseException, _coconut_typevar_A_7]]:  #131 (line in Coconut source)
    """
    waitCatch :: Async a -> IO (Either SomeException a)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitCatchSTM(a))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatch)  #131 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def poll(a: Async[_coconut_typevar_A_8]) -> IO[Maybe[Either[BaseException, _coconut_typevar_A_8]]]:  #138 (line in Coconut source)
    """
    poll :: Async a -> IO (Maybe (Either SomeException a))
    -- Nothing if a hasn't finished
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(pollSTM(a))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poll)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def cancelWith(a: Async[T.Any], exc: BaseException) -> IO[Unit]:  #146 (line in Coconut source)
    """
    cancelWith :: Exception e => Async a -> e -> IO ()
    -- throws exc to a's thread and waits for it to finish
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(throwTo(a.asyncThreadId, exc), waitCatch(a)), pure(()))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelWith)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def cancel(a: Async[T.Any]) -> IO[Unit]:  #154 (line in Coconut source)
    """
    cancel :: Async a -> IO ()
    -- throws AsyncCancelled to a's thread and waits for it to finish
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(cancelWith)(a, AsyncCancelled())  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancel)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def uninterruptibleCancel(a: Async[T.Any]) -> IO[Unit]:  #162 (line in Coconut source)
    """
    uninterruptibleCancel :: Async a -> IO ()
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask_)(cancel(a))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleCancel)  #162 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def waitEitherSTM(a: Async[_coconut_typevar_A_9], b: Async[_coconut_typevar_B_2]) -> STM[Either[_coconut_typevar_A_9, _coconut_typevar_B_2]]:  #169 (line in Coconut source)
    """
    waitEitherSTM :: Async a -> Async b -> STM (Either a b)
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(waitSTM(a).__fmap__(Left), waitSTM(b).__fmap__(Right))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherSTM)  #169 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def waitEither(a: Async[_coconut_typevar_A_10], b: Async[_coconut_typevar_B_3]) -> IO[Either[_coconut_typevar_A_10, _coconut_typevar_B_3]]:  #176 (line in Coconut source)
    """
    waitEither :: Async a -> Async b -> IO (Either a b)
    -- the result of whichever finishes first
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitEitherSTM(a, b))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither)  #176 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def waitEitherCatch(a: Async[_coconut_typevar_A_11], b: Async[_coconut_typevar_B_4]) -> IO[Either[Either[BaseException, _coconut_typevar_A_11], Either[BaseException, _coconut_typevar_B_4]]]:  #184 (line in Coconut source)
    """
    waitEitherCatch :: Async a -> Async b -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitEitherCatchSTM(a, b))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatch)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def waitEither_(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #191 (line in Coconut source)
    """
    waitEither_ :: Async a -> Async b -> IO ()
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(waitEither(a, b), pure(()))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither_)  #191 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #198 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def waitBothSTM(a: Async[_coconut_typevar_A_12], b: Async[_coconut_typevar_B_5]) -> STM[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_B_5])]:  #198 (line in Coconut source)
    """
    waitBothSTM :: Async a -> Async b -> STM (a, b)
    -- re-raises the first exception from either, without waiting for the
    --  other
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of((bind))(orElse(waitSTM(a), (seqM)(waitSTM(b), retry)), (lambda x: (bind)(waitSTM(b), (lambda y: STM.__pure__((x, y))))))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBothSTM)  #198 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def waitBoth(a: Async[_coconut_typevar_A_13], b: Async[_coconut_typevar_B_6]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_6])]:  #207 (line in Coconut source)
    """
    waitBoth :: Async a -> Async b -> IO (a, b)
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitBothSTM(a, b))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBoth)  #207 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #214 (line in Coconut source)

def waitAnySTM(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_14]]) -> STM[(_coconut.typing.Tuple[Async[_coconut_typevar_A_14], _coconut_typevar_A_14])]:  #214 (line in Coconut source)
    """
    waitAnySTM :: [Async a] -> STM (Async a, a)
    """  #217 (line in Coconut source)
    return reduce(orElse, [waitSTM(a).__fmap__(lambda x: (a, x)) for a in asyncs], retry)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnySTM)  #214 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def waitAny(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_15]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_15], _coconut_typevar_A_15])]:  #221 (line in Coconut source)
    """
    waitAny :: [Async a] -> IO (Async a, a)
    -- the first of asyncs to finish, and its result
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitAnySTM(asyncs))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAny)  #221 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def waitAnyCatch(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_16]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_16], Either[BaseException, _coconut_typevar_A_16]])]:  #229 (line in Coconut source)
    """
    waitAnyCatch :: [Async a] -> IO (Async a, Either SomeException a)
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitAnyCatchSTM(asyncs))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatch)  #229 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def waitAnyCancel(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_17]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_17], _coconut_typevar_A_17])]:  #236 (line in Coconut source)
    """
    waitAnyCancel :: [Async a] -> IO (Async a, a)
    -- waitAny, then cancels all of asyncs
    """  #240 (line in Coconut source)
    xs = tuple(asyncs)  #241 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitAny(xs), xs)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCancel)  #236 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def _then_cancel(waiting: IO[_coconut_typevar_A_18], asyncs: _coconut.typing.Iterable[Async[T.Any]]) -> IO[_coconut_typevar_A_18]:  #245 (line in Coconut source)
    """waiting, and then (whether or not it raises) cancelMany(asyncs)."""  #246 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    def _coconut_lambda_0(result: _coconut_typevar_A_18):  #247 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(cancelMany(asyncs), pure(result))  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut_typevar_A_18": lambda: _coconut_typevar_A_18})  #247 (line in Coconut source)



    return _coconut_tail_call_of((bind))(onException(waiting, cancelMany(asyncs)), (_coconut_lambda_0))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then_cancel)  #245 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def cancelMany(asyncs: _coconut.typing.Iterable[Async[T.Any]]) -> IO[Unit]:  #250 (line in Coconut source)
    """
    cancelMany :: [Async a] -> IO ()
    -- cancels them all, and then waits for them all to finish
    """  #254 (line in Coconut source)
    _coconut_where_xs_0 = tuple(asyncs)  #256 (line in Coconut source)


    return _coconut_tail_call_of((seqM))(mapM_(lambda a: throwTo(a.asyncThreadId, AsyncCancelled()), _coconut_where_xs_0), mapM_(waitCatch, _coconut_where_xs_0))  #255 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelMany)  #250 (line in Coconut source)


class ExceptionInLinkedThread(Exception):  #259 (line in Coconut source)
    """
    data ExceptionInLinkedThread = forall a . ExceptionInLinkedThread (Async a) SomeException
    -- what link throws to the linking thread (a class rather than a data
    --  type, since a data type, being a tuple, can't also be an Exception)
    """  #264 (line in Coconut source)

    def __init__(self, linked: Async, exc: BaseException) -> None:  #266 (line in Coconut source)
        super().__init__(linked, exc)  #267 (line in Coconut source)


    @property  #269 (line in Coconut source)
    def linked(self) -> Async:  #270 (line in Coconut source)
        return self.args[0]  #270 (line in Coconut source)


    @property  #272 (line in Coconut source)
    def exc(self) -> BaseException:  #273 (line in Coconut source)
        return self.args[1]  #273 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #273 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #273 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def _link_to(target: ThreadId, pred: _coconut.typing.Callable[[BaseException], bool], a: Async[T.Any]) -> IO[Unit]:  #276 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(forkIO((bind)(waitCatch(a), (lambda result: (  #277 (line in Coconut source)
        throwTo(target, ExceptionInLinkedThread(a, result.x)) if (isinstance)(result, Left) and pred(result.x)  #278 (line in Coconut source)
        else pure(()))))),  #279 (line in Coconut source)
        pure(()))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_link_to)  #276 (line in Coconut source)


def _not_cancelled(exc: BaseException) -> bool:  #283 (line in Coconut source)
    return not ((isinstance)(exc, AsyncCancelled))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_cancelled)  #283 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def linkOnly(pred: _coconut.typing.Callable[[BaseException], bool], a: Async[T.Any]) -> IO[Unit]:  #286 (line in Coconut source)
    """
    linkOnly :: (SomeException -> Bool) -> Async a -> IO ()
    -- re-raises any exception that ends a and satisfies pred in this
    --  thread, wrapped in ExceptionInLinkedThread
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of((bind))(myThreadId, (lambda me: _link_to(me, pred, a)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkOnly)  #286 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def link(a: Async[T.Any]) -> IO[Unit]:  #295 (line in Coconut source)
    """
    link :: Async a -> IO ()
    -- linkOnly, for every exception but AsyncCancelled
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(linkOnly)(_not_cancelled, a)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #295 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def link2Only(pred: _coconut.typing.Callable[[BaseException], bool], a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #303 (line in Coconut source)
    """
    link2Only :: (SomeException -> Bool) -> Async a -> Async b -> IO ()
    -- an exception that ends one of them and satisfies pred is thrown to
    --  the other, wrapped in ExceptionInLinkedThread
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_link_to(b.asyncThreadId, pred, a), _link_to(a.asyncThreadId, pred, b))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link2Only)  #303 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def link2(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #312 (line in Coconut source)
    """
    link2 :: Async a -> Async b -> IO ()
    -- link2Only, for every exception but AsyncCancelled
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(link2Only)(_not_cancelled, a, b)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link2)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _run_all(actions: _coconut.typing.Iterable[T.Any]) -> IO[T.Tuple[T.Any, ...]]:  #320 (line in Coconut source)
    """
    Runs every action at once, each in its own thread. If one raises, or
    this thread is killed, they're all cancelled.
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: _run_masked(tuple(actions), restore))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #320 (line in Coconut source)


@do  #328 (line in Coconut source)
async def _run_masked(actions: T.Tuple[T.Any, ...], restore: _coconut.typing.Callable[[IO], IO]) -> IO[T.Tuple[T.Any, ...]]:  #329 (line in Coconut source)
# (a Chan, so that nobody has to wait for this thread to look at a result that it no longer wants)
    finished: Chan[(_coconut.typing.Tuple[int, Either[BaseException, T.Any]])] = await newChan  #331 (line in Coconut source)
    report = lambda i, action: (bind)(try_(restore(action), BaseException), (lambda result: writeChan(finished, (i, result))))  #332 (line in Coconut source)
    threads: T.List[Async] = await mapM(async_, [report(i, action) for i, action in enumerate(actions)])  #333 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #334 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
        _coconut_match_check_0 = False  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #334 (line in Coconut source)
            i = _coconut_sentinel  #334 (line in Coconut source)
            result = _coconut_sentinel  #334 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
        if _coconut_match_args_len == 1:  #334 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #334 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #334 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_0[0]  #334 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_0[1]  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_0 = True  #334 (line in Coconut source)
        if _coconut_match_check_0:  #334 (line in Coconut source)
            i = _coconut_match_set_name_i  #334 (line in Coconut source)
            result = _coconut_match_set_name_result  #334 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #334 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'next_result = readChan(finished) `bind` (def ((i, result)) => either(throwIO, x => pure((i, x)), result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #334 (line in Coconut source)
        if _coconut_match_check_0 is False:  #334 (line in Coconut source)
            raise _coconut_FunctionMatchError('next_result = readChan(finished) `bind` (def ((i, result)) => either(throwIO, x => pure((i, x)), result))', _coconut_match_args, _coconut_match_kwargs)  #334 (line in Coconut source)
        return _coconut_tail_call_of(either)(throwIO, lambda x: pure((i, x)), result)  #334 (line in Coconut source)

    next_result = (bind)(readChan(finished), (_coconut_lambda_1))  #334 (line in Coconut source)
    cancel_all = uninterruptibleMask_(cancelMany(threads))  #335 (line in Coconut source)
    results = await ((onException)(restore(replicateM(len(actions), next_result)), cancel_all))  #336 (line in Coconut source)
    return pure(tuple((x for _, x in sorted(results, key=_coconut.operator.itemgetter((0))))))  #337 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_masked)  #328 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def mapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> IO:  #340 (line in Coconut source)
        """
    mapConcurrently :: Traversable t => (a -> IO b) -> t a -> IO (t b)
    -- runs func(x) for every x at once, and collects the results in the
    --  shape of xs; if one raises, the others are cancelled
    """  #340 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #347 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #347 (line in Coconut source)
            _coconut_case_xs_0 = xs  #347 (line in Coconut source)
            return (fmap)(  #347 (line in Coconut source)
                lambda rs: _coconut_frozendict({k: r for k, r in zip(_coconut_case_xs_0.keys(), rs)}),  #348 (line in Coconut source)
                _run_all((map)(func, _coconut_case_xs_0.values())))  #347 (line in Coconut source)
        _coconut_case_xs_1 = xs  #350 (line in Coconut source)
        if (defines)(_coconut_case_xs_1, "__traverse__"):  #350 (line in Coconut source)
            from prelude.Control.Monad.State import evalState  # rebuild a general Traversable by traversing it with a supply of results  #351 (line in Coconut source)
            from prelude.Control.Monad.State import state  #352 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #353 (line in Coconut source)
                if TYPE_CHECKING:  #353 (line in Coconut source)
                    _ = _coconut.typing.cast(_coconut.typing.Any, None)  #353 (line in Coconut source)
                else:  #353 (line in Coconut source)
                    try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #353 (line in Coconut source)
                    except _coconut.NameError: pass  #353 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #353 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)
                    _coconut_match_check_1 = False  #353 (line in Coconut source)
                    if TYPE_CHECKING:  #353 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_sentinel  #353 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut_sentinel  #353 (line in Coconut source)
                        r = _coconut_sentinel  #353 (line in Coconut source)
                        rs = _coconut_sentinel  #353 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #353 (line in Coconut source)
                        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #353 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.list(_coconut_match_args[0])  #353 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_1) >= 1:  #353 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_1[0]  #353 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_match_temp_1[1:]  #353 (line in Coconut source)
                                _coconut_match_set_name_rs = _coconut_match_temp_2  #353 (line in Coconut source)
                                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                                    _coconut_match_check_1 = True  #353 (line in Coconut source)
                    if _coconut_match_check_1:  #353 (line in Coconut source)
                        r = _coconut_match_set_name_r  #353 (line in Coconut source)
                        rs = _coconut_match_set_name_rs  #353 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #353 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap(evalState$(method(xs, "__traverse__")(_ => state(def ((r, *rs)) => (r, rs)))), _run_all(toList(xs) |> map$(func)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #353 (line in Coconut source)
                        raise _coconut_FunctionMatchError('fmap(evalState$(method(xs, "__traverse__")(_ => state(def ((r, *rs)) => (r, rs)))), _run_all(toList(xs) |> map$(func)))', _coconut_match_args, _coconut_match_kwargs)  #353 (line in Coconut source)
                    return (r, rs)  #353 (line in Coconut source)

                return _coconut_lambda_2  #353 (line in Coconut source)
            return fmap(_coconut_lambda_partial(evalState, method(_coconut_case_xs_1, "__traverse__")(lambda _: state(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))))), _run_all((map)(func, toList(_coconut_case_xs_1))))  #353 (line in Coconut source)
        _coconut_case_xs_2 = _coconut_sentinel  #354 (line in Coconut source)
        return (fmap)(_coconut_partial(rebuild, _coconut_case_xs_2), _run_all((map)(func, toList(_coconut_case_xs_2))))  #354 (line in Coconut source)


else:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "xs": 'T.Any', "return": 'IO'})  #345 (line in Coconut source)
    def mapConcurrently(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)
        """
    mapConcurrently :: Traversable t => (a -> IO b) -> t a -> IO (t b)
    -- runs func(x) for every x at once, and collects the results in the
    --  shape of xs; if one raises, the others are cancelled
    """  #340 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #340 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #340 (line in Coconut source)
        if not _coconut_match_check_2:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #347 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #347 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #347 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, _Mapping):  #347 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #347 (line in Coconut source)
                    if not _coconut_match_kwargs:  #347 (line in Coconut source)
                        _coconut_match_check_2 = True  #347 (line in Coconut source)
            if _coconut_match_check_2:  #347 (line in Coconut source)
                func = _coconut_match_set_name_func  #347 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #347 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #347 (line in Coconut source)
                    lambda rs: _coconut_frozendict({k: r for k, r in zip(xs.keys(), rs)}),  #348 (line in Coconut source)
                    _run_all((map)(func, xs.values())))  #347 (line in Coconut source)

        if not _coconut_match_check_2:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #350 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #350 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #350 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_6  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_2 = True  #350 (line in Coconut source)
            if _coconut_match_check_2:  #350 (line in Coconut source)
                func = _coconut_match_set_name_func  #350 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #350 (line in Coconut source)
                if (defines)(xs, "__traverse__"):  #350 (line in Coconut source)

                    from prelude.Control.Monad.State import evalState  # rebuild a general Traversable by traversing it with a supply of results  #351 (line in Coconut source)
                    from prelude.Control.Monad.State import state  #352 (line in Coconut source)
                    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #353 (line in Coconut source)
                        if TYPE_CHECKING:  #353 (line in Coconut source)
                            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #353 (line in Coconut source)
                        else:  #353 (line in Coconut source)
                            try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #353 (line in Coconut source)
                            except _coconut.NameError: pass  #353 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #353 (line in Coconut source)
                        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)
                            _coconut_match_check_1 = False  #353 (line in Coconut source)
                            if TYPE_CHECKING:  #353 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_sentinel  #353 (line in Coconut source)
                                _coconut_match_set_name_rs = _coconut_sentinel  #353 (line in Coconut source)
                                r = _coconut_sentinel  #353 (line in Coconut source)
                                rs = _coconut_sentinel  #353 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #353 (line in Coconut source)
                                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #353 (line in Coconut source)
                                    _coconut_match_temp_1 = _coconut.list(_coconut_match_args[0])  #353 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_1) >= 1:  #353 (line in Coconut source)
                                        _coconut_match_set_name_r = _coconut_match_temp_1[0]  #353 (line in Coconut source)
                                        _coconut_match_temp_2 = _coconut_match_temp_1[1:]  #353 (line in Coconut source)
                                        _coconut_match_set_name_rs = _coconut_match_temp_2  #353 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #353 (line in Coconut source)
                                            _coconut_match_check_1 = True  #353 (line in Coconut source)
                            if _coconut_match_check_1:  #353 (line in Coconut source)
                                r = _coconut_match_set_name_r  #353 (line in Coconut source)
                                rs = _coconut_match_set_name_rs  #353 (line in Coconut source)
                            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #353 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap(evalState$(method(xs, "__traverse__")(_ => state(def ((r, *rs)) => (r, rs)))), _run_all(toList(xs) |> map$(func)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)
                            if _coconut_match_check_1 is False:  #353 (line in Coconut source)
                                raise _coconut_FunctionMatchError('fmap(evalState$(method(xs, "__traverse__")(_ => state(def ((r, *rs)) => (r, rs)))), _run_all(toList(xs) |> map$(func)))', _coconut_match_args, _coconut_match_kwargs)  #353 (line in Coconut source)
                            return (r, rs)  #353 (line in Coconut source)

                        return _coconut_lambda_2  #353 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(_coconut_lambda_partial(evalState, method(xs, "__traverse__")(lambda _: state(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))))), _run_all((map)(func, toList(xs))))  #353 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    _coconut_match_check_2 = False  #350 (line in Coconut source)

        if not _coconut_match_check_2:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #354 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #354 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #354 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_2 = True  #354 (line in Coconut source)
            if _coconut_match_check_2:  #354 (line in Coconut source)
                func = _coconut_match_set_name_func  #354 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #354 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(rebuild, xs), _run_all((map)(func, toList(xs))))  #354 (line in Coconut source)



        if _coconut_match_check_2 is False:  #340 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapConcurrently:', _coconut_match_args, _coconut_match_kwargs)  #340 (line in Coconut source)




@_coconut_tco  #357 (line in Coconut source)
def mapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #357 (line in Coconut source)
    """
    mapConcurrently_ :: Foldable f => (a -> IO b) -> f a -> IO ()
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_run_all((map)(func, toList(xs))).__fmap__)(lambda _: ())  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently_)  #357 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def forConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #364 (line in Coconut source)
    """
    forConcurrently :: Traversable t => t a -> (a -> IO b) -> IO (t b)
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently)(func, xs)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def forConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[Unit]:  #371 (line in Coconut source)
    """
    forConcurrently_ :: Foldable f => f a -> (a -> IO b) -> IO ()
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently_)(func, xs)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently_)  #371 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def replicateConcurrently(n: int, action: IO[_coconut_typevar_A_19]) -> IO[T.List[_coconut_typevar_A_19]]:  #378 (line in Coconut source)
    """
    replicateConcurrently :: Int -> IO a -> IO [a]
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(list, _run_all((action,) * n))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently)  #378 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def replicateConcurrently_(n: int, action: IO[T.Any]) -> IO[Unit]:  #385 (line in Coconut source)
    """
    replicateConcurrently_ :: Int -> IO a -> IO ()
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(_run_all((action,) * n).__fmap__)(lambda _: ())  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently_)  #385 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #392 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def concurrently(a: IO[_coconut_typevar_A_20], b: IO[_coconut_typevar_B_7]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_7])]:  #392 (line in Coconut source)
    """
    concurrently :: IO a -> IO b -> IO (a, b)
    -- runs a and b at once; if either raises, the other is cancelled and
    --  the exception re-raised
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitBoth(aa, bb)))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently)  #392 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def concurrently_(a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #401 (line in Coconut source)
    """
    concurrently_ :: IO a -> IO b -> IO ()
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(concurrently(a, b), pure(()))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently_)  #401 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #408 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #408 (line in Coconut source)
def race(a: IO[_coconut_typevar_A_21], b: IO[_coconut_typevar_B_8]) -> IO[Either[_coconut_typevar_A_21, _coconut_typevar_B_8]]:  #408 (line in Coconut source)
    """
    race :: IO a -> IO b -> IO (Either a b)
    -- runs a and b at once, and returns Left(result of a) or
    --  Right(result of b), whichever finishes first, cancelling the other
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitEither(aa, bb)))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race)  #408 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def race_(a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #417 (line in Coconut source)
    """
    race_ :: IO a -> IO b -> IO ()
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(race(a, b), pure(()))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race_)  #417 (line in Coconut source)


class Concurrently(_coconut.collections.namedtuple("Concurrently", ('runConcurrently',)), Wrapper):  #424 (line in Coconut source)
    """
    newtype Concurrently a = Concurrently {runConcurrently :: IO a}
    -- an Applicative whose (<*>) runs both sides concurrently, and an
    --  Alternative whose (<|>) races them, so that e.g.
    --  traverse(Concurrently ..> ..., xs) runs everything at once
    """  #430 (line in Coconut source)
    __slots__ = ()  #424 (line in Coconut source)
    _coconut_is_data = True  #424 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #424 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #424 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #424 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #424 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #424 (line in Coconut source)
    def __eq__(self, other):  #424 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #424 (line in Coconut source)
    def __hash__(self):  #424 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #424 (line in Coconut source)
    if not TYPE_CHECKING:  #424 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #424 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #424 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #424 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #424 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #424 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #424 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #424 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Concurrently:  #431 (line in Coconut source)
        return Concurrently(fmap(func, self.runConcurrently))  #431 (line in Coconut source)


    @staticmethod  #433 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #434 (line in Coconut source)
        return Concurrently(IO(lambda: x))  #434 (line in Coconut source)


    def __ap__(self, other: Concurrently) -> Concurrently:  #436 (line in Coconut source)
        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #437 (line in Coconut source)
        else:  #437 (line in Coconut source)
            @_coconut_tco  #437 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #437 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #437 (line in Coconut source)
                _coconut_match_check_3 = False  #437 (line in Coconut source)
                if TYPE_CHECKING:  #437 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #437 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #437 (line in Coconut source)
                    f = _coconut_sentinel  #437 (line in Coconut source)
                    x = _coconut_sentinel  #437 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #437 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #437 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #437 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #437 (line in Coconut source)
                if _coconut_match_args_len == 1:  #437 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #437 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #437 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_9[0]  #437 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[1]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_3 = True  #437 (line in Coconut source)
                if _coconut_match_check_3:  #437 (line in Coconut source)
                    f = _coconut_match_set_name_f  #437 (line in Coconut source)
                    x = _coconut_match_set_name_x  #437 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #437 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #437 (line in Coconut source)
                if _coconut_match_check_3 is False:  #437 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))', _coconut_match_args, _coconut_match_kwargs)  #437 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #437 (line in Coconut source)

        return Concurrently((fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3), concurrently(self.runConcurrently, other.runConcurrently)))  #437 (line in Coconut source)


    def __alt__(self, other: Concurrently) -> Concurrently:  #439 (line in Coconut source)
        return Concurrently((fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #440 (line in Coconut source)


    def __mappend__(self, other: Concurrently) -> Concurrently:  #442 (line in Coconut source)
        from prelude.base.classes import mappend  #443 (line in Coconut source)
        if TYPE_CHECKING:  #444 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #444 (line in Coconut source)
        else:  #444 (line in Coconut source)
            @_coconut_tco  #444 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #444 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #444 (line in Coconut source)
                _coconut_match_check_4 = False  #444 (line in Coconut source)
                if TYPE_CHECKING:  #444 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #444 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #444 (line in Coconut source)
                    x = _coconut_sentinel  #444 (line in Coconut source)
                    y = _coconut_sentinel  #444 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #444 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #444 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #444 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #444 (line in Coconut source)
                if _coconut_match_args_len == 1:  #444 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #444 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #444 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #444 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[1]  #444 (line in Coconut source)
                        if not _coconut_match_kwargs:  #444 (line in Coconut source)
                            _coconut_match_check_4 = True  #444 (line in Coconut source)
                if _coconut_match_check_4:  #444 (line in Coconut source)
                    x = _coconut_match_set_name_x  #444 (line in Coconut source)
                    y = _coconut_match_set_name_y  #444 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #444 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)
                if _coconut_match_check_4 is False:  #444 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))', _coconut_match_args, _coconut_match_kwargs)  #444 (line in Coconut source)
                return _coconut_tail_call_of(mappend)(x, y)  #444 (line in Coconut source)

        return Concurrently((fmap)(((lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4), concurrently(self.runConcurrently, other.runConcurrently)))  #444 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConcurrently',))  #444 (line in Coconut source)

runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #447 (line in Coconut source)
asyncThreadId = ((lambda _coconut_obj: _coconut_obj.asyncThreadId) if TYPE_CHECKING else _coconut.operator.attrgetter("asyncThreadId"))  #448 (line in Coconut source)


# Variations:


@_coconut_tco  #454 (line in Coconut source)
def compareAsyncs(a: Async[T.Any], b: Async[T.Any]) -> Ordering:  #454 (line in Coconut source)
    """
    compareAsyncs :: Async a -> Async b -> Ordering
    -- compares their ThreadIds
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(compare)(a.asyncThreadId, b.asyncThreadId)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareAsyncs)  #454 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #462 (line in Coconut source)

def waitAnyCatchSTM(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_22]]) -> STM[(_coconut.typing.Tuple[Async[_coconut_typevar_A_22], Either[BaseException, _coconut_typevar_A_22]])]:  #462 (line in Coconut source)
    """
    waitAnyCatchSTM :: [Async a] -> STM (Async a, Either SomeException a)
    """  #465 (line in Coconut source)
    return reduce(orElse, [waitCatchSTM(a).__fmap__(lambda x: (a, x)) for a in asyncs], retry)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatchSTM)  #462 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #469 (line in Coconut source)

@_coconut_tco  #469 (line in Coconut source)
def waitAnyCatchCancel(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_23]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_23], Either[BaseException, _coconut_typevar_A_23]])]:  #469 (line in Coconut source)
    """
    waitAnyCatchCancel :: [Async a] -> IO (Async a, Either SomeException a)
    -- waitAnyCatch, then cancels all of asyncs
    """  #473 (line in Coconut source)
    _coconut_where_xs_1 = tuple(asyncs)  #475 (line in Coconut source)


    return _coconut_tail_call_of(_then_cancel)(waitAnyCatch(_coconut_where_xs_1), _coconut_where_xs_1)  #474 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatchCancel)  #469 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #478 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #478 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def waitEitherCancel(a: Async[_coconut_typevar_A_24], b: Async[_coconut_typevar_B_9]) -> IO[Either[_coconut_typevar_A_24, _coconut_typevar_B_9]]:  #478 (line in Coconut source)
    """
    waitEitherCancel :: Async a -> Async b -> IO (Either a b)
    -- waitEither, then cancels both
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitEither(a, b), (a, b))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCancel)  #478 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #486 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #486 (line in Coconut source)

@_coconut_tco  #486 (line in Coconut source)
def waitEitherCatchCancel(  #486 (line in Coconut source)
    a: Async[_coconut_typevar_A_25], b: Async[_coconut_typevar_B_10]  #487 (line in Coconut source)
    ) -> IO[Either[Either[BaseException, _coconut_typevar_A_25], Either[BaseException, _coconut_typevar_B_10]]]:  #488 (line in Coconut source)
    """
    waitEitherCatchCancel :: Async a -> Async b -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitEitherCatch(a, b), (a, b))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatchCancel)  #486 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #495 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #495 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def waitEitherCatchSTM(  #495 (line in Coconut source)
    a: Async[_coconut_typevar_A_26], b: Async[_coconut_typevar_B_11]  #496 (line in Coconut source)
    ) -> STM[Either[Either[BaseException, _coconut_typevar_A_26], Either[BaseException, _coconut_typevar_B_11]]]:  #497 (line in Coconut source)
    """
    waitEitherCatchSTM :: Async a -> Async b -> STM (Either (Either SomeException a) (Either SomeException b))
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(waitCatchSTM(a).__fmap__(Left), waitCatchSTM(b).__fmap__(Right))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatchSTM)  #495 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def waitEitherSTM_(a: Async[T.Any], b: Async[T.Any]) -> STM[Unit]:  #504 (line in Coconut source)
    """
    waitEitherSTM_ :: Async a -> Async b -> STM ()
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(waitEitherSTM(a, b), STM.__pure__(()))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherSTM_)  #504 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #511 (line in Coconut source)

@_coconut_tco  #511 (line in Coconut source)
def asyncBound(action: IO[_coconut_typevar_A_27]) -> IO[Async[_coconut_typevar_A_27]]:  #511 (line in Coconut source)
    """
    asyncBound :: IO a -> IO (Async a)
    -- async using forkOS (every Python thread is an OS thread anyway)
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(forkOS, action)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncBound)  #511 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #519 (line in Coconut source)

@_coconut_tco  #519 (line in Coconut source)
def asyncOn(_: int, action: IO[_coconut_typevar_A_28]) -> IO[Async[_coconut_typevar_A_28]]:  #519 (line in Coconut source)
    """
    asyncOn :: Int -> IO a -> IO (Async a)
    -- (Python doesn't pin threads to cores, so this is async)
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(async_)(action)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncOn)  #519 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #527 (line in Coconut source)

@_coconut_tco  #527 (line in Coconut source)
def asyncWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_29]]) -> IO[Async[_coconut_typevar_A_29]]:  #527 (line in Coconut source)
    """
    asyncWithUnmask :: ((forall b. IO b -> IO b) -> IO a) -> IO (Async a)
    -- body runs masked if this thread is, and gets a function that
    --  unmasks asynchronous exceptions
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var: (bind)(  #533 (line in Coconut source)
        mask(lambda _: forkIOWithUnmask(  #534 (line in Coconut source)
            lambda unmask: (bind)(try_(body(unmask), BaseException), (lambda result: atomically(putTMVar(var, result)))))),  #535 (line in Coconut source)
        (lambda tid: pure(Async(tid, readTMVar(var)))))))  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncWithUnmask)  #527 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #541 (line in Coconut source)

@_coconut_tco  #541 (line in Coconut source)
def asyncOnWithUnmask(_: int, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_30]]) -> IO[Async[_coconut_typevar_A_30]]:  #541 (line in Coconut source)
    """
    asyncOnWithUnmask :: Int -> ((forall b. IO b -> IO b) -> IO a) -> IO (Async a)
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(asyncWithUnmask)(body)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncOnWithUnmask)  #541 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #548 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #548 (line in Coconut source)

@_coconut_tco  #548 (line in Coconut source)
def withAsyncBound(action: IO[_coconut_typevar_A_31], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_31]], IO[_coconut_typevar_B_12]]) -> IO[_coconut_typevar_B_12]:  #548 (line in Coconut source)
    """
    withAsyncBound :: IO a -> (Async a -> IO b) -> IO b
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: bracket(asyncBound(restore(action)), uninterruptibleCancel, lambda a: restore(inner(a))))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncBound)  #548 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #555 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #555 (line in Coconut source)

@_coconut_tco  #555 (line in Coconut source)
def withAsyncOn(_: int, action: IO[_coconut_typevar_A_32], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_32]], IO[_coconut_typevar_B_13]]) -> IO[_coconut_typevar_B_13]:  #555 (line in Coconut source)
    """
    withAsyncOn :: Int -> IO a -> (Async a -> IO b) -> IO b
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(action, inner)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncOn)  #555 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #562 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #562 (line in Coconut source)

@_coconut_tco  #562 (line in Coconut source)
def withAsyncWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_33]], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_33]], IO[_coconut_typevar_B_14]]) -> IO[_coconut_typevar_B_14]:  #562 (line in Coconut source)
    """
    withAsyncWithUnmask :: ((forall c. IO c -> IO c) -> IO a) -> (Async a -> IO b) -> IO b
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(asyncWithUnmask(body), uninterruptibleCancel, inner)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncWithUnmask)  #562 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #569 (line in Coconut source)

@_coconut_tco  #569 (line in Coconut source)
def withAsyncOnWithUnmask(_: int, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_34]], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_34]], IO[_coconut_typevar_B_15]]) -> IO[_coconut_typevar_B_15]:  #569 (line in Coconut source)
    """
    withAsyncOnWithUnmask :: Int -> ((forall c. IO c -> IO c) -> IO a) -> (Async a -> IO b) -> IO b
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(withAsyncWithUnmask)(body, inner)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncOnWithUnmask)  #569 (line in Coconut source)


class _LeftResult(Exception):  #576 (line in Coconut source)
    """What concurrentlyE raises to stop as soon as one side returns a Left."""  #577 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #580 (line in Coconut source)
_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #580 (line in Coconut source)

@_coconut_tco  #580 (line in Coconut source)
def _right_or_raise(result: Either[_coconut_typevar_E_0, _coconut_typevar_A_35]) -> IO[_coconut_typevar_A_35]:  #580 (line in Coconut source)
    @_coconut_tco  #581 (line in Coconut source)
    def _coconut_lambda_5(e: _coconut_typevar_E_0) -> IO[_coconut_typevar_A_35]:  #581 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(_LeftResult(e))  #581 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"_coconut_typevar_E_0": lambda: _coconut_typevar_E_0, "IO": lambda: IO, "_coconut_typevar_A_35": lambda: _coconut_typevar_A_35})  #581 (line in Coconut source)



    @_coconut_tco  #582 (line in Coconut source)
    def _coconut_lambda_6(x: _coconut_typevar_A_35) -> IO[_coconut_typevar_A_35]:  #582 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: x)  #582 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"_coconut_typevar_A_35": lambda: _coconut_typevar_A_35, "IO": lambda: IO})  #581 (line in Coconut source)



    return _coconut_tail_call_of(either)((_coconut_lambda_5), (_coconut_lambda_6), result)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right_or_raise)  #580 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #584 (line in Coconut source)
_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #584 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #584 (line in Coconut source)

@_coconut_tco  #584 (line in Coconut source)
def concurrentlyE(a: IO[Either[_coconut_typevar_E_1, _coconut_typevar_A_36]], b: IO[Either[_coconut_typevar_E_1, _coconut_typevar_B_16]]) -> IO[Either[_coconut_typevar_E_1, (_coconut.typing.Tuple[_coconut_typevar_A_36, _coconut_typevar_B_16])]]:  #584 (line in Coconut source)
    """
    concurrentlyE :: IO (Either e a) -> IO (Either e b) -> IO (Either e (a, b))
    -- concurrently, stopping (and cancelling the other) as soon as either
    --  returns a Left
    """  #589 (line in Coconut source)
    @_coconut_tco  #590 (line in Coconut source)
    def _coconut_lambda_7(result: T.Any):  #591 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Left(result.x.args[0]) if (isinstance)(result, Left) else result)  #591 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None,  #590 (line in Coconut source)
        lambda: {"T": lambda: T})  #591 (line in Coconut source)



    return _coconut_tail_call_of((bind))(try_(concurrently((bind)(a, _right_or_raise), (bind)(b, _right_or_raise)), _LeftResult), (_coconut_lambda_7))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrentlyE)  #584 (line in Coconut source)


class ConcurrentlyE(_coconut.collections.namedtuple("ConcurrentlyE", ('runConcurrentlyE',)), Wrapper):  #595 (line in Coconut source)
    """
    newtype ConcurrentlyE e a = ConcurrentlyE {runConcurrentlyE :: IO (Either e a)}
    -- Concurrently for actions that return an Either, whose (<*>) stops
    --  as soon as either side returns a Left
    """  #600 (line in Coconut source)
    __slots__ = ()  #595 (line in Coconut source)
    _coconut_is_data = True  #595 (line in Coconut source)
    __match_args__ = ('runConcurrentlyE',)  #595 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #595 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #595 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #595 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #595 (line in Coconut source)
    def __eq__(self, other):  #595 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #595 (line in Coconut source)
    def __hash__(self):  #595 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #595 (line in Coconut source)
    if not TYPE_CHECKING:  #595 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #595 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #595 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #595 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #595 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #595 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrentlyE,) = _coconut.data_field_getters(1)  #595 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #595 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> ConcurrentlyE:  #601 (line in Coconut source)
        return ConcurrentlyE(fmap(_coconut_partial(fmap, func), self.runConcurrentlyE))  #601 (line in Coconut source)


    @staticmethod  #603 (line in Coconut source)
    def __pure__(x: T.Any) -> ConcurrentlyE:  #604 (line in Coconut source)
        return ConcurrentlyE(IO(lambda: Right(x)))  #604 (line in Coconut source)


    def __ap__(self, other: ConcurrentlyE) -> ConcurrentlyE:  #606 (line in Coconut source)
        if TYPE_CHECKING:  #607 (line in Coconut source)
            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #609 (line in Coconut source)
        else:  #607 (line in Coconut source)
            @_coconut_tco  #607 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #607 (line in Coconut source)
            def _coconut_lambda_8(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #607 (line in Coconut source)
                _coconut_match_check_5 = False  #607 (line in Coconut source)
                if TYPE_CHECKING:  #607 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #607 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #607 (line in Coconut source)
                    f = _coconut_sentinel  #607 (line in Coconut source)
                    x = _coconut_sentinel  #607 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #607 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #607 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #607 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #607 (line in Coconut source)
                if _coconut_match_args_len == 1:  #607 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #607 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #607 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_11[0]  #607 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[1]  #607 (line in Coconut source)
                        if not _coconut_match_kwargs:  #607 (line in Coconut source)
                            _coconut_match_check_5 = True  #607 (line in Coconut source)
                if _coconut_match_check_5:  #607 (line in Coconut source)
                    f = _coconut_match_set_name_f  #607 (line in Coconut source)
                    x = _coconut_match_set_name_x  #607 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #607 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'|> fmap$(fmap$(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #607 (line in Coconut source)
                if _coconut_match_check_5 is False:  #607 (line in Coconut source)
                    raise _coconut_FunctionMatchError('|> fmap$(fmap$(def ((f, x)) => f(x)))', _coconut_match_args, _coconut_match_kwargs)  #607 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #609 (line in Coconut source)

        return ConcurrentlyE(  #607 (line in Coconut source)
            (fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)),  #609 (line in Coconut source)
            concurrentlyE(self.runConcurrentlyE, other.runConcurrentlyE)))  #608 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConcurrentlyE',))  #607 (line in Coconut source)

runConcurrentlyE = ((lambda _coconut_obj: _coconut_obj.runConcurrentlyE) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrentlyE"))  #613 (line in Coconut source)


__all__ = [  #616 (line in Coconut source)
    "Async",  #617 (line in Coconut source)
    "AsyncCancelled",  #618 (line in Coconut source)
    "async_",  #619 (line in Coconut source)
    "withAsync",  #620 (line in Coconut source)
    "asyncThreadId",  #621 (line in Coconut source)
    "wait",  #622 (line in Coconut source)
    "waitCatch",  #623 (line in Coconut source)
    "poll",  #624 (line in Coconut source)
    "cancel",  #625 (line in Coconut source)
    "cancelWith",  #626 (line in Coconut source)
    "uninterruptibleCancel",  #627 (line in Coconut source)
    "waitSTM",  #628 (line in Coconut source)
    "waitCatchSTM",  #629 (line in Coconut source)
    "pollSTM",  #630 (line in Coconut source)
    "waitEither",  #631 (line in Coconut source)
    "waitEitherCatch",  #632 (line in Coconut source)
    "waitEither_",  #633 (line in Coconut source)
    "waitEitherSTM",  #634 (line in Coconut source)
    "waitBoth",  #635 (line in Coconut source)
    "waitBothSTM",  #636 (line in Coconut source)
    "waitAny",  #637 (line in Coconut source)
    "waitAnyCatch",  #638 (line in Coconut source)
    "waitAnyCancel",  #639 (line in Coconut source)
    "waitAnySTM",  #640 (line in Coconut source)
    "link",  #641 (line in Coconut source)
    "ExceptionInLinkedThread",  #642 (line in Coconut source)
    "mapConcurrently",  #643 (line in Coconut source)
    "mapConcurrently_",  #644 (line in Coconut source)
    "forConcurrently",  #645 (line in Coconut source)
    "forConcurrently_",  #646 (line in Coconut source)
    "replicateConcurrently",  #647 (line in Coconut source)
    "replicateConcurrently_",  #648 (line in Coconut source)
    "concurrently",  #649 (line in Coconut source)
    "concurrently_",  #650 (line in Coconut source)
    "race",  #651 (line in Coconut source)
    "race_",  #652 (line in Coconut source)
    "Concurrently",  #653 (line in Coconut source)
    "runConcurrently",  #654 (line in Coconut source)
    "cancelMany",  #655 (line in Coconut source)
    "compareAsyncs",  #656 (line in Coconut source)
    "linkOnly",  #657 (line in Coconut source)
    "link2",  #658 (line in Coconut source)
    "link2Only",  #659 (line in Coconut source)
    "waitAnyCatchCancel",  #660 (line in Coconut source)
    "waitAnyCatchSTM",  #661 (line in Coconut source)
    "waitEitherCancel",  #662 (line in Coconut source)
    "waitEitherCatchCancel",  #663 (line in Coconut source)
    "waitEitherCatchSTM",  #664 (line in Coconut source)
    "waitEitherSTM_",  #665 (line in Coconut source)
    "asyncBound",  #666 (line in Coconut source)
    "asyncOn",  #667 (line in Coconut source)
    "asyncWithUnmask",  #668 (line in Coconut source)
    "asyncOnWithUnmask",  #669 (line in Coconut source)
    "withAsyncBound",  #670 (line in Coconut source)
    "withAsyncOn",  #671 (line in Coconut source)
    "withAsyncWithUnmask",  #672 (line in Coconut source)
    "withAsyncOnWithUnmask",  #673 (line in Coconut source)
    "concurrentlyE",  #674 (line in Coconut source)
    "ConcurrentlyE",  #675 (line in Coconut source)
    "runConcurrentlyE"]  #676 (line in Coconut source)
