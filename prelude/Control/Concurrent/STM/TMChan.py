#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91dc7b54

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TMChan.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TMChan (the stm-chans package): channels that can be closed,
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMQueue import _nothing_if_closed  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMQueue import _retry_unless_closed  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMQueue import _unless_closed  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import TChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newTChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newTChanIO  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import writeTChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import tryReadTChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import tryPeekTChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import unGetTChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import isEmptyTChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import dupTChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newBroadcastTChan  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newBroadcastTChanIO  #20 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #33 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #33 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #33 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #33 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #33 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #33 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_TMChan(_coconut.typing.Tuple['TChan', 'TVar'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('chan', 'closed')  #36 (line in Coconut source)
        def __new__(cls, chan: 'TChan', closed: 'TVar') -> 'TMChan[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def chan(self) -> 'TChan':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def closed(self) -> 'TVar':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_TMChan(_coconut.NamedTuple("TMChan", [("chan", 'TChan'), ("closed", 'TVar')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class TMChan(_coconut_data_fields_TMChan[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    """
    data TMChan a
    """  #39 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('chan', 'closed')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        chan: TChan  #36 (line in Coconut source)
        closed: TVar  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chan, closed,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    def __repr__(self) -> str:  #40 (line in Coconut source)
        return "<TMChan>"  #40 (line in Coconut source)


    #: newTMChan :: STM (TMChan a)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chan', 'closed'))  #40 (line in Coconut source)

newTMChan: STM[TMChan[T.Any]] = (bind)(newTChan,  #44 (line in Coconut source)
    (lambda q: (fmap)(_coconut_partial(TMChan, q), newTVar(False))))  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: newTMChanIO :: IO (TMChan a)
newTMChanIO: IO[TMChan[T.Any]] = (fmap)(lambda q: TMChan(q, TVar(False)), newTChanIO)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


#: newBroadcastTMChan :: STM (TMChan a)
#: -- write-only: only its duplicates (dupTMChan) can be read
newBroadcastTMChan: STM[TMChan[T.Any]] = (bind)(newBroadcastTChan,  #54 (line in Coconut source)
    (lambda q: (fmap)(_coconut_partial(TMChan, q), newTVar(False))))  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)

#: newBroadcastTMChanIO :: IO (TMChan a)
newBroadcastTMChanIO: IO[TMChan[T.Any]] = (fmap)(  #59 (line in Coconut source)
    lambda q: TMChan(q, TVar(False)), newBroadcastTChanIO)  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def dupTMChan(chan: TMChan[_coconut_typevar_A_1]) -> STM[TMChan[_coconut_typevar_A_1]]:  #64 (line in Coconut source)
    """
    dupTMChan :: TMChan a -> STM (TMChan a)
    -- a new reader of what's written from now on, which closes along with it
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TMChan, {1: chan.closed}, 2, ()), dupTChan(chan.chan))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupTMChan)  #64 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def readTMChan(chan: TMChan[_coconut_typevar_A_2]) -> STM[Maybe[_coconut_typevar_A_2]]:  #72 (line in Coconut source)
    """
    readTMChan :: TMChan a -> STM (Maybe a)
    -- waits for an item, or for the channel to be closed
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(_retry_unless_closed)(chan.closed, tryReadTChan(chan.chan))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTMChan)  #72 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def peekTMChan(chan: TMChan[_coconut_typevar_A_3]) -> STM[Maybe[_coconut_typevar_A_3]]:  #80 (line in Coconut source)
    """
    peekTMChan :: TMChan a -> STM (Maybe a)
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(_retry_unless_closed)(chan.closed, tryPeekTChan(chan.chan))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTMChan)  #80 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def tryReadTMChan(chan: TMChan[_coconut_typevar_A_4]) -> STM[Maybe[Maybe[_coconut_typevar_A_4]]]:  #87 (line in Coconut source)
    """
    tryReadTMChan :: TMChan a -> STM (Maybe (Maybe a))
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_nothing_if_closed)(chan.closed, tryReadTChan(chan.chan))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTMChan)  #87 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def tryPeekTMChan(chan: TMChan[_coconut_typevar_A_5]) -> STM[Maybe[Maybe[_coconut_typevar_A_5]]]:  #94 (line in Coconut source)
    """
    tryPeekTMChan :: TMChan a -> STM (Maybe (Maybe a))
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_nothing_if_closed)(chan.closed, tryPeekTChan(chan.chan))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTMChan)  #94 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def writeTMChan(chan: TMChan[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> STM[Unit]:  #101 (line in Coconut source)
    """
    writeTMChan :: TMChan a -> a -> STM ()
    -- (writing to one that's closed does nothing)
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(chan.closed, (), writeTChan(chan.chan, x))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTMChan)  #101 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def unGetTMChan(chan: TMChan[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> STM[Unit]:  #109 (line in Coconut source)
    """
    unGetTMChan :: TMChan a -> a -> STM ()
    -- puts an item back at the front
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(_unless_closed)(chan.closed, (), unGetTChan(chan.chan, x))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTMChan)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def closeTMChan(chan: TMChan[T.Any]) -> STM[Unit]:  #117 (line in Coconut source)
    """
    closeTMChan :: TMChan a -> STM ()
    -- what's already in it can still be read
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(writeTVar)(chan.closed, True)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeTMChan)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def isClosedTMChan(chan: TMChan[T.Any]) -> STM[bool]:  #125 (line in Coconut source)
    """
    isClosedTMChan :: TMChan a -> STM Bool
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(chan.closed)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosedTMChan)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def isClosedTMChanIO(chan: TMChan[T.Any]) -> IO[bool]:  #132 (line in Coconut source)
    """
    isClosedTMChanIO :: TMChan a -> IO Bool
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO)(chan.closed)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosedTMChanIO)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def isEmptyTMChan(chan: TMChan[T.Any]) -> STM[bool]:  #139 (line in Coconut source)
    """
    isEmptyTMChan :: TMChan a -> STM Bool
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(isEmptyTChan)(chan.chan)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTMChan)  #139 (line in Coconut source)


__all__ = [  #146 (line in Coconut source)
    "TMChan",  #147 (line in Coconut source)
    "newTMChan",  #148 (line in Coconut source)
    "newTMChanIO",  #149 (line in Coconut source)
    "newBroadcastTMChan",  #150 (line in Coconut source)
    "newBroadcastTMChanIO",  #151 (line in Coconut source)
    "dupTMChan",  #152 (line in Coconut source)
    "readTMChan",  #153 (line in Coconut source)
    "peekTMChan",  #154 (line in Coconut source)
    "tryReadTMChan",  #155 (line in Coconut source)
    "tryPeekTMChan",  #156 (line in Coconut source)
    "writeTMChan",  #157 (line in Coconut source)
    "unGetTMChan",  #158 (line in Coconut source)
    "closeTMChan",  #159 (line in Coconut source)
    "isClosedTMChan",  #160 (line in Coconut source)
    "isClosedTMChanIO",  #161 (line in Coconut source)
    "isEmptyTMChan"]  #162 (line in Coconut source)
