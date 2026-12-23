#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4788ed1b

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TMQueue.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TMQueue (the stm-chans package): queues that can be closed,
so that whoever reads one can tell that there's nothing more to come:
reading gives Nothing once it's closed and everything in it has been read.

The functions that try, instead of waiting, give Nothing in that case, and
Just(Nothing()) if it's only empty for now.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryReadTQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryPeekTQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import unGetTQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import isEmptyTQueue  #15 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #25 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #25 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #25 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #25 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #25 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #25 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_TMQueue(_coconut.typing.Tuple['TQueue', 'TVar'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('queue', 'closed')  #28 (line in Coconut source)
        def __new__(cls, queue: 'TQueue', closed: 'TVar') -> 'TMQueue[_coconut.typing.Any]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def queue(self) -> 'TQueue':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def closed(self) -> 'TVar':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_TMQueue(_coconut.typing.NamedTuple("TMQueue", [("queue", 'TQueue'), ("closed", 'TVar')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class TMQueue(_coconut_data_fields_TMQueue[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data TMQueue a
    """  #31 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('queue', 'closed')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        queue: TQueue  #28 (line in Coconut source)
        closed: TVar  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queue, closed,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __repr__(self) -> str:  #32 (line in Coconut source)
        return "<TMQueue>"  #32 (line in Coconut source)


# (what TMChan, TBMQueue, and TBMChan need too:)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queue', 'closed'))  #32 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def _retry_unless_closed(closed: TVar, attempt: STM[Maybe[_coconut_typevar_A_1]]) -> STM[Maybe[_coconut_typevar_A_1]]:  #38 (line in Coconut source)
    """The item that attempt gets if there is one, or Nothing if it's closed, and otherwise waits."""  #39 (line in Coconut source)
    return _coconut_tail_call_of((bind))(attempt, (lambda x: STM.__pure__(x) if (isinstance)(x, Just) else (bind)(readTVar(closed),  #40 (line in Coconut source)
        (lambda is_closed: STM.__pure__(nothing) if is_closed else retry))))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_retry_unless_closed)  #38 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def _nothing_if_closed(closed: TVar, attempt: STM[Maybe[_coconut_typevar_A_2]]) -> STM[Maybe[Maybe[_coconut_typevar_A_2]]]:  #45 (line in Coconut source)
    """What attempt gets, unless there's nothing there and it's closed."""  #46 (line in Coconut source)
    return _coconut_tail_call_of((bind))(attempt, (lambda x: STM.__pure__(Just(x)) if (isinstance)(x, Just) else (fmap)(  #47 (line in Coconut source)
        lambda is_closed: nothing if is_closed else Just(nothing),  #48 (line in Coconut source)
        readTVar(closed))))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_if_closed)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _unless_closed(closed: TVar, otherwise: T.Any, action: STM[T.Any]) -> STM[T.Any]:  #52 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(closed), (lambda is_closed: STM.__pure__(otherwise) if is_closed else action))  #53 (line in Coconut source)


#: newTMQueue :: STM (TMQueue a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_closed)  #52 (line in Coconut source)


newTMQueue: STM[TMQueue[T.Any]] = (bind)(newTQueue, (lambda q: (fmap)(_coconut_partial(TMQueue, q), newTVar(False))))  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)

