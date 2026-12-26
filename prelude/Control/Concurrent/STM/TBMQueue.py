#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd79be5d9

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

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
from prelude.Control.Concurrent.STM.TQueue import TQueue  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueue  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryReadTQueue  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryPeekTQueue  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import unGetTQueue  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import isEmptyTQueue  #22 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #32 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import check  #32 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #32 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_TBMQueue(_coconut.typing.Tuple['TQueue', 'TVar', 'TVar'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('queue', 'closed', 'free')  #35 (line in Coconut source)
        def __new__(cls, queue: 'TQueue', closed: 'TVar', free: 'TVar') -> 'TBMQueue[_coconut.typing.Any]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def queue(self) -> 'TQueue':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def closed(self) -> 'TVar':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def free(self) -> 'TVar':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_TBMQueue(_coconut.NamedTuple("TBMQueue", [("queue", 'TQueue'), ("closed", 'TVar'), ("free", 'TVar')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class TBMQueue(_coconut_data_fields_TBMQueue[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
    """
    data TBMQueue a
    """  #38 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('queue', 'closed', 'free')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        queue: TQueue  #35 (line in Coconut source)
        closed: TVar  #35 (line in Coconut source)
        free: TVar  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queue, closed, free,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

    def __repr__(self) -> str:  #39 (line in Coconut source)
        return "<TBMQueue>"  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queue', 'closed', 'free'))  #39 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def newTBMQueue(capacity: int) -> STM[TBMQueue[T.Any]]:  #42 (line in Coconut source)
    """
    newTBMQueue :: Int -> STM (TBMQueue a)
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TBMQueue, {1: TVar(False), 2: TVar(capacity)}, 3, ()), newTQueue)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTBMQueue)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def newTBMQueueIO(capacity: int) -> IO[TBMQueue[T.Any]]:  #49 (line in Coconut source)
    """
    newTBMQueueIO :: Int -> IO (TBMQueue a)
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TBMQueue, {1: TVar(False), 2: TVar(capacity)}, 3, ()), newTQueueIO)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTBMQueueIO)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _freed(queue: TBMQueue, x: Maybe[T.Any]) -> STM[Maybe[T.Any]]:  #56 (line in Coconut source)
    """What was read, once its slot counts as free."""  #57 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #58 (line in Coconut source)
        maybe(pure(x), lambda _: (seqM)(modifyTVar(queue.free, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), pure(x)), x),  #59 (line in Coconut source)
        STM.__pure__)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_freed)  #56 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def readTBMQueue(queue: TBMQueue[_coconut_typevar_A_1]) -> STM[Maybe[_coconut_typevar_A_1]]:  #64 (line in Coconut source)
    """
    readTBMQueue :: TBMQueue a -> STM (Maybe a)
    -- waits for an item, or for the queue to be closed
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(_retry_unless_closed)(queue.closed, (bind)(tryReadTQueue(queue.queue), _coconut_partial(_freed, queue)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTBMQueue)  #64 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def peekTBMQueue(queue: TBMQueue[_coconut_typevar_A_2]) -> STM[Maybe[_coconut_typevar_A_2]]:  #72 (line in Coconut source)
    """
    peekTBMQueue :: TBMQueue a -> STM (Maybe a)
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_retry_unless_closed)(queue.closed, tryPeekTQueue(queue.queue))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTBMQueue)  #72 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def tryReadTBMQueue(queue: TBMQueue[_coconut_typevar_A_3]) -> STM[Maybe[Maybe[_coconut_typevar_A_3]]]:  #79 (line in Coconut source)
    """
    tryReadTBMQueue :: TBMQueue a -> STM (Maybe (Maybe a))
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_nothing_if_closed)(queue.closed, (bind)(tryReadTQueue(queue.queue), _coconut_partial(_freed, queue)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTBMQueue)  #79 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def tryPeekTBMQueue(queue: TBMQueue[_coconut_typevar_A_4]) -> STM[Maybe[Maybe[_coconut_typevar_A_4]]]:  #86 (line in Coconut source)
    """
    tryPeekTBMQueue :: TBMQueue a -> STM (Maybe (Maybe a))
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(_nothing_if_closed)(queue.closed, tryPeekTQueue(queue.queue))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTBMQueue)  #86 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def writeTBMQueue(queue: TBMQueue[_coconut_typevar_A_5], x: _coconut_typevar_A_5) -> STM[Unit]:  #93 (line in Coconut source)
    """
    writeTBMQueue :: TBMQueue a -> a -> STM ()
    -- (writing to one that's closed does nothing)
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(  #98 (line in Coconut source)
        queue.closed, (),  #99 (line in Coconut source)
        (seqM)((seqM)(((bind)(readTVar(queue.free), (lambda n: check(n > 0)))), modifyTVar(queue.free, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))), writeTQueue(  #101 (line in Coconut source)
            queue.queue, x)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTBMQueue)  #93 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def tryWriteTBMQueue(queue: TBMQueue[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> STM[Maybe[bool]]:  #107 (line in Coconut source)
    """
    tryWriteTBMQueue :: TBMQueue a -> a -> STM (Maybe Bool)
    -- Nothing if it's closed, Just(False) if it's full, and otherwise Just(True)
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(  #112 (line in Coconut source)
        queue.closed,  #113 (line in Coconut source)
        nothing, (  #114 (line in Coconut source)
        fmap)(Just,  #122 (line in Coconut source)
            ((bind)(  #117 (line in Coconut source)
            readTVar(queue.free),  #116 (line in Coconut source)
                (lambda n: (seqM)((seqM)(modifyTVar(queue.free, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), writeTQueue(queue.queue, x)), pure(  #118 (line in Coconut source)
                    True))  #119 (line in Coconut source)
                if n > 0 else pure(False))))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWriteTBMQueue)  #107 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def unGetTBMQueue(queue: TBMQueue[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> STM[Unit]:  #126 (line in Coconut source)
    """
    unGetTBMQueue :: TBMQueue a -> a -> STM ()
    -- puts an item back at the front, even if that makes it more than full
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(  #131 (line in Coconut source)
        queue.closed, (),  #132 (line in Coconut source)
        (seqM)(modifyTVar(queue.free, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), unGetTQueue(queue.queue, x)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTBMQueue)  #126 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def closeTBMQueue(queue: TBMQueue[T.Any]) -> STM[Unit]:  #138 (line in Coconut source)
    """
    closeTBMQueue :: TBMQueue a -> STM ()
    -- what's already in it can still be read
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(writeTVar)(queue.closed, True)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeTBMQueue)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def isClosedTBMQueue(queue: TBMQueue[T.Any]) -> STM[bool]:  #146 (line in Coconut source)
    """
    isClosedTBMQueue :: TBMQueue a -> STM Bool
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(queue.closed)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosedTBMQueue)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def isEmptyTBMQueue(queue: TBMQueue[T.Any]) -> STM[bool]:  #153 (line in Coconut source)
    """
    isEmptyTBMQueue :: TBMQueue a -> STM Bool
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(isEmptyTQueue)(queue.queue)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTBMQueue)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def isFullTBMQueue(queue: TBMQueue[T.Any]) -> STM[bool]:  #160 (line in Coconut source)
    """
    isFullTBMQueue :: TBMQueue a -> STM Bool
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of((fmap))((_coconut_complex_partial(_coconut.operator.le, {1: 0}, 2, ())), readTVar(queue.free))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFullTBMQueue)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def freeSlotsTBMQueue(queue: TBMQueue[T.Any]) -> STM[int]:  #167 (line in Coconut source)
    """
    freeSlotsTBMQueue :: TBMQueue a -> STM Int
    -- (less than none, if unGetTBMQueue put in too many)
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(queue.free)  #172 (line in Coconut source)


