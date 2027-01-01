#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6004f222

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Concurrent/Async/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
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
from prelude.base.classes import rebuild  #34 (line in Coconut source)
from prelude.base.classes import fmap  #34 (line in Coconut source)
from prelude.base.classes import bind  #34 (line in Coconut source)
from prelude.base.classes import seqM  #34 (line in Coconut source)
from prelude.base.classes import pure  #34 (line in Coconut source)
from prelude.base.foldable import toList  #35 (line in Coconut source)
from prelude.base.foldable import mapM  #35 (line in Coconut source)
from prelude.base.foldable import mapM_  #35 (line in Coconut source)
from prelude.base.do_notation import do  #36 (line in Coconut source)
from prelude.base.io import IO  #37 (line in Coconut source)
from prelude.base.newtype import Wrapper  #38 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #39 (line in Coconut source)
from prelude.Control.Exception import mask  #39 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #39 (line in Coconut source)
from prelude.Control.Exception import try_  #39 (line in Coconut source)
from prelude.Control.Exception import throwTo  #39 (line in Coconut source)
from prelude.Control.Exception import throwIO  #39 (line in Coconut source)
from prelude.Control.Exception import bracket  #39 (line in Coconut source)
from prelude.Control.Exception import onException  #39 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #49 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #49 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #49 (line in Coconut source)
from prelude.Control.Concurrent import forkOS  #49 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #49 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #56 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #56 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #56 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #56 (line in Coconut source)
from prelude.Control.Monad import replicateM  #57 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #58 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #58 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #58 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #58 (line in Coconut source)
from prelude.Control.Concurrent.STM import throwSTM  #58 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVarIO  #58 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  #58 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTMVar  #58 (line in Coconut source)


class AsyncCancelled(SomeAsyncException):  #70 (line in Coconut source)
    """The exception cancel throws to an Async's thread."""  #71 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #73 (line in Coconut source)
        return (_coconut.isinstance)(other, AsyncCancelled)  #73 (line in Coconut source)


    def __hash__(self) -> int:  #75 (line in Coconut source)
        return hash(AsyncCancelled)  #75 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #75 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.Tuple['ThreadId', 'STM[Either[BaseException, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
        __match_args__ = ('asyncThreadId', 'asyncWait')  #78 (line in Coconut source)
        def __new__(cls, asyncThreadId: 'ThreadId', asyncWait: 'STM[Either[BaseException, _coconut_typevar_A_0]]'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def asyncThreadId(self) -> 'ThreadId':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def asyncWait(self) -> 'STM[Either[BaseException, _coconut_typevar_A_0]]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.NamedTuple("Async", [("asyncThreadId", 'ThreadId'), ("asyncWait", 'STM[Either[BaseException, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Async(_coconut_data_fields_Async[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
    """
    data Async a = Async { asyncThreadId :: ThreadId, asyncWait :: STM (Either SomeException a) }
    -- a Functor, as in the async package (fmap applies to the result)
    """  #82 (line in Coconut source)

    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('asyncThreadId', 'asyncWait')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        asyncThreadId: ThreadId  #78 (line in Coconut source)
        asyncWait: STM[Either[BaseException, _coconut_typevar_A_0]]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (asyncThreadId, asyncWait,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

    def __fmap__(  #84 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Async[_coconut_typevar_B_0]:  #85 (line in Coconut source)
        return Async(  #84 (line in Coconut source)
            self.asyncThreadId, fmap(_coconut_partial(fmap, func), self.asyncWait))  #85 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  # type: ignore  #88 (line in Coconut source)
        return (_coconut.isinstance)(other, Async) and self.asyncThreadId == other.asyncThreadId  # type: ignore  #88 (line in Coconut source)


    def __hash__(self) -> int:  #90 (line in Coconut source)
        return hash(self.asyncThreadId)  #90 (line in Coconut source)


    def __repr__(self) -> str:  #92 (line in Coconut source)
        return "<Async " + repr(self.asyncThreadId) + ">"  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('asyncThreadId', 'asyncWait'))  #92 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def _async_using(fork: _coconut.typing.Callable[[IO], IO], action: T.Any) -> IO:  #95 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var: (bind)(  #96 (line in Coconut source)
        mask(  #97 (line in Coconut source)
            lambda restore: fork(  #98 (line in Coconut source)
                (bind)(  #100 (line in Coconut source)
                try_(restore(action), BaseException),  #99 (line in Coconut source)
                (lambda result: atomically(putTMVar(var, result)))))),  #100 (line in Coconut source)
        (lambda tid: pure(Async(tid, readTMVar(var)))))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_using)  #95 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def async_(action: IO[_coconut_typevar_A_1]) -> IO[Async[_coconut_typevar_A_1]]:  #107 (line in Coconut source)
    """
    async :: IO a -> IO (Async a)
    -- starts action in a new thread
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(forkIO, action)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(async_)  #107 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def withAsync(action: IO[_coconut_typevar_A_2], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_2]], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #115 (line in Coconut source)
    """
    withAsync :: IO a -> (Async a -> IO b) -> IO b
    -- runs inner with action running in another thread, and cancels
    --  action when inner finishes (or raises)
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #121 (line in Coconut source)
        lambda restore: bracket(  #122 (line in Coconut source)
            async_(restore(action)), uninterruptibleCancel, lambda a: restore(inner(a))))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsync)  #115 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #128 (line in Coconut source)

def waitCatchSTM(a: Async[_coconut_typevar_A_3]) -> STM[Either[BaseException, _coconut_typevar_A_3]]:  #128 (line in Coconut source)
    """
    waitCatchSTM :: Async a -> STM (Either SomeException a)
    """  #131 (line in Coconut source)
    return a.asyncWait  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatchSTM)  #128 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def waitSTM(a: Async[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #135 (line in Coconut source)
    """
    waitSTM :: Async a -> STM a
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of((bind))(a.asyncWait, _coconut_partial(either, throwSTM, STM.__pure__))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitSTM)  #135 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def pollSTM(a: Async[_coconut_typevar_A_5]) -> STM[Maybe[Either[BaseException, _coconut_typevar_A_5]]]:  #142 (line in Coconut source)
    """
    pollSTM :: Async a -> STM (Maybe (Either SomeException a))
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(a.asyncWait.__fmap__(Just), STM.__pure__(nothing))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pollSTM)  #142 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def wait(a: Async[_coconut_typevar_A_6]) -> IO[_coconut_typevar_A_6]:  #149 (line in Coconut source)
    """
    wait :: Async a -> IO a
    -- waits for a's result, re-raising the exception that ended it, if any
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitSTM(a))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #149 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def waitCatch(a: Async[_coconut_typevar_A_7]) -> IO[Either[BaseException, _coconut_typevar_A_7]]:  #157 (line in Coconut source)
    """
    waitCatch :: Async a -> IO (Either SomeException a)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitCatchSTM(a))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatch)  #157 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def poll(a: Async[_coconut_typevar_A_8]) -> IO[Maybe[Either[BaseException, _coconut_typevar_A_8]]]:  #164 (line in Coconut source)
    """
    poll :: Async a -> IO (Maybe (Either SomeException a))
    -- Nothing if a hasn't finished
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(pollSTM(a))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poll)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def cancelWith(a: Async[T.Any], exc: BaseException) -> IO[Unit]:  #172 (line in Coconut source)
    """
    cancelWith :: Exception e => Async a -> e -> IO ()
    -- throws exc to a's thread and waits for it to finish
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(throwTo(a.asyncThreadId, exc), waitCatch(a)), pure(()))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelWith)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def cancel(a: Async[T.Any]) -> IO[Unit]:  #180 (line in Coconut source)
    """
    cancel :: Async a -> IO ()
    -- throws AsyncCancelled to a's thread and waits for it to finish
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(cancelWith)(a, AsyncCancelled())  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancel)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def uninterruptibleCancel(a: Async[T.Any]) -> IO[Unit]:  #188 (line in Coconut source)
    """
    uninterruptibleCancel :: Async a -> IO ()
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask_)(cancel(a))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleCancel)  #188 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #195 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def waitEitherSTM(a: Async[_coconut_typevar_A_9], b: Async[_coconut_typevar_B_2]) -> STM[Either[_coconut_typevar_A_9, _coconut_typevar_B_2]]:  #195 (line in Coconut source)
    """
    waitEitherSTM :: Async a -> Async b -> STM (Either a b)
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(waitSTM(a).__fmap__(Left), waitSTM(b).__fmap__(Right))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherSTM)  #195 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def waitEither(a: Async[_coconut_typevar_A_10], b: Async[_coconut_typevar_B_3]) -> IO[Either[_coconut_typevar_A_10, _coconut_typevar_B_3]]:  #202 (line in Coconut source)
    """
    waitEither :: Async a -> Async b -> IO (Either a b)
    -- the result of whichever finishes first
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitEitherSTM(a, b))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither)  #202 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def waitEitherCatch(  #210 (line in Coconut source)
    a: Async[_coconut_typevar_A_11],  #211 (line in Coconut source)
    b: Async[_coconut_typevar_B_4]  #212 (line in Coconut source)
    ) -> IO[Either[Either[BaseException, _coconut_typevar_A_11], Either[BaseException, _coconut_typevar_B_4]]]:  #213 (line in Coconut source)
    """
    waitEitherCatch :: Async a -> Async b -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitEitherCatchSTM(a, b))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatch)  #210 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def waitEither_(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #220 (line in Coconut source)
    """
    waitEither_ :: Async a -> Async b -> IO ()
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(waitEither(a, b), pure(()))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither_)  #220 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #227 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def waitBothSTM(a: Async[_coconut_typevar_A_12], b: Async[_coconut_typevar_B_5]) -> STM[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_B_5])]:  #227 (line in Coconut source)
    """
    waitBothSTM :: Async a -> Async b -> STM (a, b)
    -- re-raises the first exception from either, without waiting for the
    --  other
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of((bind))(orElse(waitSTM(a), (seqM)(waitSTM(b), retry)),  #233 (line in Coconut source)
        (lambda x: (bind)(waitSTM(b), (lambda y: STM.__pure__((x, y))))))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBothSTM)  #227 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #238 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def waitBoth(a: Async[_coconut_typevar_A_13], b: Async[_coconut_typevar_B_6]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_6])]:  #238 (line in Coconut source)
    """
    waitBoth :: Async a -> Async b -> IO (a, b)
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitBothSTM(a, b))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBoth)  #238 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #245 (line in Coconut source)