#: newTMQueueIO :: IO (TMQueue a)
newTMQueueIO: IO[TMQueue[T.Any]] = (fmap)(lambda q: TMQueue(q, TVar(False)), newTQueueIO)  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def readTMQueue(queue: TMQueue[_coconut_typevar_A_3]) -> STM[Maybe[_coconut_typevar_A_3]]:  #63 (line in Coconut source)
    """
    readTMQueue :: TMQueue a -> STM (Maybe a)
    -- waits for an item, or for the queue to be closed
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_retry_unless_closed)(queue.closed, tryReadTQueue(queue.queue))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTMQueue)  #63 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def peekTMQueue(queue: TMQueue[_coconut_typevar_A_4]) -> STM[Maybe[_coconut_typevar_A_4]]:  #71 (line in Coconut source)
    """
    peekTMQueue :: TMQueue a -> STM (Maybe a)
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(_retry_unless_closed)(queue.closed, tryPeekTQueue(queue.queue))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTMQueue)  #71 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def tryReadTMQueue(queue: TMQueue[_coconut_typevar_A_5]) -> STM[Maybe[Maybe[_coconut_typevar_A_5]]]:  #78 (line in Coconut source)
    """
    tryReadTMQueue :: TMQueue a -> STM (Maybe (Maybe a))
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(_nothing_if_closed)(queue.closed, tryReadTQueue(queue.queue))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTMQueue)  #78 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def tryPeekTMQueue(queue: TMQueue[_coconut_typevar_A_6]) -> STM[Maybe[Maybe[_coconut_typevar_A_6]]]:  #85 (line in Coconut source)
    """
    tryPeekTMQueue :: TMQueue a -> STM (Maybe (Maybe a))
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(_nothing_if_closed)(queue.closed, tryPeekTQueue(queue.queue))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTMQueue)  #85 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def writeTMQueue(queue: TMQueue[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> STM[Unit]:  #92 (line in Coconut source)
    """
    writeTMQueue :: TMQueue a -> a -> STM ()
    -- (writing to one that's closed does nothing)
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(queue.closed, (), writeTQueue(queue.queue, x))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTMQueue)  #92 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def unGetTMQueue(queue: TMQueue[_coconut_typevar_A_8], x: _coconut_typevar_A_8) -> STM[Unit]:  #100 (line in Coconut source)
    """
    unGetTMQueue :: TMQueue a -> a -> STM ()
    -- puts an item back at the front
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(queue.closed, (), unGetTQueue(queue.queue, x))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTMQueue)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def closeTMQueue(queue: TMQueue[T.Any]) -> STM[Unit]:  #108 (line in Coconut source)
    """
    closeTMQueue :: TMQueue a -> STM ()
    -- what's already in it can still be read
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(writeTVar)(queue.closed, True)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeTMQueue)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def isClosedTMQueue(queue: TMQueue[T.Any]) -> STM[bool]:  #116 (line in Coconut source)
    """
    isClosedTMQueue :: TMQueue a -> STM Bool
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(queue.closed)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosedTMQueue)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def isClosedTMQueueIO(queue: TMQueue[T.Any]) -> IO[bool]:  #123 (line in Coconut source)
    """
    isClosedTMQueueIO :: TMQueue a -> IO Bool
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO)(queue.closed)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosedTMQueueIO)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def isEmptyTMQueue(queue: TMQueue[T.Any]) -> STM[bool]:  #130 (line in Coconut source)
    """
    isEmptyTMQueue :: TMQueue a -> STM Bool
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(isEmptyTQueue)(queue.queue)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTMQueue)  #130 (line in Coconut source)


__all__ = [  #137 (line in Coconut source)
    "TMQueue",  #138 (line in Coconut source)
    "newTMQueue",  #139 (line in Coconut source)
    "newTMQueueIO",  #140 (line in Coconut source)
    "readTMQueue",  #141 (line in Coconut source)
    "peekTMQueue",  #142 (line in Coconut source)
    "tryReadTMQueue",  #143 (line in Coconut source)
    "tryPeekTMQueue",  #144 (line in Coconut source)
    "writeTMQueue",  #145 (line in Coconut source)
    "unGetTMQueue",  #146 (line in Coconut source)
    "closeTMQueue",  #147 (line in Coconut source)
    "isClosedTMQueue",  #148 (line in Coconut source)
    "isClosedTMQueueIO",  #149 (line in Coconut source)
    "isEmptyTMQueue"]  #150 (line in Coconut source)
