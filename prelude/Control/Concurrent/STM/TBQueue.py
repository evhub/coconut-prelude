#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc88af8f8

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TBQueue.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TBQueue: bounded transactional FIFO queues, whose
writers retry while they're full.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #11 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #11 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import check  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryReadTQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import flushTQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import peekTQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryPeekTQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import unGetTQueue  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import isEmptyTQueue  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_TBQueue(_coconut.typing.Tuple['TQueue', 'TVar', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('queue', 'size', 'capacity')  #36 (line in Coconut source)
        def __new__(cls, queue: 'TQueue', size: 'TVar', capacity: 'int') -> 'TBQueue[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def queue(self) -> 'TQueue':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def size(self) -> 'TVar':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def capacity(self) -> 'int':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_TBQueue(_coconut.NamedTuple("TBQueue", [("queue", 'TQueue'), ("size", 'TVar'), ("capacity", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class TBQueue(_coconut_data_fields_TBQueue[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    """
    data TBQueue a
    -- a TQueue that holds at most capacity items, with a TVar counting them
    """  #40 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('queue', 'size', 'capacity')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        queue: TQueue  #36 (line in Coconut source)
        size: TVar  #36 (line in Coconut source)
        capacity: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queue, size, capacity,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    def __repr__(self) -> str:  #41 (line in Coconut source)
        return "<TBQueue>"  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queue', 'size', 'capacity'))  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def newTBQueue(capacity: int) -> STM[TBQueue[T.Any]]:  #44 (line in Coconut source)
    """
    newTBQueue :: Natural -> STM (TBQueue a)
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newTQueue, (lambda q: (fmap)(_coconut_complex_partial(TBQueue, {0: q, 2: capacity}, 3, ()), newTVar(0))))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTBQueue)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def newTBQueueIO(capacity: int) -> IO[TBQueue[T.Any]]:  #51 (line in Coconut source)
    """
    newTBQueueIO :: Natural -> IO (TBQueue a)
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newTQueueIO, (lambda q: (fmap)(_coconut_complex_partial(TBQueue, {0: q, 2: capacity}, 3, ()), newTVarIO(0))))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTBQueueIO)  #51 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _make_room(q: TBQueue) -> STM:  #58 (line in Coconut source)
    """Counts one more item in q, retrying while it's full."""  #59 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(q.size), (lambda n: (seqM)(check(n < q.capacity), writeTVar(q.size, n + 1))))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_room)  #58 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def writeTBQueue(q: TBQueue[_coconut_typevar_A_1], value: _coconut_typevar_A_1) -> STM[Unit]:  #63 (line in Coconut source)
    """
    writeTBQueue :: TBQueue a -> a -> STM ()
    -- retries while q is full
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_make_room(q), writeTQueue(q.queue, value))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTBQueue)  #63 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def readTBQueue(q: TBQueue[_coconut_typevar_A_2]) -> STM[_coconut_typevar_A_2]:  #71 (line in Coconut source)
    """
    readTBQueue :: TBQueue a -> STM a
    -- retries while q is empty
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTQueue(q.queue), (lambda x: (seqM)(modifyTVar(q.size, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), STM.__pure__(x))))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTBQueue)  #71 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def tryReadTBQueue(q: TBQueue[_coconut_typevar_A_3]) -> STM[Maybe[_coconut_typevar_A_3]]:  #79 (line in Coconut source)
    """
    tryReadTBQueue :: TBQueue a -> STM (Maybe a)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryReadTQueue(q.queue),  #83 (line in Coconut source)
        (lambda x: (seqM)(modifyTVar(q.size, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), STM.__pure__(  #84 (line in Coconut source)
            x))  #85 (line in Coconut source)
        if (isinstance)(x, Just) else STM.__pure__(x)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTBQueue)  #79 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def flushTBQueue(q: TBQueue[_coconut_typevar_A_4]) -> STM[T.List[_coconut_typevar_A_4]]:  #90 (line in Coconut source)
    """
    flushTBQueue :: TBQueue a -> STM [a]
    -- removes and returns everything in q
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of((bind))(flushTQueue(q.queue), (lambda xs: (seqM)(writeTVar(q.size, 0), STM.__pure__(xs))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushTBQueue)  #90 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def peekTBQueue(q: TBQueue[_coconut_typevar_A_5]) -> STM[_coconut_typevar_A_5]:  #98 (line in Coconut source)
    """
    peekTBQueue :: TBQueue a -> STM a
    -- retries while q is empty
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(peekTQueue)(q.queue)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTBQueue)  #98 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def tryPeekTBQueue(q: TBQueue[_coconut_typevar_A_6]) -> STM[Maybe[_coconut_typevar_A_6]]:  #106 (line in Coconut source)
    """
    tryPeekTBQueue :: TBQueue a -> STM (Maybe a)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(tryPeekTQueue)(q.queue)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTBQueue)  #106 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def unGetTBQueue(q: TBQueue[_coconut_typevar_A_7], value: _coconut_typevar_A_7) -> STM[Unit]:  #113 (line in Coconut source)
    """
    unGetTBQueue :: TBQueue a -> a -> STM ()
    -- puts value back at the front of q, retrying while q is full
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_make_room(q), unGetTQueue(q.queue, value))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTBQueue)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def lengthTBQueue(q: TBQueue[T.Any]) -> STM[int]:  #121 (line in Coconut source)
    """
    lengthTBQueue :: TBQueue a -> STM Natural
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(q.size)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthTBQueue)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def isEmptyTBQueue(q: TBQueue[T.Any]) -> STM[bool]:  #128 (line in Coconut source)
    """
    isEmptyTBQueue :: TBQueue a -> STM Bool
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(isEmptyTQueue)(q.queue)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTBQueue)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def isFullTBQueue(q: TBQueue[T.Any]) -> STM[bool]:  #135 (line in Coconut source)
    """
    isFullTBQueue :: TBQueue a -> STM Bool
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(_coconut.operator.ge, {1: q.capacity}, 2, ()), readTVar(q.size))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFullTBQueue)  #135 (line in Coconut source)


def capacityTBQueue(q: TBQueue[T.Any]) -> int:  #142 (line in Coconut source)
    """
    capacityTBQueue :: TBQueue a -> Natural
    """  #145 (line in Coconut source)
    return q.capacity  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capacityTBQueue)  #142 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "TBQueue",  #150 (line in Coconut source)
    "newTBQueue",  #151 (line in Coconut source)
    "newTBQueueIO",  #152 (line in Coconut source)
    "writeTBQueue",  #153 (line in Coconut source)
    "readTBQueue",  #154 (line in Coconut source)
    "tryReadTBQueue",  #155 (line in Coconut source)
    "flushTBQueue",  #156 (line in Coconut source)
    "peekTBQueue",  #157 (line in Coconut source)
    "tryPeekTBQueue",  #158 (line in Coconut source)
    "unGetTBQueue",  #159 (line in Coconut source)
    "lengthTBQueue",  #160 (line in Coconut source)
    "isEmptyTBQueue",  #161 (line in Coconut source)
    "isFullTBQueue",  #162 (line in Coconut source)
    "capacityTBQueue"]  #163 (line in Coconut source)
