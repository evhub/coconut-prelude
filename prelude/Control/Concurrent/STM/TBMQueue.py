#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8868f14

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TBMQueue.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TBMQueue (the stm-chans package): bounded queues that can be closed,
so that whoever reads one can tell that there's nothing more to come:
reading gives Nothing once it's closed and everything in it has been read.

The functions that try, instead of waiting, give Nothing in that case, and
Just(Nothing()) if it's only empty for now.

Writing waits while the queue is full.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.classes import seqM  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMQueue import _nothing_if_closed  #17 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMQueue import _retry_unless_closed  #17 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMQueue import _unless_closed  #17 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueue  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryReadTQueue  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryPeekTQueue  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import unGetTQueue  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import isEmptyTQueue  #18 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #28 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #28 (line in Coconut source)
from prelude.Control.Monad.STM import check  #28 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #28 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #28 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #28 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_TBMQueue(_coconut.typing.Tuple['TQueue', 'TVar', 'TVar'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('queue', 'closed', 'free')  #31 (line in Coconut source)
        def __new__(cls, queue: 'TQueue', closed: 'TVar', free: 'TVar') -> 'TBMQueue[_coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def queue(self) -> 'TQueue':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def closed(self) -> 'TVar':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def free(self) -> 'TVar':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_TBMQueue(_coconut.typing.NamedTuple("TBMQueue", [("queue", 'TQueue'), ("closed", 'TVar'), ("free", 'TVar')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class TBMQueue(_coconut_data_fields_TBMQueue[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data TBMQueue a
    """  #34 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('queue', 'closed', 'free')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        queue: TQueue  #31 (line in Coconut source)
        closed: TVar  #31 (line in Coconut source)
        free: TVar  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queue, closed, free,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    def __repr__(self) -> str:  #35 (line in Coconut source)
        return "<TBMQueue>"  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queue', 'closed', 'free'))  #35 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def newTBMQueue(capacity: int) -> STM[TBMQueue[T.Any]]:  #38 (line in Coconut source)
    """
    newTBMQueue :: Int -> STM (TBMQueue a)
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TBMQueue, {1: TVar(False), 2: TVar(capacity)}, 3, ()), newTQueue)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTBMQueue)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def newTBMQueueIO(capacity: int) -> IO[TBMQueue[T.Any]]:  #45 (line in Coconut source)
    """
    newTBMQueueIO :: Int -> IO (TBMQueue a)
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TBMQueue, {1: TVar(False), 2: TVar(capacity)}, 3, ()), newTQueueIO)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTBMQueueIO)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _freed(queue: TBMQueue, x: Maybe[T.Any]) -> STM[Maybe[T.Any]]:  #52 (line in Coconut source)
    """What was read, once its slot counts as free."""  #53 (line in Coconut source)
    return _coconut_tail_call_of((bind))(maybe(pure(x), lambda _: (seqM)(modifyTVar(queue.free, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), pure(x)), x), STM.__pure__)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_freed)  #52 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def readTBMQueue(queue: TBMQueue[_coconut_typevar_A_1]) -> STM[Maybe[_coconut_typevar_A_1]]:  #57 (line in Coconut source)
    """
    readTBMQueue :: TBMQueue a -> STM (Maybe a)
    -- waits for an item, or for the queue to be closed
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(_retry_unless_closed)(queue.closed, (bind)(tryReadTQueue(queue.queue), _coconut_partial(_freed, queue)))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTBMQueue)  #57 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def peekTBMQueue(queue: TBMQueue[_coconut_typevar_A_2]) -> STM[Maybe[_coconut_typevar_A_2]]:  #65 (line in Coconut source)
    """
    peekTBMQueue :: TBMQueue a -> STM (Maybe a)
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(_retry_unless_closed)(queue.closed, tryPeekTQueue(queue.queue))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTBMQueue)  #65 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def tryReadTBMQueue(queue: TBMQueue[_coconut_typevar_A_3]) -> STM[Maybe[Maybe[_coconut_typevar_A_3]]]:  #72 (line in Coconut source)
    """
    tryReadTBMQueue :: TBMQueue a -> STM (Maybe (Maybe a))
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_nothing_if_closed)(queue.closed, (bind)(tryReadTQueue(queue.queue), _coconut_partial(_freed, queue)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTBMQueue)  #72 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def tryPeekTBMQueue(queue: TBMQueue[_coconut_typevar_A_4]) -> STM[Maybe[Maybe[_coconut_typevar_A_4]]]:  #79 (line in Coconut source)
    """
    tryPeekTBMQueue :: TBMQueue a -> STM (Maybe (Maybe a))
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_nothing_if_closed)(queue.closed, tryPeekTQueue(queue.queue))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTBMQueue)  #79 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def writeTBMQueue(queue: TBMQueue[_coconut_typevar_A_5], x: _coconut_typevar_A_5) -> STM[Unit]:  #86 (line in Coconut source)
    """
    writeTBMQueue :: TBMQueue a -> a -> STM ()
    -- (writing to one that's closed does nothing)
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(  #91 (line in Coconut source)
        queue.closed, (),  #92 (line in Coconut source)
        (seqM)((seqM)(((bind)(readTVar(queue.free), (lambda n: check(n > 0)))), modifyTVar(queue.free, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))), writeTQueue(  #94 (line in Coconut source)
            queue.queue, x)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTBMQueue)  #86 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def tryWriteTBMQueue(queue: TBMQueue[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> STM[Maybe[bool]]:  #100 (line in Coconut source)
    """
    tryWriteTBMQueue :: TBMQueue a -> a -> STM (Maybe Bool)
    -- Nothing if it's closed, Just(False) if it's full, and otherwise Just(True)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(  #105 (line in Coconut source)
        queue.closed,  #106 (line in Coconut source)
        nothing, (  #107 (line in Coconut source)
        fmap)(Just,  #115 (line in Coconut source)
            ((bind)(  #110 (line in Coconut source)
            readTVar(queue.free),  #109 (line in Coconut source)
                (lambda n: (seqM)((seqM)(modifyTVar(queue.free, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), writeTQueue(queue.queue, x)), pure(  #111 (line in Coconut source)
                    True))  #112 (line in Coconut source)
                if n > 0 else pure(False))))))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWriteTBMQueue)  #100 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def unGetTBMQueue(queue: TBMQueue[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> STM[Unit]:  #119 (line in Coconut source)
    """
    unGetTBMQueue :: TBMQueue a -> a -> STM ()
    -- puts an item back at the front, even if that makes it more than full
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(queue.closed, (), (seqM)(modifyTVar(queue.free, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), unGetTQueue(queue.queue, x)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTBMQueue)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def closeTBMQueue(queue: TBMQueue[T.Any]) -> STM[Unit]:  #127 (line in Coconut source)
    """
    closeTBMQueue :: TBMQueue a -> STM ()
    -- what's already in it can still be read
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(writeTVar)(queue.closed, True)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeTBMQueue)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def isClosedTBMQueue(queue: TBMQueue[T.Any]) -> STM[bool]:  #135 (line in Coconut source)
    """
    isClosedTBMQueue :: TBMQueue a -> STM Bool
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(queue.closed)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosedTBMQueue)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def isEmptyTBMQueue(queue: TBMQueue[T.Any]) -> STM[bool]:  #142 (line in Coconut source)
    """
    isEmptyTBMQueue :: TBMQueue a -> STM Bool
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(isEmptyTQueue)(queue.queue)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTBMQueue)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def isFullTBMQueue(queue: TBMQueue[T.Any]) -> STM[bool]:  #149 (line in Coconut source)
    """
    isFullTBMQueue :: TBMQueue a -> STM Bool
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of((fmap))((_coconut_complex_partial(_coconut.operator.le, {1: 0}, 2, ())), readTVar(queue.free))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFullTBMQueue)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def freeSlotsTBMQueue(queue: TBMQueue[T.Any]) -> STM[int]:  #156 (line in Coconut source)
    """
    freeSlotsTBMQueue :: TBMQueue a -> STM Int
    -- (less than none, if unGetTBMQueue put in too many)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(queue.free)  #161 (line in Coconut source)


#: estimateFreeSlotsTBMQueue :: TBMQueue a -> STM Int
#: -- (exact, here)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeSlotsTBMQueue)  #156 (line in Coconut source)


estimateFreeSlotsTBMQueue = freeSlotsTBMQueue  #166 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "TBMQueue",  #170 (line in Coconut source)
    "newTBMQueue",  #171 (line in Coconut source)
    "newTBMQueueIO",  #172 (line in Coconut source)
    "readTBMQueue",  #173 (line in Coconut source)
    "peekTBMQueue",  #174 (line in Coconut source)
    "tryReadTBMQueue",  #175 (line in Coconut source)
    "tryPeekTBMQueue",  #176 (line in Coconut source)
    "writeTBMQueue",  #177 (line in Coconut source)
    "tryWriteTBMQueue",  #178 (line in Coconut source)
    "unGetTBMQueue",  #179 (line in Coconut source)
    "closeTBMQueue",  #180 (line in Coconut source)
    "isClosedTBMQueue",  #181 (line in Coconut source)
    "isEmptyTBMQueue",  #182 (line in Coconut source)
    "isFullTBMQueue",  #183 (line in Coconut source)
    "freeSlotsTBMQueue",  #184 (line in Coconut source)
    "estimateFreeSlotsTBMQueue"]  #185 (line in Coconut source)