def waitAnySTM(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_14]]) -> STM[(_coconut.typing.Tuple[Async[_coconut_typevar_A_14], _coconut_typevar_A_14])]:  #245 (line in Coconut source)
    """
    waitAnySTM :: [Async a] -> STM (Async a, a)
    """  #248 (line in Coconut source)
    return reduce(orElse, [waitSTM(a).__fmap__(_coconut_partial((_coconut_comma_op), a)) for a in asyncs], retry)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnySTM)  #245 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #252 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def waitAny(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_15]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_15], _coconut_typevar_A_15])]:  #252 (line in Coconut source)
    """
    waitAny :: [Async a] -> IO (Async a, a)
    -- the first of asyncs to finish, and its result
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitAnySTM(asyncs))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAny)  #252 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def waitAnyCatch(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_16]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_16], Either[BaseException, _coconut_typevar_A_16]])]:  #260 (line in Coconut source)
    """
    waitAnyCatch :: [Async a] -> IO (Async a, Either SomeException a)
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitAnyCatchSTM(asyncs))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatch)  #260 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def waitAnyCancel(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_17]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_17], _coconut_typevar_A_17])]:  #267 (line in Coconut source)
    """
    waitAnyCancel :: [Async a] -> IO (Async a, a)
    -- waitAny, then cancels all of asyncs
    """  #271 (line in Coconut source)
    xs = tuple(asyncs)  #272 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitAny(xs), xs)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCancel)  #267 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def _then_cancel(waiting: IO[_coconut_typevar_A_18], asyncs: _coconut.typing.Iterable[Async[T.Any]]) -> IO[_coconut_typevar_A_18]:  #276 (line in Coconut source)
    """waiting, and then (whether or not it raises) cancelMany(asyncs)."""  #277 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def _coconut_lambda_0(result: _coconut_typevar_A_18):  #279 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(cancelMany(asyncs), pure(result))  #279 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut_typevar_A_18": lambda: _coconut_typevar_A_18})  #278 (line in Coconut source)



    return _coconut_tail_call_of((bind))(onException(waiting, cancelMany(asyncs)), (_coconut_lambda_0))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then_cancel)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def cancelMany(asyncs: _coconut.typing.Iterable[Async[T.Any]]) -> IO[Unit]:  #283 (line in Coconut source)
    """
    cancelMany :: [Async a] -> IO ()
    -- cancels them all, and then waits for them all to finish
    """  #287 (line in Coconut source)
    _coconut_where_xs_0 = tuple(asyncs)  #291 (line in Coconut source)


    return _coconut_tail_call_of((seqM))(mapM_(lambda a: throwTo(a.asyncThreadId, AsyncCancelled()), _coconut_where_xs_0), mapM_(  #288 (line in Coconut source)
        waitCatch, _coconut_where_xs_0))  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelMany)  #283 (line in Coconut source)


