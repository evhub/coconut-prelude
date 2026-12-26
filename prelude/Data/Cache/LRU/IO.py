#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x191d393e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Cache/LRU/IO.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Cache.LRU.IO (the lrucache package): Data.Cache.LRU's in an MVar, which
threads can share:

    @do
    async def cached(cache: AtomicLRU[str, bytes], url: str) -> IO[bytes]:
        found = await lookup(url, cache)
        ...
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #16 (line in Coconut source)
from prelude.Data.Cache.LRU import LRU  #23 (line in Coconut source)
import prelude.Data.Cache.LRU as LRU_  #24 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_AtomicLRU(_coconut.typing.Tuple['MVar[LRU[_coconut_typevar_K_0, _coconut_typevar_V_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #27 (line in Coconut source)
        __match_args__ = ('mvar',)  #27 (line in Coconut source)
        def __new__(cls, mvar: 'MVar[LRU[_coconut_typevar_K_0, _coconut_typevar_V_0]]'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def mvar(self) -> 'MVar[LRU[_coconut_typevar_K_0, _coconut_typevar_V_0]]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_AtomicLRU(_coconut.NamedTuple("AtomicLRU", [("mvar", 'MVar[LRU[_coconut_typevar_K_0, _coconut_typevar_V_0]]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class AtomicLRU(_coconut_data_fields_AtomicLRU[_coconut_typevar_K_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #27 (line in Coconut source)
    """
    newtype AtomicLRU key val
    """  #30 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('mvar',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        mvar: MVar[LRU[_coconut_typevar_K_0, _coconut_typevar_V_0]]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mvar,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __repr__(self) -> str:  #31 (line in Coconut source)
        return "<AtomicLRU>"  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mvar',))  #31 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def newAtomicLRU(maxSize: _coconut.typing.Optional[int]=None) -> IO[AtomicLRU[T.Any, T.Any]]:  #34 (line in Coconut source)
    """
    newAtomicLRU :: Ord key => Maybe Integer -> IO (AtomicLRU key val)
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(maxSize, [])  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newAtomicLRU)  #34 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def fromList(maxSize: _coconut.typing.Optional[int], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut_typevar_V_1])]) -> IO[AtomicLRU[_coconut_typevar_K_1, _coconut_typevar_V_1]]:  #41 (line in Coconut source)
    """
    fromList :: Ord key => Maybe Integer -> [(key, val)] -> IO (AtomicLRU key val)
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(AtomicLRU, newMVar(LRU_.fromList(maxSize, items)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #41 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def _reading(func: _coconut.typing.Callable[[LRU[_coconut_typevar_K_2, _coconut_typevar_V_2]], _coconut_typevar_A_0], cache: AtomicLRU[_coconut_typevar_K_2, _coconut_typevar_V_2]) -> IO[_coconut_typevar_A_0]:  #48 (line in Coconut source)
    return _coconut_tail_call_of(readMVar(cache.mvar).__fmap__)(func)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #48 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def _changing(  #52 (line in Coconut source)
    func: _coconut.typing.Callable[[LRU[_coconut_typevar_K_3, _coconut_typevar_V_3]], (_coconut.typing.Tuple[LRU[_coconut_typevar_K_3, _coconut_typevar_V_3], _coconut_typevar_A_1])],  #53 (line in Coconut source)
    cache: AtomicLRU[_coconut_typevar_K_3, _coconut_typevar_V_3]  #54 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #55 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVar)(cache.mvar, _coconut_base_compose(func, (pure, 0, False)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #52 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def toList(cache: AtomicLRU[_coconut_typevar_K_4, _coconut_typevar_V_4]) -> IO[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_4, _coconut_typevar_V_4])]]:  #59 (line in Coconut source)
    """
    toList :: Ord key => AtomicLRU key val -> IO [(key, val)]
    -- from the most recently used to the least
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(LRU_.toList, cache)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def maxSize(cache: AtomicLRU[T.Any, T.Any]) -> IO[_coconut.typing.Optional[int]]:  #67 (line in Coconut source)
    """
    maxSize :: AtomicLRU key val -> IO (Maybe Integer)
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(LRU_.maxSize, cache)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxSize)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def size(cache: AtomicLRU[T.Any, T.Any]) -> IO[int]:  #74 (line in Coconut source)
    """
    size :: AtomicLRU key val -> IO Int
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(LRU_.size, cache)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #74 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def insert(key: _coconut_typevar_K_5, x: _coconut_typevar_V_5, cache: AtomicLRU[_coconut_typevar_K_5, _coconut_typevar_V_5]) -> IO[Unit]:  #81 (line in Coconut source)
    """
    insert :: Ord key => key -> val -> AtomicLRU key val -> IO ()
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(modifyAtomicLRU)(_coconut_partial(LRU_.insert, key, x), cache)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #81 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def lookup(key: _coconut_typevar_K_6, cache: AtomicLRU[_coconut_typevar_K_6, _coconut_typevar_V_6]) -> IO[Maybe[_coconut_typevar_V_6]]:  #88 (line in Coconut source)
    """
    lookup :: Ord key => key -> AtomicLRU key val -> IO (Maybe val)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(_coconut_partial(LRU_.lookup, key), cache)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #88 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def delete(key: _coconut_typevar_K_7, cache: AtomicLRU[_coconut_typevar_K_7, _coconut_typevar_V_7]) -> IO[Maybe[_coconut_typevar_V_7]]:  #95 (line in Coconut source)
    """
    delete :: Ord key => key -> AtomicLRU key val -> IO (Maybe val)
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(_coconut_partial(LRU_.delete, key), cache)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #95 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def pop(cache: AtomicLRU[_coconut_typevar_K_8, _coconut_typevar_V_8]) -> IO[Maybe[(_coconut.typing.Tuple[_coconut_typevar_K_8, _coconut_typevar_V_8])]]:  #102 (line in Coconut source)
    """
    pop :: Ord key => AtomicLRU key val -> IO (Maybe (key, val))
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(LRU_.pop, cache)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #102 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def modifyAtomicLRU(  #109 (line in Coconut source)
    func: _coconut.typing.Callable[[LRU[_coconut_typevar_K_9, _coconut_typevar_V_9]], LRU[_coconut_typevar_K_9, _coconut_typevar_V_9]],  #110 (line in Coconut source)
    cache: AtomicLRU[_coconut_typevar_K_9, _coconut_typevar_V_9]  #111 (line in Coconut source)
    ) -> IO[Unit]:  #112 (line in Coconut source)
    """
    modifyAtomicLRU :: (LRU key val -> LRU key val) -> AtomicLRU key val -> IO ()
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(modifyAtomicLRU_)(_coconut_base_compose(func, (pure, 0, False)), cache)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyAtomicLRU)  #109 (line in Coconut source)


_coconut_typevar_K_10 = _coconut.typing.TypeVar("_coconut_typevar_K_10", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def modifyAtomicLRU_(  #119 (line in Coconut source)
    func: _coconut.typing.Callable[[LRU[_coconut_typevar_K_10, _coconut_typevar_V_10]], IO[LRU[_coconut_typevar_K_10, _coconut_typevar_V_10]]],  #120 (line in Coconut source)
    cache: AtomicLRU[_coconut_typevar_K_10, _coconut_typevar_V_10]  #121 (line in Coconut source)
    ) -> IO[Unit]:  #122 (line in Coconut source)
    """
    modifyAtomicLRU' :: (LRU key val -> IO (LRU key val)) -> AtomicLRU key val -> IO ()
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVar_)(cache.mvar, func)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyAtomicLRU_)  #119 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "AtomicLRU",  #130 (line in Coconut source)
    "newAtomicLRU",  #131 (line in Coconut source)
    "fromList",  #132 (line in Coconut source)
    "toList",  #133 (line in Coconut source)
    "maxSize",  #134 (line in Coconut source)
    "size",  #135 (line in Coconut source)
    "insert",  #136 (line in Coconut source)
    "lookup",  #137 (line in Coconut source)
    "delete",  #138 (line in Coconut source)
    "pop",  #139 (line in Coconut source)
    "modifyAtomicLRU",  #140 (line in Coconut source)
    "modifyAtomicLRU_"]  #141 (line in Coconut source)
