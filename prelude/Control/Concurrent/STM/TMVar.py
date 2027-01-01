#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab682648

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TMVar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TMVar: transactional MVars.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.System.Mem.Weak import Weak  #10 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #11 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #11 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #11 (line in Coconut source)
from prelude.Control.Monad.STM import check  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_TMVar(_coconut.typing.Tuple['TVar[Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('tvar',)  #23 (line in Coconut source)
        def __new__(cls, tvar: 'TVar[Maybe[_coconut_typevar_A_0]]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def tvar(self) -> 'TVar[Maybe[_coconut_typevar_A_0]]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_TMVar(_coconut.NamedTuple("TMVar", [("tvar", 'TVar[Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class TMVar(_coconut_data_fields_TMVar[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data TMVar a
    -- a TVar that's either empty or full: the STM version of an MVar
    """  #27 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('tvar',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        tvar: TVar[Maybe[_coconut_typevar_A_0]]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tvar,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __repr__(self) -> str:  #28 (line in Coconut source)
        return "<TMVar>"  #28 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tvar',))  #28 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def newTMVar(value: _coconut_typevar_A_1) -> STM[TMVar[_coconut_typevar_A_1]]:  #31 (line in Coconut source)
    """
    newTMVar :: a -> STM (TMVar a)
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(TMVar, newTVar(Just(value)))  #35 (line in Coconut source)


#: newEmptyTMVar :: STM (TMVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTMVar)  #31 (line in Coconut source)


newEmptyTMVar: STM[TMVar[T.Any]] = (fmap)(TMVar, newTVar(nothing))  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def newTMVarIO(value: _coconut_typevar_A_2) -> IO[TMVar[_coconut_typevar_A_2]]:  #42 (line in Coconut source)
    """
    newTMVarIO :: a -> IO (TMVar a)
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(TMVar, newTVarIO(Just(value)))  #46 (line in Coconut source)


#: newEmptyTMVarIO :: IO (TMVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTMVarIO)  #42 (line in Coconut source)


newEmptyTMVarIO: IO[TMVar[T.Any]] = fmap(TMVar, newTVarIO(nothing))  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def tryTakeTMVar(m: TMVar[_coconut_typevar_A_3]) -> STM[Maybe[_coconut_typevar_A_3]]:  #53 (line in Coconut source)
    """
    tryTakeTMVar :: TMVar a -> STM (Maybe a)
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(m.tvar), (lambda x: (seqM)(writeTVar(m.tvar, nothing), STM.__pure__(x))))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeTMVar)  #53 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def takeTMVar(m: TMVar[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #60 (line in Coconut source)
    """
    takeTMVar :: TMVar a -> STM a
    -- empties m, retrying while it's empty
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(m.tvar),  #65 (line in Coconut source)
        (lambda x: (seqM)(writeTVar(m.tvar, nothing), STM.__pure__(  #66 (line in Coconut source)
            x.x))  #67 (line in Coconut source)
        if (isinstance)(x, Just) else retry))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTMVar)  #60 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def readTMVar(m: TMVar[_coconut_typevar_A_5]) -> STM[_coconut_typevar_A_5]:  #72 (line in Coconut source)
    """
    readTMVar :: TMVar a -> STM a
    -- retries while m is empty
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(m.tvar), (lambda x: STM.__pure__(x.x) if (isinstance)(x, Just) else retry))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTMVar)  #72 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def tryReadTMVar(m: TMVar[_coconut_typevar_A_6]) -> STM[Maybe[_coconut_typevar_A_6]]:  #80 (line in Coconut source)
    """
    tryReadTMVar :: TMVar a -> STM (Maybe a)
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(m.tvar)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTMVar)  #80 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def tryPutTMVar(m: TMVar[_coconut_typevar_A_7], value: _coconut_typevar_A_7) -> STM[bool]:  #87 (line in Coconut source)
    """
    tryPutTMVar :: TMVar a -> a -> STM Bool
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(m.tvar),  #91 (line in Coconut source)
        (lambda x: STM.__pure__(False) if (isinstance)(x, Just) else  #92 (line in Coconut source)
        (seqM)(  #94 (line in Coconut source)
        writeTVar(  #92 (line in Coconut source)
            m.tvar, Just(value)),  #93 (line in Coconut source)
        STM.__pure__(True))))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPutTMVar)  #87 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def putTMVar(m: TMVar[_coconut_typevar_A_8], value: _coconut_typevar_A_8) -> STM[Unit]:  #98 (line in Coconut source)
    """
    putTMVar :: TMVar a -> a -> STM ()
    -- fills m, retrying while it's full
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryPutTMVar(m, value), check)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTMVar)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def isEmptyTMVar(m: TMVar[T.Any]) -> STM[bool]:  #106 (line in Coconut source)
    """
    isEmptyTMVar :: TMVar a -> STM Bool
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda x: not ((isinstance)(x, Just)), readTVar(m.tvar))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTMVar)  #106 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def swapTMVar(m: TMVar[_coconut_typevar_A_9], value: _coconut_typevar_A_9) -> STM[_coconut_typevar_A_9]:  #113 (line in Coconut source)
    """
    swapTMVar :: TMVar a -> a -> STM a
    -- replaces m's value, returning the old one; retries while m is empty
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of((bind))(takeTMVar(m), (lambda old: (seqM)(putTMVar(m, value), STM.__pure__(old))))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapTMVar)  #113 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def writeTMVar(m: TMVar[_coconut_typevar_A_10], value: _coconut_typevar_A_10) -> STM[Unit]:  #121 (line in Coconut source)
    """
    writeTMVar :: TMVar a -> a -> STM ()
    -- fills m, replacing its value if it's full
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(writeTVar)(m.tvar, Just(value))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTMVar)  #121 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def mkWeakTMVar(tmvar: TMVar[_coconut_typevar_A_11], finalizer: IO[T.Any]) -> IO[Weak[TMVar[_coconut_typevar_A_11]]]:  #129 (line in Coconut source)
    """
    mkWeakTMVar :: TMVar a -> IO () -> IO (Weak (TMVar a))
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Weak(tmvar.tvar, TMVar, Just(finalizer)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakTMVar)  #129 (line in Coconut source)


__all__ = [  #136 (line in Coconut source)
    "TMVar",  #137 (line in Coconut source)
    "newTMVar",  #138 (line in Coconut source)
    "newEmptyTMVar",  #139 (line in Coconut source)
    "newTMVarIO",  #140 (line in Coconut source)
    "newEmptyTMVarIO",  #141 (line in Coconut source)
    "takeTMVar",  #142 (line in Coconut source)
    "tryTakeTMVar",  #143 (line in Coconut source)
    "readTMVar",  #144 (line in Coconut source)
    "tryReadTMVar",  #145 (line in Coconut source)
    "putTMVar",  #146 (line in Coconut source)
    "tryPutTMVar",  #147 (line in Coconut source)
    "swapTMVar",  #148 (line in Coconut source)
    "writeTMVar",  #149 (line in Coconut source)
    "isEmptyTMVar",  #150 (line in Coconut source)
    "mkWeakTMVar"]  #151 (line in Coconut source)