class ExceptionInLinkedThread(Exception):  #294 (line in Coconut source)
    """
    data ExceptionInLinkedThread = forall a . ExceptionInLinkedThread (Async a) SomeException
    -- what link throws to the linking thread (a class rather than a data
    --  type, since a data type, being a tuple, can't also be an Exception)
    """  #299 (line in Coconut source)

    def __init__(self, linked: Async, exc: BaseException) -> None:  #301 (line in Coconut source)
        super().__init__(linked, exc)  #302 (line in Coconut source)


    @property  #304 (line in Coconut source)
    def linked(self) -> Async:  #305 (line in Coconut source)
        return self.args[0]  #305 (line in Coconut source)


    @property  #307 (line in Coconut source)
    def exc(self) -> BaseException:  #308 (line in Coconut source)
        return self.args[1]  #308 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #308 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #308 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def _link_to(  #311 (line in Coconut source)
    target: ThreadId,  #312 (line in Coconut source)
    pred: _coconut.typing.Callable[[BaseException], bool],  #313 (line in Coconut source)
    a: Async[T.Any]  #314 (line in Coconut source)
    ) -> IO[Unit]:  #315 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(forkIO((bind)(waitCatch(a), (lambda result: (  #316 (line in Coconut source)
        throwTo(target, ExceptionInLinkedThread(a, result.x))  #317 (line in Coconut source)
        if (isinstance)(result, Left) and pred(result.x)  #318 (line in Coconut source)
        else pure(()))))),  #319 (line in Coconut source)
        pure(()))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_link_to)  #311 (line in Coconut source)