#: estimateFreeSlotsTBMQueue :: TBMQueue a -> STM Int
#: -- (exact, here)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeSlotsTBMQueue)  #167 (line in Coconut source)


estimateFreeSlotsTBMQueue = freeSlotsTBMQueue  #177 (line in Coconut source)


__all__ = [  #180 (line in Coconut source)
    "TBMQueue",  #181 (line in Coconut source)
    "newTBMQueue",  #182 (line in Coconut source)
    "newTBMQueueIO",  #183 (line in Coconut source)
    "readTBMQueue",  #184 (line in Coconut source)
    "peekTBMQueue",  #185 (line in Coconut source)
    "tryReadTBMQueue",  #186 (line in Coconut source)
    "tryPeekTBMQueue",  #187 (line in Coconut source)
    "writeTBMQueue",  #188 (line in Coconut source)
    "tryWriteTBMQueue",  #189 (line in Coconut source)
    "unGetTBMQueue",  #190 (line in Coconut source)
    "closeTBMQueue",  #191 (line in Coconut source)
    "isClosedTBMQueue",  #192 (line in Coconut source)
    "isEmptyTBMQueue",  #193 (line in Coconut source)
    "isFullTBMQueue",  #194 (line in Coconut source)
    "freeSlotsTBMQueue",  #195 (line in Coconut source)
    "estimateFreeSlotsTBMQueue"]  #196 (line in Coconut source)
