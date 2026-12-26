#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5c2463fc

# Compiled with Coconut version 3.4.0-post_dev75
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
from prelude.Control.Monad.STM import readTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #11 (line in Coconut source)
from prelude.Control.Monad.STM import check  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_TMVar(_coconut.typing.Tuple['TVar[Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('tvar',)  #22 (line in Coconut source)
        def __new__(cls, tvar: 'TVar[Maybe[_coconut_typevar_A_0]]'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def tvar(self) -> 'TVar[Maybe[_coconut_typevar_A_0]]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_TMVar(_coconut.NamedTuple("TMVar", [("tvar", 'TVar[Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class TMVar(_coconut_data_fields_TMVar[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data TMVar a
    -- a TVar that's either empty or full: the STM version of an MVar
    """  #26 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('tvar',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        tvar: TVar[Maybe[_coconut_typevar_A_0]]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tvar,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __repr__(self) -> str:  #27 (line in Coconut source)
        return "<TMVar>"  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tvar',))  #27 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #30 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def newTMVar(value: _coconut_typevar_A_1) -> STM[TMVar[_coconut_typevar_A_1]]:  #30 (line in Coconut source)
    """
    newTMVar :: a -> STM (TMVar a)
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(TMVar, newTVar(Just(value)))  #34 (line in Coconut source)


#: newEmptyTMVar :: STM (TMVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTMVar)  #30 (line in Coconut source)


newEmptyTMVar: STM[TMVar[T.Any]] = (fmap)(TMVar, newTVar(nothing))  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def newTMVarIO(value: _coconut_typevar_A_2) -> IO[TMVar[_coconut_typevar_A_2]]:  #41 (line in Coconut source)
    """
    newTMVarIO :: a -> IO (TMVar a)
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: TMVar(TVar(Just(value))))  #45 (line in Coconut source)


#: newEmptyTMVarIO :: IO (TMVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTMVarIO)  #41 (line in Coconut source)


newEmptyTMVarIO: IO[TMVar[T.Any]] = IO(lambda: TMVar(TVar(nothing)))  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def tryTakeTMVar(m: TMVar[_coconut_typevar_A_3]) -> STM[Maybe[_coconut_typevar_A_3]]:  #52 (line in Coconut source)
    """
    tryTakeTMVar :: TMVar a -> STM (Maybe a)
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(m.tvar), (lambda x: (seqM)(writeTVar(m.tvar, nothing), STM.__pure__(x))))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeTMVar)  #52 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def takeTMVar(m: TMVar[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #59 (line in Coconut source)
    """
    takeTMVar :: TMVar a -> STM a
    -- empties m, retrying while it's empty
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(m.tvar),  #64 (line in Coconut source)
        (lambda x: (seqM)(writeTVar(m.tvar, nothing), STM.__pure__(  #65 (line in Coconut source)
            x.x))  #66 (line in Coconut source)
        if (isinstance)(x, Just) else retry))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTMVar)  #59 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def readTMVar(m: TMVar[_coconut_typevar_A_5]) -> STM[_coconut_typevar_A_5]:  #71 (line in Coconut source)
    """
    readTMVar :: TMVar a -> STM a
    -- retries while m is empty
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(m.tvar), (lambda x: STM.__pure__(x.x) if (isinstance)(x, Just) else retry))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTMVar)  #71 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def tryReadTMVar(m: TMVar[_coconut_typevar_A_6]) -> STM[Maybe[_coconut_typevar_A_6]]:  #79 (line in Coconut source)
    """
    tryReadTMVar :: TMVar a -> STM (Maybe a)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(m.tvar)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTMVar)  #79 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def tryPutTMVar(m: TMVar[_coconut_typevar_A_7], value: _coconut_typevar_A_7) -> STM[bool]:  #86 (line in Coconut source)
    """
    tryPutTMVar :: TMVar a -> a -> STM Bool
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(m.tvar),  #90 (line in Coconut source)
        (lambda x: STM.__pure__(False) if (isinstance)(x, Just) else  #91 (line in Coconut source)
        (seqM)(  #93 (line in Coconut source)
        writeTVar(  #91 (line in Coconut source)
            m.tvar, Just(value)),  #92 (line in Coconut source)
        STM.__pure__(True))))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPutTMVar)  #86 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def putTMVar(m: TMVar[_coconut_typevar_A_8], value: _coconut_typevar_A_8) -> STM[Unit]:  #97 (line in Coconut source)
    """
    putTMVar :: TMVar a -> a -> STM ()
    -- fills m, retrying while it's full
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryPutTMVar(m, value), check)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTMVar)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def isEmptyTMVar(m: TMVar[T.Any]) -> STM[bool]:  #105 (line in Coconut source)
    """
    isEmptyTMVar :: TMVar a -> STM Bool
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda x: not ((isinstance)(x, Just)), readTVar(m.tvar))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTMVar)  #105 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def swapTMVar(m: TMVar[_coconut_typevar_A_9], value: _coconut_typevar_A_9) -> STM[_coconut_typevar_A_9]:  #112 (line in Coconut source)
    """
    swapTMVar :: TMVar a -> a -> STM a
    -- replaces m's value, returning the old one; retries while m is empty
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of((bind))(takeTMVar(m), (lambda old: (seqM)(putTMVar(m, value), STM.__pure__(old))))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapTMVar)  #112 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def writeTMVar(m: TMVar[_coconut_typevar_A_10], value: _coconut_typevar_A_10) -> STM[Unit]:  #120 (line in Coconut source)
    """
    writeTMVar :: TMVar a -> a -> STM ()
    -- fills m, replacing its value if it's full
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(writeTVar)(m.tvar, Just(value))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTMVar)  #120 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def mkWeakTMVar(tmvar: TMVar[_coconut_typevar_A_11], finalizer: IO[T.Any]) -> IO[Weak[TMVar[_coconut_typevar_A_11]]]:  #128 (line in Coconut source)
    """
    mkWeakTMVar :: TMVar a -> IO () -> IO (Weak (TMVar a))
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Weak(tmvar.tvar, TMVar, Just(finalizer)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakTMVar)  #128 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "TMVar",  #136 (line in Coconut source)
    "newTMVar",  #137 (line in Coconut source)
    "newEmptyTMVar",  #138 (line in Coconut source)
    "newTMVarIO",  #139 (line in Coconut source)
    "newEmptyTMVarIO",  #140 (line in Coconut source)
    "takeTMVar",  #141 (line in Coconut source)
    "tryTakeTMVar",  #142 (line in Coconut source)
    "readTMVar",  #143 (line in Coconut source)
    "tryReadTMVar",  #144 (line in Coconut source)
    "putTMVar",  #145 (line in Coconut source)
    "tryPutTMVar",  #146 (line in Coconut source)
    "swapTMVar",  #147 (line in Coconut source)
    "writeTMVar",  #148 (line in Coconut source)
    "isEmptyTMVar",  #149 (line in Coconut source)
    "mkWeakTMVar"]  #150 (line in Coconut source)