def _not_cancelled(exc: BaseException) -> bool:  #323 (line in Coconut source)
    return not ((_coconut.isinstance)(exc, AsyncCancelled))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_cancelled)  #323 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def linkOnly(pred: _coconut.typing.Callable[[BaseException], bool], a: Async[T.Any]) -> IO[Unit]:  #326 (line in Coconut source)
    """
    linkOnly :: (SomeException -> Bool) -> Async a -> IO ()
    -- re-raises any exception that ends a and satisfies pred in this
    --  thread, wrapped in ExceptionInLinkedThread
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of((bind))(myThreadId, (lambda me: _link_to(me, pred, a)))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkOnly)  #326 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def link(a: Async[T.Any]) -> IO[Unit]:  #335 (line in Coconut source)
    """
    link :: Async a -> IO ()
    -- linkOnly, for every exception but AsyncCancelled
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(linkOnly)(_not_cancelled, a)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #335 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def link2Only(  #343 (line in Coconut source)
    pred: _coconut.typing.Callable[[BaseException], bool],  #344 (line in Coconut source)
    a: Async[T.Any],  #345 (line in Coconut source)
    b: Async[T.Any]  #346 (line in Coconut source)
    ) -> IO[Unit]:  #347 (line in Coconut source)
    """
    link2Only :: (SomeException -> Bool) -> Async a -> Async b -> IO ()
    -- an exception that ends one of them and satisfies pred is thrown to
    --  the other, wrapped in ExceptionInLinkedThread
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_link_to(b.asyncThreadId, pred, a), _link_to(a.asyncThreadId, pred, b))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link2Only)  #343 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def link2(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #356 (line in Coconut source)
    """
    link2 :: Async a -> Async b -> IO ()
    -- link2Only, for every exception but AsyncCancelled
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(link2Only)(_not_cancelled, a, b)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link2)  #356 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _run_all(actions: _coconut.typing.Iterable[T.Any]) -> IO[T.Tuple[T.Any, ...]]:  #364 (line in Coconut source)
    """
    Runs every action at once, each in its own thread. If one raises, or
    this thread is killed, they're all cancelled.
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: _run_masked(tuple(actions), restore))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #364 (line in Coconut source)


@do  #372 (line in Coconut source)
@_coconut_lazy_annotated  #373 (line in Coconut source)
async def _run_masked(  #373 (line in Coconut source)
    actions: T.Tuple[T.Any, ...],  #374 (line in Coconut source)
    restore: _coconut.typing.Callable[[IO], IO]  #375 (line in Coconut source)
    ) -> IO[T.Tuple[T.Any, ...]]:  #376 (line in Coconut source)
    # (a Chan, so that nobody has to wait for this thread to look at a result that it no longer wants)
    finished: Chan[(_coconut.typing.Tuple[int, Either[BaseException, T.Any]])] = await newChan  #378 (line in Coconut source)
    report = lambda i, action: (bind)(try_(restore(action), BaseException),  #379 (line in Coconut source)
        (lambda result: writeChan(finished, (i, result))))  #380 (line in Coconut source)
    threads: T.List[Async] = await mapM(  #382 (line in Coconut source)
        async_, [report(i, action) for i, action in enumerate(actions)])  #383 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #385 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)
        if TYPE_CHECKING:  #385 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #385 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #385 (line in Coconut source)
            i = _coconut.unmatched  #386 (line in Coconut source)
            result = _coconut.unmatched  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, result))', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #385 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, result))', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_0[0]  #385 (line in Coconut source)
        _coconut_match_set_name_result = _coconut_match_temp_0[1]  #385 (line in Coconut source)
        if _coconut_match_kwargs:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, result))', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)
        i = _coconut_match_set_name_i  #385 (line in Coconut source)
        result = _coconut_match_set_name_result  #385 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #385 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #385 (line in Coconut source)
        return _coconut_tail_call_of(either)(throwIO, lambda x: pure((i, x)), result)  #386 (line in Coconut source)

    next_result = (bind)(readChan(finished), (_coconut_lambda_1))  #385 (line in Coconut source)
    cancel_all = uninterruptibleMask_(cancelMany(threads))  #388 (line in Coconut source)
    results = await (  #389 (line in Coconut source)
        (onException)(restore(replicateM(len(actions), next_result)), cancel_all))  #390 (line in Coconut source)
    return pure(tuple((x for _, x in sorted(results, key=_coconut.operator.itemgetter((0))))))  #392 (line in Coconut source)



if TYPE_CHECKING:  #395 (line in Coconut source)
    @_coconut_tco  #395 (line in Coconut source)
    def mapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> IO:  #395 (line in Coconut source)
        """
    mapConcurrently :: Traversable t => (a -> IO b) -> t a -> IO (t b)
    -- runs func(x) for every x at once, and collects the results in the
    --  shape of xs; if one raises, the others are cancelled
    """  #395 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #402 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #402 (line in Coconut source)
            _coconut_case_xs_0 = xs  #402 (line in Coconut source)
            return (fmap)(  #402 (line in Coconut source)
                lambda rs: _coconut_frozendict({k: r for k, r in zip(_coconut_case_xs_0.keys(), rs)}),  #403 (line in Coconut source)
                _run_all((map)(func, _coconut_case_xs_0.values())))  #402 (line in Coconut source)
        _coconut_case_xs_1 = xs  #405 (line in Coconut source)
        if (defines)(_coconut_case_xs_1, "__traverse__"):  #405 (line in Coconut source)
            # rebuild a general Traversable by traversing it with a supply of results
            from prelude.Control.Monad.State import evalState  #407 (line in Coconut source)
            from prelude.Control.Monad.State import state  #407 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #408 (line in Coconut source)
                if TYPE_CHECKING:  #408 (line in Coconut source)
                    _ = _coconut.typing.cast(_coconut.typing.Any, None)  #410 (line in Coconut source)
                else:  #408 (line in Coconut source)
                    try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #408 (line in Coconut source)
                    except _coconut.NameError: pass  #408 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #408 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
                    if TYPE_CHECKING:  #408 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut.unmatched  #408 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut.unmatched  #408 (line in Coconut source)
                        r = _coconut.unmatched  #410 (line in Coconut source)
                        rs = _coconut.unmatched  #410 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #408 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((r, *rs))', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
                    if not ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0))):  #408 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((r, *rs))', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #408 (line in Coconut source)
                    if not (_coconut.len(_coconut_match_temp_1) >= 1):  #408 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((r, *rs))', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_1[0]  #408 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[1:]  #408 (line in Coconut source)
                    _coconut_match_set_name_rs = _coconut_match_temp_2  #408 (line in Coconut source)
                    if _coconut_match_kwargs:  #408 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((r, *rs))', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
                    r = _coconut_match_set_name_r  #408 (line in Coconut source)
                    rs = _coconut_match_set_name_rs  #408 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #408 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, *rs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
                    return (r, rs)  #410 (line in Coconut source)

                return _coconut_lambda_2  #408 (line in Coconut source)
            return fmap(  #408 (line in Coconut source)
                _coconut_lambda_partial(evalState,  #409 (line in Coconut source)
                    method(_coconut_case_xs_1, "__traverse__")(lambda _: state(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))))),  #410 (line in Coconut source)
                _run_all((map)(func, toList(_coconut_case_xs_1))))  #412 (line in Coconut source)
        _coconut_case_xs_2 = _coconut_sentinel  #414 (line in Coconut source)
        return (fmap)(_coconut_partial(rebuild, _coconut_case_xs_2), _run_all((map)(func, toList(_coconut_case_xs_2))))  #414 (line in Coconut source)


else:  #395 (line in Coconut source)
    @_coconut_tco  #395 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "xs": 'T.Any', "return": 'IO'})  #395 (line in Coconut source)
    def mapConcurrently(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #395 (line in Coconut source)
        """
    mapConcurrently :: Traversable t => (a -> IO b) -> t a -> IO (t b)
    -- runs func(x) for every x at once, and collects the results in the
    --  shape of xs; if one raises, the others are cancelled
    """  #395 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #395 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #395 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #395 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #395 (line in Coconut source)
        if not _coconut_match_check_0:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #402 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #402 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #402 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, _Mapping):  #402 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_0 = True  #402 (line in Coconut source)
            if _coconut_match_check_0:  #402 (line in Coconut source)
                func = _coconut_match_set_name_func  #402 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #402 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #402 (line in Coconut source)
                    lambda rs: _coconut_frozendict({k: r for k, r in zip(xs.keys(), rs)}),  #403 (line in Coconut source)
                    _run_all((map)(func, xs.values())))  #402 (line in Coconut source)

        if not _coconut_match_check_0:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #405 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #405 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #405 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_6  #405 (line in Coconut source)
                if not _coconut_match_kwargs:  #405 (line in Coconut source)
                    _coconut_match_check_0 = True  #405 (line in Coconut source)
            if _coconut_match_check_0:  #405 (line in Coconut source)
                func = _coconut_match_set_name_func  #405 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #405 (line in Coconut source)
                if (defines)(xs, "__traverse__"):  #405 (line in Coconut source)

                    from prelude.Control.Monad.State import evalState  #407 (line in Coconut source)
                    from prelude.Control.Monad.State import state  #407 (line in Coconut source)
                    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #408 (line in Coconut source)
                        if TYPE_CHECKING:  #408 (line in Coconut source)
                            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #410 (line in Coconut source)
                        else:  #408 (line in Coconut source)
                            try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #408 (line in Coconut source)
                            except _coconut.NameError: pass  #408 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #408 (line in Coconut source)
                        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
                            if TYPE_CHECKING:  #408 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut.unmatched  #408 (line in Coconut source)
                                _coconut_match_set_name_rs = _coconut.unmatched  #408 (line in Coconut source)
                                r = _coconut.unmatched  #410 (line in Coconut source)
                                rs = _coconut.unmatched  #410 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #408 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((r, *rs))', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
                            if not ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0))):  #408 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((r, *rs))', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #408 (line in Coconut source)
                            if not (_coconut.len(_coconut_match_temp_1) >= 1):  #408 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((r, *rs))', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_1[0]  #408 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[1:]  #408 (line in Coconut source)
                            _coconut_match_set_name_rs = _coconut_match_temp_2  #408 (line in Coconut source)
                            if _coconut_match_kwargs:  #408 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((r, *rs))', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
                            r = _coconut_match_set_name_r  #408 (line in Coconut source)
                            rs = _coconut_match_set_name_rs  #408 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #408 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, *rs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
                            return (r, rs)  #410 (line in Coconut source)

                        return _coconut_lambda_2  #408 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(_coconut_lambda_partial(  #408 (line in Coconut source)
                        evalState,  #409 (line in Coconut source)
                            method(xs, "__traverse__")(lambda _: state(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))))),  #410 (line in Coconut source)
                        _run_all((map)(func, toList(xs))))  #412 (line in Coconut source)
                else:  #405 (line in Coconut source)
                    _coconut_match_check_0 = False  #405 (line in Coconut source)

        if not _coconut_match_check_0:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #414 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #414 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #414 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #414 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #414 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #414 (line in Coconut source)
                if not _coconut_match_kwargs:  #414 (line in Coconut source)
                    _coconut_match_check_0 = True  #414 (line in Coconut source)
            if _coconut_match_check_0:  #414 (line in Coconut source)
                func = _coconut_match_set_name_func  #414 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #414 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(rebuild, xs), _run_all((map)(func, toList(xs))))  #414 (line in Coconut source)



        if _coconut_match_check_0 is False:  #395 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapConcurrently', _coconut_match_args, _coconut_match_kwargs)  #395 (line in Coconut source)




@_coconut_tco  #417 (line in Coconut source)
def mapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #417 (line in Coconut source)
    """
    mapConcurrently_ :: Foldable f => (a -> IO b) -> f a -> IO ()
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(_run_all((map)(func, toList(xs))).__fmap__)(lambda _: ())  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently_)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def forConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #424 (line in Coconut source)
    """
    forConcurrently :: Traversable t => t a -> (a -> IO b) -> IO (t b)
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently)(func, xs)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def forConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[Unit]:  #431 (line in Coconut source)
    """
    forConcurrently_ :: Foldable f => f a -> (a -> IO b) -> IO ()
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently_)(func, xs)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently_)  #431 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def replicateConcurrently(n: int, action: IO[_coconut_typevar_A_19]) -> IO[T.List[_coconut_typevar_A_19]]:  #438 (line in Coconut source)
    """
    replicateConcurrently :: Int -> IO a -> IO [a]
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(list, _run_all((action,) * n))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently)  #438 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def replicateConcurrently_(n: int, action: IO[T.Any]) -> IO[Unit]:  #445 (line in Coconut source)
    """
    replicateConcurrently_ :: Int -> IO a -> IO ()
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(_run_all((action,) * n).__fmap__)(lambda _: ())  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently_)  #445 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #452 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def concurrently(a: IO[_coconut_typevar_A_20], b: IO[_coconut_typevar_B_7]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_7])]:  #452 (line in Coconut source)
    """
    concurrently :: IO a -> IO b -> IO (a, b)
    -- runs a and b at once; if either raises, the other is cancelled and
    --  the exception re-raised
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitBoth(aa, bb)))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently)  #452 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def concurrently_(a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #461 (line in Coconut source)
    """
    concurrently_ :: IO a -> IO b -> IO ()
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(concurrently(a, b), pure(()))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently_)  #461 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #468 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #468 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def race(a: IO[_coconut_typevar_A_21], b: IO[_coconut_typevar_B_8]) -> IO[Either[_coconut_typevar_A_21, _coconut_typevar_B_8]]:  #468 (line in Coconut source)
    """
    race :: IO a -> IO b -> IO (Either a b)
    -- runs a and b at once, and returns Left(result of a) or
    --  Right(result of b), whichever finishes first, cancelling the other
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitEither(aa, bb)))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race)  #468 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def race_(a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #477 (line in Coconut source)
    """
    race_ :: IO a -> IO b -> IO ()
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(race(a, b), pure(()))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race_)  #477 (line in Coconut source)


