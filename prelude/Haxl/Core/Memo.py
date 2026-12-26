#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8cef9920

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Haxl/Core/Memo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Memo: computations that are only run once.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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

from prelude.base.classes import mempty  #7 (line in Coconut source)
from prelude.Data.IORef import IORef  #10 (line in Coconut source)
from prelude.Haxl.Core.DataCache import _put  #11 (line in Coconut source)
from prelude.Haxl.Core.DataCache import CacheEntry  #11 (line in Coconut source)
from prelude.Haxl.Core.DataCache import found  #11 (line in Coconut source)
from prelude.Haxl.Core.DataCache import notShowable  #11 (line in Coconut source)
from prelude.Haxl.Core.Exception import CriticalError  #12 (line in Coconut source)
from prelude.Haxl.Core.Exception import InvalidParameter  #12 (line in Coconut source)
from prelude.Haxl.Core.Monad import Blocked  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import DataCacheItem  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import Done  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import Enter  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import Env  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import GenHaxl  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import IVar  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import Ok  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import Raised  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import Result  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import Throw  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import ThrowHaxl  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import ThrowIO  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import addJob  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import getIVarWithWrites  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import logWrites  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import newRef  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import nextCallId  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import putIVar  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import raising  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import readRef  #13 (line in Coconut source)
from prelude.Haxl.Core.Monad import writeRef  #13 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.Haxl.Core.Profile import incrementMemoHitCounterFor  #38 (line in Coconut source)
from prelude.Haxl.Core.Profile import isProfiling  #38 (line in Coconut source)
from prelude.Haxl.Core.Profile import withLabel  #38 (line in Coconut source)
from prelude.Haxl.Core.Fetch import _addStats  #41 (line in Coconut source)
from prelude.Haxl.Core.Stats import CallId  #42 (line in Coconut source)
from prelude.Haxl.Core.Stats import MemoCall  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def cachedComputation(req: T.Any, action: T.Any) -> GenHaxl:  #45 (line in Coconut source)
    """
    cachedComputation
        :: (Eq (req a), Hashable (req a), Typeable (req a), Monoid w)
        => req a -> GenHaxl u w a -> GenHaxl u w a
    -- a computation that is the answer to a request, and is only run the first time
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: _computed(e, req, action))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cachedComputation)  #45 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _computed(e: Env, req: T.Any, action: T.Any) -> T.Any:  #55 (line in Coconut source)
    item: DataCacheItem = found(req, e.memoCache)  #56 (line in Coconut source)
    if item is None:  #57 (line in Coconut source)
        return _coconut_tail_call_of(_computing)(e, req, action)  #58 (line in Coconut source)
    incrementMemoHitCounterFor(e, item.callId, True)  #59 (line in Coconut source)
    return _coconut_tail_call_of(getIVarWithWrites)(item.ivar)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_computed)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _computing(e: Env, req: T.Any, action: T.Any) -> T.Any:  #63 (line in Coconut source)
    ivar: IVar[T.Any] = IVar()  #64 (line in Coconut source)
    callId = nextCallId(e)  #65 (line in Coconut source)
    _put(e.memoCache, CacheEntry(  #66 (line in Coconut source)
        req, notShowable, notShowable, DataCacheItem(ivar, callId)))  #67 (line in Coconut source)
    return _coconut_tail_call_of(_execMemo)(e, action, ivar, callId)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_computing)  #63 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def preCacheComputation(req: T.Any, action: T.Any) -> GenHaxl:  #72 (line in Coconut source)
    """
    preCacheComputation
        :: (Eq (req a), Hashable (req a), Typeable (req a), Monoid w)
        => req a -> GenHaxl u w a -> GenHaxl u w a
    -- cachedComputation, where it's a mistake if there's an answer already
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(  #79 (line in Coconut source)
        lambda e: _computing(e, req, action) if found(req, e.memoCache) is None  #80 (line in Coconut source)
        else Throw(InvalidParameter("preCacheComputation: key is already cached")))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preCacheComputation)  #72 (line in Coconut source)