class Concurrently(_coconut.collections.namedtuple("Concurrently", ('runConcurrently',)), Wrapper):  #484 (line in Coconut source)
    """
    newtype Concurrently a = Concurrently {runConcurrently :: IO a}
    -- an Applicative whose (<*>) runs both sides concurrently, and an
    --  Alternative whose (<|>) races them, so that e.g.
    --  traverse(Concurrently ..> ..., xs) runs everything at once
    """  #490 (line in Coconut source)

    __slots__ = ()  #484 (line in Coconut source)
    _coconut_is_data = True  #484 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #484 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #484 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #484 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #484 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #484 (line in Coconut source)
    def __eq__(self, other):  #484 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #484 (line in Coconut source)
    def __hash__(self):  #484 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #484 (line in Coconut source)
    if not TYPE_CHECKING:  #484 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #484 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #484 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #484 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #484 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #484 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #484 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #484 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #484 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #484 (line in Coconut source)
        __iter_getitem__ = None  #484 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Concurrently:  #492 (line in Coconut source)
        return Concurrently(  #492 (line in Coconut source)
            fmap(func, self.runConcurrently))  #493 (line in Coconut source)


    @staticmethod  #496 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #497 (line in Coconut source)
        return Concurrently(IO(lambda: x))  #497 (line in Coconut source)


    def __ap__(self, other: Concurrently) -> Concurrently:  #499 (line in Coconut source)
        if TYPE_CHECKING:  #500 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #502 (line in Coconut source)
        else:  #500 (line in Coconut source)
            @_coconut_tco  #500 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #500 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #500 (line in Coconut source)
                if TYPE_CHECKING:  #500 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut.unmatched  #500 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #500 (line in Coconut source)
                    f = _coconut.unmatched  #502 (line in Coconut source)
                    x = _coconut.unmatched  #502 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #500 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #500 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #500 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #500 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #500 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #500 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #500 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_9[0]  #500 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9[1]  #500 (line in Coconut source)
                if _coconut_match_kwargs:  #500 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
                f = _coconut_match_set_name_f  #500 (line in Coconut source)
                x = _coconut_match_set_name_x  #500 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #500 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #500 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #502 (line in Coconut source)

        return Concurrently(  #500 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3),  #502 (line in Coconut source)
            concurrently(self.runConcurrently, other.runConcurrently)))  #501 (line in Coconut source)


    def __alt__(self, other: Concurrently) -> Concurrently:  #505 (line in Coconut source)
        return Concurrently((fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #506 (line in Coconut source)


    def __mappend__(self, other: Concurrently) -> Concurrently:  #508 (line in Coconut source)
        from prelude.base.classes import mappend  #509 (line in Coconut source)
        if TYPE_CHECKING:  #510 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #512 (line in Coconut source)
        else:  #510 (line in Coconut source)
            @_coconut_tco  #510 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #510 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #510 (line in Coconut source)
                if TYPE_CHECKING:  #510 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #510 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #510 (line in Coconut source)
                    x = _coconut.unmatched  #512 (line in Coconut source)
                    y = _coconut.unmatched  #512 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #510 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #510 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #510 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #510 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #510 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #510 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #510 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #510 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #510 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #510 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10[1]  #510 (line in Coconut source)
                if _coconut_match_kwargs:  #510 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #510 (line in Coconut source)
                x = _coconut_match_set_name_x  #510 (line in Coconut source)
                y = _coconut_match_set_name_y  #510 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #510 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #510 (line in Coconut source)
                return _coconut_tail_call_of(mappend)(x, y)  #512 (line in Coconut source)

        return Concurrently(  #510 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4),  #512 (line in Coconut source)
            concurrently(self.runConcurrently, other.runConcurrently)))  #511 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConcurrently',))  #510 (line in Coconut source)

runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #516 (line in Coconut source)
asyncThreadId = ((lambda _coconut_obj: _coconut_obj.asyncThreadId) if TYPE_CHECKING else _coconut.operator.attrgetter("asyncThreadId"))  #517 (line in Coconut source)


# Variations:


@_coconut_tco  #523 (line in Coconut source)
def compareAsyncs(a: Async[T.Any], b: Async[T.Any]) -> Ordering:  #523 (line in Coconut source)
    """
    compareAsyncs :: Async a -> Async b -> Ordering
    -- compares their ThreadIds
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(compare)(a.asyncThreadId, b.asyncThreadId)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareAsyncs)  #523 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #531 (line in Coconut source)

def waitAnyCatchSTM(  #531 (line in Coconut source)
    asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_22]]  #532 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[Async[_coconut_typevar_A_22], Either[BaseException, _coconut_typevar_A_22]])]:  #533 (line in Coconut source)
    """
    waitAnyCatchSTM :: [Async a] -> STM (Async a, Either SomeException a)
    """  #536 (line in Coconut source)
    return reduce(orElse, [waitCatchSTM(a).__fmap__(_coconut_partial((_coconut_comma_op), a)) for a in asyncs], retry)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatchSTM)  #531 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #540 (line in Coconut source)

@_coconut_tco  #546 (line in Coconut source)
def waitAnyCatchCancel(  #540 (line in Coconut source)
    asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_23]]  #541 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_23], Either[BaseException, _coconut_typevar_A_23]])]:  #542 (line in Coconut source)
    """
    waitAnyCatchCancel :: [Async a] -> IO (Async a, Either SomeException a)
    -- waitAnyCatch, then cancels all of asyncs
    """  #546 (line in Coconut source)
    _coconut_where_xs_1 = tuple(asyncs)  #548 (line in Coconut source)


    return _coconut_tail_call_of(_then_cancel)(waitAnyCatch(_coconut_where_xs_1), _coconut_where_xs_1)  #547 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatchCancel)  #540 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #551 (line in Coconut source)

@_coconut_tco  #555 (line in Coconut source)
def waitEitherCancel(a: Async[_coconut_typevar_A_24], b: Async[_coconut_typevar_B_9]) -> IO[Either[_coconut_typevar_A_24, _coconut_typevar_B_9]]:  #551 (line in Coconut source)
    """
    waitEitherCancel :: Async a -> Async b -> IO (Either a b)
    -- waitEither, then cancels both
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitEither(a, b), (a, b))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCancel)  #551 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #559 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #559 (line in Coconut source)

@_coconut_tco  #565 (line in Coconut source)
def waitEitherCatchCancel(  #559 (line in Coconut source)
    a: Async[_coconut_typevar_A_25],  #560 (line in Coconut source)
    b: Async[_coconut_typevar_B_10]  #561 (line in Coconut source)
    ) -> IO[Either[Either[BaseException, _coconut_typevar_A_25], Either[BaseException, _coconut_typevar_B_10]]]:  #562 (line in Coconut source)
    """
    waitEitherCatchCancel :: Async a -> Async b -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(_then_cancel)(waitEitherCatch(a, b), (a, b))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatchCancel)  #559 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #569 (line in Coconut source)

@_coconut_tco  #575 (line in Coconut source)
def waitEitherCatchSTM(  #569 (line in Coconut source)
    a: Async[_coconut_typevar_A_26],  #570 (line in Coconut source)
    b: Async[_coconut_typevar_B_11]  #571 (line in Coconut source)
    ) -> STM[Either[Either[BaseException, _coconut_typevar_A_26], Either[BaseException, _coconut_typevar_B_11]]]:  #572 (line in Coconut source)
    """
    waitEitherCatchSTM :: Async a -> Async b -> STM (Either (Either SomeException a) (Either SomeException b))
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(waitCatchSTM(a).__fmap__(Left), waitCatchSTM(b).__fmap__(Right))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatchSTM)  #569 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def waitEitherSTM_(a: Async[T.Any], b: Async[T.Any]) -> STM[Unit]:  #579 (line in Coconut source)
    """
    waitEitherSTM_ :: Async a -> Async b -> STM ()
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(waitEitherSTM(a, b), STM.__pure__(()))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherSTM_)  #579 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #586 (line in Coconut source)

@_coconut_tco  #590 (line in Coconut source)
def asyncBound(action: IO[_coconut_typevar_A_27]) -> IO[Async[_coconut_typevar_A_27]]:  #586 (line in Coconut source)
    """
    asyncBound :: IO a -> IO (Async a)
    -- async using forkOS (every Python thread is an OS thread anyway)
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(forkOS, action)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncBound)  #586 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #594 (line in Coconut source)