class _coconut_union__MemoStatus(_coconut.union_base):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_MemoEmpty], _coconut.typing.Type[_MemoReady], _coconut.typing.Type[_MemoRun]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__MemoStatus]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('_MemoEmpty', '_MemoReady', '_MemoRun')  #85 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__MemoStatus = _coconut.class_named(_coconut_py_str('_MemoStatus'))(_coconut_union__MemoStatus)  #85 (line in Coconut source)
class _MemoEmpty(_coconut_union__MemoStatus, _coconut.collections.namedtuple("_MemoEmpty", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class _MemoReady(_coconut_union__MemoStatus, _coconut.NamedTuple("_MemoReady", [("action", 'T.Any'), ("callId", 'CallId')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('action', 'callId')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        action: T.Any  #87 (line in Coconut source)
        callId: CallId  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, callId,) = _coconut.data_field_getters(2)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'callId'))  #87 (line in Coconut source)
class _MemoRun(_coconut_union__MemoStatus, _coconut.NamedTuple("_MemoRun", [("ivar", 'IVar[T.Any]'), ("callId", 'CallId')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('ivar', 'callId')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        ivar: IVar[T.Any]  #88 (line in Coconut source)
        callId: CallId  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ivar, callId,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ivar', 'callId'))  #88 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    _MemoStatus = _MemoEmpty | _MemoReady | _MemoRun  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union__MemoStatus.__union_variants__ = (_MemoEmpty, _MemoReady, _MemoRun)  #85 (line in Coconut source)
    _coconut_union__MemoStatus.__union__ = _coconut_union__MemoStatus  #85 (line in Coconut source)
    _MemoStatus = _coconut_union__MemoStatus  #85 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #91 (line in Coconut source)
if TYPE_CHECKING:  #91 (line in Coconut source)
    class _coconut_data_fields_MemoVar(_coconut.typing.Tuple['IORef[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
        __match_args__ = ('ref',)  #91 (line in Coconut source)
        def __new__(cls, ref: 'IORef[T.Any]') -> 'MemoVar[_coconut.typing.Any]':  #91 (line in Coconut source)
            raise _coconut.NotImplementedError()  #91 (line in Coconut source)
        @_coconut.property  #91 (line in Coconut source)
        def ref(self) -> 'IORef[T.Any]':  #91 (line in Coconut source)
            raise _coconut.NotImplementedError()  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    class _coconut_data_fields_MemoVar(_coconut.NamedTuple("MemoVar", [("ref", 'IORef[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
        __slots__ = ()  #91 (line in Coconut source)
class MemoVar(_coconut_data_fields_MemoVar[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
    """
    newtype MemoVar u w a
    -- somewhere for a computation that should only be run once
    """  #95 (line in Coconut source)

    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('ref',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        ref: IORef[T.Any]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

    def __repr__(self) -> str:  #97 (line in Coconut source)
        return "<MemoVar>"  #97 (line in Coconut source)


    #: newMemo :: GenHaxl u w (MemoVar u w a)
    #: -- a MemoVar with nothing in it, for prepareMemo, so that computations can
    #: --  refer to each other

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #97 (line in Coconut source)

newMemo: GenHaxl[T.Any, T.Any, MemoVar[T.Any]] = GenHaxl(  #103 (line in Coconut source)
    lambda _: Done(MemoVar(newRef(_MemoEmpty()))))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def prepareMemo(memoVar: MemoVar[T.Any], action: T.Any) -> GenHaxl[T.Any, T.Any, Unit]:  #108 (line in Coconut source)
    """
    prepareMemo :: MemoVar u w a -> GenHaxl u w a -> GenHaxl u w ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: Done(writeRef(memoVar.ref, _MemoReady(action, nextCallId(e)))))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepareMemo)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def newMemoWith(action: T.Any) -> GenHaxl[T.Any, T.Any, MemoVar[T.Any]]:  #115 (line in Coconut source)
    """
    newMemoWith :: GenHaxl u w a -> GenHaxl u w (MemoVar u w a)
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: Done(MemoVar(newRef(_MemoReady(action, nextCallId(e))))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMemoWith)  #115 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def runMemo(memoVar: MemoVar[_coconut_typevar_A_1]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_1]:  #122 (line in Coconut source)
    """
    runMemo :: Monoid w => MemoVar u w a -> GenHaxl u w a
    -- the result of a MemoVar's computation, which is run the first time
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: _runningMemo(e, memoVar))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMemo)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _runningMemo(e: Env, memoVar: MemoVar[T.Any]) -> T.Any:  #130 (line in Coconut source)
    _coconut_case_match_to_0 = readRef(memoVar.ref)  #131 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #132 (line in Coconut source)
    if TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #132 (line in Coconut source)
        _coconut_match_set_name_action = _coconut_sentinel  #132 (line in Coconut source)
        _coconut_match_set_name_callId = _coconut_sentinel  #132 (line in Coconut source)
        action = _coconut_sentinel  #132 (line in Coconut source)
        callId = _coconut_sentinel  #132 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _MemoReady):  #132 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _MemoReady and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _MemoReady, '_MemoReady', 2)  #132 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #132 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_0[0]  #132 (line in Coconut source)
            _coconut_match_set_name_callId = _coconut_match_temp_0[1]  #132 (line in Coconut source)
            _coconut_case_match_check_0 = True  #132 (line in Coconut source)
    if _coconut_case_match_check_0:  #132 (line in Coconut source)
        action = _coconut_match_set_name_action  #132 (line in Coconut source)
        callId = _coconut_match_set_name_callId  #132 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
        ivar: IVar[T.Any] = IVar()  #133 (line in Coconut source)
        writeRef(memoVar.ref, _MemoRun(ivar, callId))  #134 (line in Coconut source)
        return _coconut_tail_call_of(_execMemo)(e, action, ivar, callId)  #135 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
            _coconut_match_set_name_known = _coconut_sentinel  #136 (line in Coconut source)
            _coconut_match_set_name_usedId = _coconut_sentinel  #136 (line in Coconut source)
            known = _coconut_sentinel  #136 (line in Coconut source)
            usedId = _coconut_sentinel  #136 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _MemoRun):  #136 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _MemoRun and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _MemoRun, '_MemoRun', 2)  #136 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #136 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_1[0]  #136 (line in Coconut source)
                _coconut_match_set_name_usedId = _coconut_match_temp_1[1]  #136 (line in Coconut source)
                _coconut_case_match_check_0 = True  #136 (line in Coconut source)
        if _coconut_case_match_check_0:  #136 (line in Coconut source)
            known = _coconut_match_set_name_known  #136 (line in Coconut source)
            usedId = _coconut_match_set_name_usedId  #136 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
            incrementMemoHitCounterFor(e, usedId, True)  #137 (line in Coconut source)
            return _coconut_tail_call_of(getIVarWithWrites)(known)  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        return _coconut_tail_call_of(raising)(e, CriticalError("Attempting to run empty memo."))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runningMemo)  #130 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _execMemo(e: Env, action: T.Any, ivar: IVar[T.Any], callId: CallId) -> Result:  #143 (line in Coconut source)
    """Runs a computation, and puts its result, and what it writes, into ivar."""  #144 (line in Coconut source)
    if isProfiling(e):  #145 (line in Coconut source)
        incrementMemoHitCounterFor(e, callId, False)  #146 (line in Coconut source)
        _addStats(e, MemoCall(callId))  #147 (line in Coconut source)
    inner = e.with_(writeLogsRef=newRef(mempty), memoKey=callId)  #148 (line in Coconut source)
    return _coconut_tail_call_of(Enter)(inner, action, _coconut_partial(_memoized, e, inner, ivar))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execMemo)  #143 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _memoized(e: Env, inner: Env, ivar: IVar[T.Any], result: Result) -> Result:  #152 (line in Coconut source)
    writes = readRef(inner.writeLogsRef)  #153 (line in Coconut source)
    _coconut_case_match_to_1 = result  #154 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #155 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #155 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
        x = _coconut_sentinel  #155 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Done):  #155 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Done, 'Done', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #155 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #155 (line in Coconut source)
            _coconut_case_match_check_1 = True  #155 (line in Coconut source)
    if _coconut_case_match_check_1:  #155 (line in Coconut source)
        x = _coconut_match_set_name_x  #155 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            try: assert _coconut.isinstance(result, Done)  #155 (line in Coconut source)
            finally: pass  #155 (line in Coconut source)
        putIVar(ivar, Ok(x, Just(writes)), e)  #156 (line in Coconut source)
        logWrites(e, writes)  #157 (line in Coconut source)
        return result  #158 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #159 (line in Coconut source)
            try: assert not _coconut.isinstance(result, _coconut.unhandled_data_type(Done, 1)[0] or Done)  #159 (line in Coconut source)
            finally: pass  #159 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #159 (line in Coconut source)
            exc = _coconut_sentinel  #159 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Throw):  #159 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Throw, 'Throw', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #159 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_3[0]  #159 (line in Coconut source)
                _coconut_case_match_check_1 = True  #159 (line in Coconut source)
        if _coconut_case_match_check_1:  #159 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #159 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                try: assert _coconut.isinstance(result, Throw)  #159 (line in Coconut source)
                finally: pass  #159 (line in Coconut source)
            putIVar(ivar, ThrowHaxl(exc, Just(writes)), e)  #160 (line in Coconut source)
            logWrites(e, writes)  #161 (line in Coconut source)
            return result  #162 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #163 (line in Coconut source)
            try: assert not _coconut.isinstance(result, _coconut.unhandled_data_type(Throw, 1)[0] or Throw)  #163 (line in Coconut source)
            finally: pass  #163 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #163 (line in Coconut source)
            exc = _coconut_sentinel  #163 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Raised):  #163 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Raised, 'Raised', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #163 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_4[0]  #163 (line in Coconut source)
                _coconut_case_match_check_1 = True  #163 (line in Coconut source)
        if _coconut_case_match_check_1:  #163 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #163 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                try: assert _coconut.isinstance(result, Raised)  #163 (line in Coconut source)
                finally: pass  #163 (line in Coconut source)
            putIVar(ivar, ThrowIO(exc), e)  #164 (line in Coconut source)
            return result  #165 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #166 (line in Coconut source)
            _coconut_match_set_name_waitingFor = _coconut_sentinel  #166 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #166 (line in Coconut source)
            waitingFor = _coconut_sentinel  #166 (line in Coconut source)
            cont = _coconut_sentinel  #166 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Blocked):  #166 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Blocked, 'Blocked', 2)  # type: _coconut_matched_fields  #166 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #166 (line in Coconut source)
                _coconut_match_set_name_waitingFor = _coconut_match_temp_5[0]  #166 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_5[1]  #166 (line in Coconut source)
                _coconut_case_match_check_1 = True  #166 (line in Coconut source)
        if _coconut_case_match_check_1:  #166 (line in Coconut source)
            waitingFor = _coconut_match_set_name_waitingFor  #166 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #166 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #166 (line in Coconut source)
            addJob(inner, cont, ivar, waitingFor)  #167 (line in Coconut source)
            return _coconut_tail_call_of(Blocked)(ivar, getIVarWithWrites(ivar))  #168 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Raised, 1)[0] or Raised, _coconut.unhandled_data_type(Blocked, 2)[0] or Blocked))  #169 (line in Coconut source)
            finally: pass  #169 (line in Coconut source)
        return result  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_memoized)  #152 (line in Coconut source)


class MemoKey(_coconut.NamedTuple("MemoKey", [("key", 'T.Any')])):  #173 (line in Coconut source)
    """What memo's computations are cached by."""  #174 (line in Coconut source)


    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('key',)  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        key: T.Any  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #173 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def memo(key: T.Any, action: T.Any) -> GenHaxl:  #177 (line in Coconut source)
    """
    memo :: (Typeable a, Typeable k, Hashable k, Eq k, Monoid w) => k -> GenHaxl u w a -> GenHaxl u w a
    -- a computation that's only run the first time that there's one with this key.
    --  The key has to have everything in it that the computation depends on:
    --
    --      def friendsOfFriends(user) = memo(("friendsOfFriends", user), ...)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(cachedComputation)(MemoKey((type(key), key)), action)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memo)  #177 (line in Coconut source)


class MemoFingerprintKey(_coconut.NamedTuple("MemoFingerprintKey", [("module", 'str'), ("name", 'str')])):  #188 (line in Coconut source)
    """
    data MemoFingerprintKey a
    -- where a computation is in a program: MemoFingerprintKey(__name__, "friends")
    """  #192 (line in Coconut source)


    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('module', 'name')  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        module: str  #188 (line in Coconut source)
        name: str  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (module, name,) = _coconut.data_field_getters(2)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('module', 'name'))  #188 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def memoFingerprint(key: MemoFingerprintKey, action: T.Any) -> GenHaxl:  #195 (line in Coconut source)
    """
    memoFingerprint
        :: (Typeable a, Monoid w) => MemoFingerprintKey a -> GenHaxl u w a -> GenHaxl u w a
    -- memo by where a computation is, which is its label too
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(withLabel)(f"{key.module}.{key.name}", cachedComputation(key, action))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memoFingerprint)  #195 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def memoUnique(  #204 (line in Coconut source)
    fingerprint: MemoFingerprintKey,  #205 (line in Coconut source)
    label: str,  #206 (line in Coconut source)
    key: T.Any,  #207 (line in Coconut source)
    action: T.Any  #208 (line in Coconut source)
    ) -> GenHaxl:  #209 (line in Coconut source)
    """
    memoUnique
        :: (Typeable a, Typeable k, Hashable k, Eq k, Monoid w)
        => MemoFingerprintKey a -> Text -> k -> GenHaxl u w a -> GenHaxl u w a
    -- memo by where a computation is and a key, with a label
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(withLabel)(label, memo((fingerprint, key), action))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memoUnique)  #204 (line in Coconut source)


def memoize(action: T.Any) -> GenHaxl:  #219 (line in Coconut source)
    """
    memoize :: Monoid w => GenHaxl u w a -> GenHaxl u w (GenHaxl u w a)
    -- makes a computation into one that's only run once
    """  #223 (line in Coconut source)
    return fmap(runMemo, newMemoWith(action))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memoize)  #219 (line in Coconut source)


def _memoizing(func: T.Any) -> T.Any:  #227 (line in Coconut source)
    table = newRef(frozendict())  #228 (line in Coconut source)
    return lambda *args: GenHaxl(lambda e: _memoFor(e, table, func, args))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_memoizing)  #227 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _memoFor(e: Env, table: IORef[T.Any], func: T.Any, args: T.Any) -> T.Any:  #232 (line in Coconut source)
    if args not in readRef(table):  #233 (line in Coconut source)
        writeRef(table, readRef(table) | {  #234 (line in Coconut source)
            args: MemoVar(newRef(_MemoReady(func(*args), nextCallId(e))))})  #235 (line in Coconut source)
    return _coconut_tail_call_of(runMemo)(readRef(table)[args])  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_memoFor)  #232 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def memoize1(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]) -> GenHaxl[T.Any, T.Any, _coconut.typing.Callable[[_coconut_typevar_A_2], GenHaxl]]:  #240 (line in Coconut source)
    """
    memoize1 :: (Eq a, Hashable a, Monoid w) => (a -> GenHaxl u w b) -> GenHaxl u w (a -> GenHaxl u w b)
    -- makes a function into one that's only run once for each argument
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda _: Done(_memoizing(func)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memoize1)  #240 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def memoize2(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_0], T.Any]) -> GenHaxl[T.Any, T.Any, _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_0], GenHaxl]]:  #248 (line in Coconut source)
    """
    memoize2
        :: (Eq a, Hashable a, Eq b, Hashable b, Monoid w)
        => (a -> b -> GenHaxl u w c) -> GenHaxl u w (a -> b -> GenHaxl u w c)
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda _: Done(_memoizing(func)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memoize2)  #248 (line in Coconut source)


__all__ = [  #257 (line in Coconut source)
    "cachedComputation",  #258 (line in Coconut source)
    "preCacheComputation",  #259 (line in Coconut source)
    "MemoVar",  #260 (line in Coconut source)
    "newMemo",  #261 (line in Coconut source)
    "prepareMemo",  #262 (line in Coconut source)
    "newMemoWith",  #263 (line in Coconut source)
    "runMemo",  #264 (line in Coconut source)
    "MemoKey",  #265 (line in Coconut source)
    "memo",  #266 (line in Coconut source)
    "MemoFingerprintKey",  #267 (line in Coconut source)
    "memoFingerprint",  #268 (line in Coconut source)
    "memoUnique",  #269 (line in Coconut source)
    "memoize",  #270 (line in Coconut source)
    "memoize1",  #271 (line in Coconut source)
    "memoize2"]  #272 (line in Coconut source)