@_coconut_tco  #598 (line in Coconut source)
def asyncOn(_: int, action: IO[_coconut_typevar_A_28]) -> IO[Async[_coconut_typevar_A_28]]:  #594 (line in Coconut source)
    """
    asyncOn :: Int -> IO a -> IO (Async a)
    -- (Python doesn't pin threads to cores, so this is async)
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of(async_)(action)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncOn)  #594 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #602 (line in Coconut source)

@_coconut_tco  #607 (line in Coconut source)
def asyncWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_29]]) -> IO[Async[_coconut_typevar_A_29]]:  #602 (line in Coconut source)
    """
    asyncWithUnmask :: ((forall b. IO b -> IO b) -> IO a) -> IO (Async a)
    -- body runs masked if this thread is, and gets a function that
    --  unmasks asynchronous exceptions
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var: (bind)(  #608 (line in Coconut source)
        mask(lambda _: forkIOWithUnmask(  #609 (line in Coconut source)
            lambda unmask: (bind)(try_(body(unmask), BaseException),  #610 (line in Coconut source)
                (lambda result: atomically(putTMVar(var, result)))))),  #611 (line in Coconut source)
        (lambda tid: pure(Async(tid, readTMVar(var)))))))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncWithUnmask)  #602 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #618 (line in Coconut source)

@_coconut_tco  #621 (line in Coconut source)
def asyncOnWithUnmask(_: int, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_30]]) -> IO[Async[_coconut_typevar_A_30]]:  #618 (line in Coconut source)
    """
    asyncOnWithUnmask :: Int -> ((forall b. IO b -> IO b) -> IO a) -> IO (Async a)
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of(asyncWithUnmask)(body)  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncOnWithUnmask)  #618 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #625 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #625 (line in Coconut source)

@_coconut_tco  #628 (line in Coconut source)
def withAsyncBound(action: IO[_coconut_typevar_A_31], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_31]], IO[_coconut_typevar_B_12]]) -> IO[_coconut_typevar_B_12]:  #625 (line in Coconut source)
    """
    withAsyncBound :: IO a -> (Async a -> IO b) -> IO b
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #629 (line in Coconut source)
        lambda restore: bracket(  #630 (line in Coconut source)
            asyncBound(restore(action)), uninterruptibleCancel, lambda a: restore(inner(a))))  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncBound)  #625 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #636 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #636 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def withAsyncOn(_: int, action: IO[_coconut_typevar_A_32], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_32]], IO[_coconut_typevar_B_13]]) -> IO[_coconut_typevar_B_13]:  #636 (line in Coconut source)
    """
    withAsyncOn :: Int -> IO a -> (Async a -> IO b) -> IO b
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(action, inner)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncOn)  #636 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #643 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #643 (line in Coconut source)

@_coconut_tco  #649 (line in Coconut source)
def withAsyncWithUnmask(  #643 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_33]],  #644 (line in Coconut source)
    inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_33]], IO[_coconut_typevar_B_14]]  #645 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_14]:  #646 (line in Coconut source)
    """
    withAsyncWithUnmask :: ((forall c. IO c -> IO c) -> IO a) -> (Async a -> IO b) -> IO b
    """  #649 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(asyncWithUnmask(body), uninterruptibleCancel, inner)  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncWithUnmask)  #643 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #653 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #653 (line in Coconut source)

@_coconut_tco  #660 (line in Coconut source)
def withAsyncOnWithUnmask(  #653 (line in Coconut source)
    _: int,  #654 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_34]],  #655 (line in Coconut source)
    inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_34]], IO[_coconut_typevar_B_15]]  #656 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_15]:  #657 (line in Coconut source)
    """
    withAsyncOnWithUnmask :: Int -> ((forall c. IO c -> IO c) -> IO a) -> (Async a -> IO b) -> IO b
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(withAsyncWithUnmask)(body, inner)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncOnWithUnmask)  #653 (line in Coconut source)


class _LeftResult(Exception):  #664 (line in Coconut source)
    """What concurrentlyE raises to stop as soon as one side returns a Left."""  #665 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #668 (line in Coconut source)
_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #668 (line in Coconut source)

@_coconut_tco  #669 (line in Coconut source)
def _right_or_raise(result: Either[_coconut_typevar_E_0, _coconut_typevar_A_35]) -> IO[_coconut_typevar_A_35]:  #668 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    def _coconut_lambda_5(e: _coconut_typevar_E_0) -> IO[_coconut_typevar_A_35]:  #670 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(_LeftResult(e))  #670 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"_coconut_typevar_E_0": lambda: _coconut_typevar_E_0, "IO": lambda: IO, "_coconut_typevar_A_35": lambda: _coconut_typevar_A_35})  #669 (line in Coconut source)



    @_coconut_tco  #669 (line in Coconut source)
    def _coconut_lambda_6(x: _coconut_typevar_A_35) -> IO[_coconut_typevar_A_35]:  #671 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: x)  #671 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"_coconut_typevar_A_35": lambda: _coconut_typevar_A_35, "IO": lambda: IO})  #669 (line in Coconut source)



    return _coconut_tail_call_of(either)((_coconut_lambda_5), (_coconut_lambda_6),  #669 (line in Coconut source)
        result)  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right_or_raise)  #668 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #676 (line in Coconut source)
_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #676 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #676 (line in Coconut source)

@_coconut_tco  #684 (line in Coconut source)
def concurrentlyE(  #676 (line in Coconut source)
    a: IO[Either[_coconut_typevar_E_1, _coconut_typevar_A_36]],  #677 (line in Coconut source)
    b: IO[Either[_coconut_typevar_E_1, _coconut_typevar_B_16]]  #678 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_E_1, (_coconut.typing.Tuple[_coconut_typevar_A_36, _coconut_typevar_B_16])]]:  #679 (line in Coconut source)
    """
    concurrentlyE :: IO (Either e a) -> IO (Either e b) -> IO (Either e (a, b))
    -- concurrently, stopping (and cancelling the other) as soon as either
    --  returns a Left
    """  #684 (line in Coconut source)
    @_coconut_tco  #685 (line in Coconut source)
    def _coconut_lambda_7(result: T.Any):  #686 (line in Coconut source)
        return _coconut_tail_call_of(pure)(  #686 (line in Coconut source)
                Left(result.x.args[0]) if (isinstance)(result, Left) else result)  #687 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None,  #685 (line in Coconut source)
        lambda: {"T": lambda: T})  #686 (line in Coconut source)



    return _coconut_tail_call_of((bind))(try_(concurrently((bind)(a, _right_or_raise), (bind)(b, _right_or_raise)), _LeftResult), (_coconut_lambda_7))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrentlyE)  #676 (line in Coconut source)


class ConcurrentlyE(_coconut.collections.namedtuple("ConcurrentlyE", ('runConcurrentlyE',)), Wrapper):  #692 (line in Coconut source)
    """
    newtype ConcurrentlyE e a = ConcurrentlyE {runConcurrentlyE :: IO (Either e a)}
    -- Concurrently for actions that return an Either, whose (<*>) stops
    --  as soon as either side returns a Left
    """  #697 (line in Coconut source)

    __slots__ = ()  #692 (line in Coconut source)
    _coconut_is_data = True  #692 (line in Coconut source)
    __match_args__ = ('runConcurrentlyE',)  #692 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #692 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #692 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #692 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #692 (line in Coconut source)
    def __eq__(self, other):  #692 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #692 (line in Coconut source)
    def __hash__(self):  #692 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #692 (line in Coconut source)
    if not TYPE_CHECKING:  #692 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #692 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #692 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #692 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #692 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #692 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrentlyE,) = _coconut.data_field_getters(1)  #692 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #692 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #692 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #692 (line in Coconut source)
        __iter_getitem__ = None  #692 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> ConcurrentlyE:  #699 (line in Coconut source)
        return ConcurrentlyE(  #699 (line in Coconut source)
            fmap(_coconut_partial(fmap, func), self.runConcurrentlyE))  #700 (line in Coconut source)


    @staticmethod  #703 (line in Coconut source)
    def __pure__(x: T.Any) -> ConcurrentlyE:  #704 (line in Coconut source)
        return ConcurrentlyE(IO(lambda: Right(x)))  #704 (line in Coconut source)


    def __ap__(self, other: ConcurrentlyE) -> ConcurrentlyE:  #706 (line in Coconut source)
        if TYPE_CHECKING:  #707 (line in Coconut source)
            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #709 (line in Coconut source)
        else:  #707 (line in Coconut source)
            @_coconut_tco  #707 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #707 (line in Coconut source)
            def _coconut_lambda_8(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #707 (line in Coconut source)
                if TYPE_CHECKING:  #707 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut.unmatched  #707 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #707 (line in Coconut source)
                    f = _coconut.unmatched  #709 (line in Coconut source)
                    x = _coconut.unmatched  #709 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #707 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #707 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #707 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #707 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #707 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #707 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #707 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #707 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #707 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_11[0]  #707 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11[1]  #707 (line in Coconut source)
                if _coconut_match_kwargs:  #707 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #707 (line in Coconut source)
                f = _coconut_match_set_name_f  #707 (line in Coconut source)
                x = _coconut_match_set_name_x  #707 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #707 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #707 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #709 (line in Coconut source)

        return ConcurrentlyE(  #707 (line in Coconut source)
            (fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)),  #709 (line in Coconut source)
            concurrentlyE(self.runConcurrentlyE, other.runConcurrentlyE)))  #708 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConcurrentlyE',))  #707 (line in Coconut source)

runConcurrentlyE = ((lambda _coconut_obj: _coconut_obj.runConcurrentlyE) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrentlyE"))  #713 (line in Coconut source)


__all__ = [  #716 (line in Coconut source)
    "Async",  #717 (line in Coconut source)
    "AsyncCancelled",  #718 (line in Coconut source)
    "async_",  #719 (line in Coconut source)
    "withAsync",  #720 (line in Coconut source)
    "asyncThreadId",  #721 (line in Coconut source)
    "wait",  #722 (line in Coconut source)
    "waitCatch",  #723 (line in Coconut source)
    "poll",  #724 (line in Coconut source)
    "cancel",  #725 (line in Coconut source)
    "cancelWith",  #726 (line in Coconut source)
    "uninterruptibleCancel",  #727 (line in Coconut source)
    "waitSTM",  #728 (line in Coconut source)
    "waitCatchSTM",  #729 (line in Coconut source)
    "pollSTM",  #730 (line in Coconut source)
    "waitEither",  #731 (line in Coconut source)
    "waitEitherCatch",  #732 (line in Coconut source)
    "waitEither_",  #733 (line in Coconut source)
    "waitEitherSTM",  #734 (line in Coconut source)
    "waitBoth",  #735 (line in Coconut source)
    "waitBothSTM",  #736 (line in Coconut source)
    "waitAny",  #737 (line in Coconut source)
    "waitAnyCatch",  #738 (line in Coconut source)
    "waitAnyCancel",  #739 (line in Coconut source)
    "waitAnySTM",  #740 (line in Coconut source)
    "link",  #741 (line in Coconut source)
    "ExceptionInLinkedThread",  #742 (line in Coconut source)
    "mapConcurrently",  #743 (line in Coconut source)
    "mapConcurrently_",  #744 (line in Coconut source)
    "forConcurrently",  #745 (line in Coconut source)
    "forConcurrently_",  #746 (line in Coconut source)
    "replicateConcurrently",  #747 (line in Coconut source)
    "replicateConcurrently_",  #748 (line in Coconut source)
    "concurrently",  #749 (line in Coconut source)
    "concurrently_",  #750 (line in Coconut source)
    "race",  #751 (line in Coconut source)
    "race_",  #752 (line in Coconut source)
    "Concurrently",  #753 (line in Coconut source)
    "runConcurrently",  #754 (line in Coconut source)
    "cancelMany",  #755 (line in Coconut source)
    "compareAsyncs",  #756 (line in Coconut source)
    "linkOnly",  #757 (line in Coconut source)
    "link2",  #758 (line in Coconut source)
    "link2Only",  #759 (line in Coconut source)
    "waitAnyCatchCancel",  #760 (line in Coconut source)
    "waitAnyCatchSTM",  #761 (line in Coconut source)
    "waitEitherCancel",  #762 (line in Coconut source)
    "waitEitherCatchCancel",  #763 (line in Coconut source)
    "waitEitherCatchSTM",  #764 (line in Coconut source)
    "waitEitherSTM_",  #765 (line in Coconut source)
    "asyncBound",  #766 (line in Coconut source)
    "asyncOn",  #767 (line in Coconut source)
    "asyncWithUnmask",  #768 (line in Coconut source)
    "asyncOnWithUnmask",  #769 (line in Coconut source)
    "withAsyncBound",  #770 (line in Coconut source)
    "withAsyncOn",  #771 (line in Coconut source)
    "withAsyncWithUnmask",  #772 (line in Coconut source)
    "withAsyncOnWithUnmask",  #773 (line in Coconut source)
    "concurrentlyE",  #774 (line in Coconut source)
    "ConcurrentlyE",  #775 (line in Coconut source)
    "runConcurrentlyE"]  #776 (line in Coconut source)
