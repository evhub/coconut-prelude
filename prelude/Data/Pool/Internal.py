#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa490cd01

# Compiled with Coconut version 3.4.0-post_dev31
# This file was compiled from ../../../prelude-source/Data/Pool/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Pool.Internal (from the resource-pool package): how pools hand out
resources.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import threading as _threading  #7 (line in Coconut source)
import time as _time  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import join  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.foldable import mapM  #13 (line in Coconut source)
from prelude.base.foldable import mapM_  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent import getNumCapabilities  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import takeTMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryPutTMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryTakeTMVar  #16 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #17 (line in Coconut source)
from prelude.Control.Exception import mask_  #17 (line in Coconut source)
from prelude.Control.Exception import onException  #17 (line in Coconut source)
from prelude.Control.Exception import throwIO  #17 (line in Coconut source)
from prelude.Control.Exception import try_  #17 (line in Coconut source)
from prelude.Data.Either import lefts  #18 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #19 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #19 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #19 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #19 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #19 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #19 (line in Coconut source)


# Configuration:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_PoolConfig(_coconut.typing.Tuple['IO[_coconut_typevar_A_0]', '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]', 'float', 'int', 'Maybe[int]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('createResource', 'freeResource', 'poolCacheTTL', 'poolMaxResources', 'poolNumStripes', 'pcLabel')  #25 (line in Coconut source)
        def __new__(cls,  #25 (line in Coconut source)
            createResource: 'IO[_coconut_typevar_A_0]',  #26 (line in Coconut source)
            freeResource: '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]',  #27 (line in Coconut source)
            poolCacheTTL: 'float',  #28 (line in Coconut source)
            poolMaxResources: 'int',  #29 (line in Coconut source)
            poolNumStripes: 'Maybe[int]',  #30 (line in Coconut source)
            pcLabel: 'str'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def createResource(self) -> 'IO[_coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def freeResource(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def poolCacheTTL(self) -> 'float':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def poolMaxResources(self) -> 'int':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def poolNumStripes(self) -> 'Maybe[int]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def pcLabel(self) -> 'str':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_PoolConfig(_coconut.typing.NamedTuple("PoolConfig", [("createResource", 'IO[_coconut_typevar_A_0]'), ("freeResource", '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]'), ("poolCacheTTL", 'float'), ("poolMaxResources", 'int'), ("poolNumStripes", 'Maybe[int]'), ("pcLabel", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class PoolConfig(_coconut_data_fields_PoolConfig[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data PoolConfig a
    -- how to make a pool's resources, and how many to keep for how long
    """  #36 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('createResource', 'freeResource', 'poolCacheTTL', 'poolMaxResources', 'poolNumStripes', 'pcLabel')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        createResource: IO[_coconut_typevar_A_0]  #25 (line in Coconut source)
        freeResource: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]  #25 (line in Coconut source)
        poolCacheTTL: float  #25 (line in Coconut source)
        poolMaxResources: int  #25 (line in Coconut source)
        poolNumStripes: Maybe[int]  #25 (line in Coconut source)
        pcLabel: str  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (createResource, freeResource, poolCacheTTL, poolMaxResources, poolNumStripes, pcLabel,) = _coconut.data_field_getters(6)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    def __new__(cls,  #25 (line in Coconut source)
        createResource: IO[_coconut_typevar_A_0],  #26 (line in Coconut source)
        freeResource: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]],  #27 (line in Coconut source)
        poolCacheTTL: float,  #28 (line in Coconut source)
        poolMaxResources: int,  #29 (line in Coconut source)
        poolNumStripes: Maybe[int]=Just(1),  #30 (line in Coconut source)
        pcLabel: str=""):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (createResource, freeResource, poolCacheTTL, poolMaxResources, poolNumStripes, pcLabel))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1]}  #25 (line in Coconut source)
        _field_defaults = {"poolNumStripes": __new__.__defaults__[0], "pcLabel": __new__.__defaults__[1]}  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('createResource', 'freeResource', 'poolCacheTTL', 'poolMaxResources', 'poolNumStripes', 'pcLabel'))  #25 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #39 (line in Coconut source)

def defaultPoolConfig(create: IO[_coconut_typevar_A_1], free: _coconut.typing.Callable[[_coconut_typevar_A_1], IO[T.Any]], ttl: float, max_resources: int) -> PoolConfig[_coconut_typevar_A_1]:  #39 (line in Coconut source)
    """
    defaultPoolConfig :: IO a -> (a -> IO ()) -> Double -> Int -> PoolConfig a
    -- with what creates a resource, what destroys one, how many seconds to
    --  keep an unused one for (at least 0.5), and how many there can be
    """  #44 (line in Coconut source)
    return PoolConfig(create, free, ttl, max_resources)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultPoolConfig)  #39 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def setNumStripes(stripes: Maybe[int], config: PoolConfig[_coconut_typevar_A_2]) -> PoolConfig[_coconut_typevar_A_2]:  #48 (line in Coconut source)
    """
    setNumStripes :: Maybe Int -> PoolConfig a -> PoolConfig a
    -- the number of separate pools that threads are divided between (1 by
    --  default), or, for Nothing, one for each processor
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(poolNumStripes=stripes)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNumStripes)  #48 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def setPoolLabel(label: str, config: PoolConfig[_coconut_typevar_A_3]) -> PoolConfig[_coconut_typevar_A_3]:  #57 (line in Coconut source)
    """
    setPoolLabel :: Text -> PoolConfig a -> PoolConfig a
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(pcLabel=label)  #61 (line in Coconut source)


# Pools:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPoolLabel)  #57 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields_Entry(_coconut.typing.Tuple['_coconut_typevar_A_4', 'float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #67 (line in Coconut source)
        __match_args__ = ('entry', 'lastUsed')  #67 (line in Coconut source)
        def __new__(cls, entry: '_coconut_typevar_A_4', lastUsed: 'float'):  #67 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def entry(self) -> '_coconut_typevar_A_4':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def lastUsed(self) -> 'float':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields_Entry(_coconut.typing.NamedTuple("Entry", [("entry", '_coconut_typevar_A_4'), ("lastUsed", 'float')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class Entry(_coconut_data_fields_Entry[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #67 (line in Coconut source)
    """A resource that's in a pool, and when it was put there."""  #68 (line in Coconut source)


    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('entry', 'lastUsed')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        entry: _coconut_typevar_A_4  #67 (line in Coconut source)
        lastUsed: float  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entry, lastUsed,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entry', 'lastUsed'))  #67 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #71 (line in Coconut source)
if TYPE_CHECKING:  #71 (line in Coconut source)
    class _coconut_data_fields_Stripe(_coconut.typing.Tuple['int', 'T.Tuple[Entry[_coconut_typevar_A_5], ...]', 'T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #71 (line in Coconut source)
        __match_args__ = ('available', 'cache', 'queue')  #71 (line in Coconut source)
        def __new__(cls, available: 'int', cache: 'T.Tuple[Entry[_coconut_typevar_A_5], ...]', queue: 'T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]'):  #71 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def available(self) -> 'int':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def cache(self) -> 'T.Tuple[Entry[_coconut_typevar_A_5], ...]':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def queue(self) -> 'T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    class _coconut_data_fields_Stripe(_coconut.typing.NamedTuple("Stripe", [("available", 'int'), ("cache", 'T.Tuple[Entry[_coconut_typevar_A_5], ...]'), ("queue", 'T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #71 (line in Coconut source)
        __slots__ = ()  #71 (line in Coconut source)
class Stripe(_coconut_data_fields_Stripe[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #71 (line in Coconut source)
    """
    How many more resources can be taken, the ones there are (newest first),
    and, if none can be, the threads that are waiting for one, each of which
    will get a resource, or Nothing to say that it can make one.
    """  #76 (line in Coconut source)


    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('available', 'cache', 'queue')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        available: int  #71 (line in Coconut source)
        cache: T.Tuple[Entry[_coconut_typevar_A_5], ...]  #71 (line in Coconut source)
        queue: T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (available, cache, queue,) = _coconut.data_field_getters(3)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('available', 'cache', 'queue'))  #71 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #79 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    class _coconut_data_fields_LocalPool(_coconut.typing.Tuple['int', 'TVar[Stripe[_coconut_typevar_A_6]]', 'PoolConfig[_coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #79 (line in Coconut source)
        __match_args__ = ('stripeId', 'stripeVar', 'localConfig')  #79 (line in Coconut source)
        def __new__(cls, stripeId: 'int', stripeVar: 'TVar[Stripe[_coconut_typevar_A_6]]', localConfig: 'PoolConfig[_coconut_typevar_A_6]'):  #79 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def stripeId(self) -> 'int':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def stripeVar(self) -> 'TVar[Stripe[_coconut_typevar_A_6]]':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def localConfig(self) -> 'PoolConfig[_coconut_typevar_A_6]':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    class _coconut_data_fields_LocalPool(_coconut.typing.NamedTuple("LocalPool", [("stripeId", 'int'), ("stripeVar", 'TVar[Stripe[_coconut_typevar_A_6]]'), ("localConfig", 'PoolConfig[_coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #79 (line in Coconut source)
        __slots__ = ()  #79 (line in Coconut source)
class LocalPool(_coconut_data_fields_LocalPool[_coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_A_6]):  #79 (line in Coconut source)
    """
    data LocalPool a
    -- which part of a pool a resource came from
    """  #83 (line in Coconut source)

    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('stripeId', 'stripeVar', 'localConfig')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        stripeId: int  #79 (line in Coconut source)
        stripeVar: TVar[Stripe[_coconut_typevar_A_6]]  #79 (line in Coconut source)
        localConfig: PoolConfig[_coconut_typevar_A_6]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stripeId, stripeVar, localConfig,) = _coconut.data_field_getters(3)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

    def __repr__(self) -> str:  #85 (line in Coconut source)
        return f"<LocalPool {self.stripeId}>"  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stripeId', 'stripeVar', 'localConfig'))  #85 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #88 (line in Coconut source)
if TYPE_CHECKING:  #88 (line in Coconut source)
    class _coconut_data_fields_Pool(_coconut.typing.Tuple['PoolConfig[_coconut_typevar_A_7]', '_coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #88 (line in Coconut source)
        __match_args__ = ('poolConfig', 'localPools')  #88 (line in Coconut source)
        def __new__(cls, poolConfig: 'PoolConfig[_coconut_typevar_A_7]', localPools: '_coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]'):  #88 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def poolConfig(self) -> 'PoolConfig[_coconut_typevar_A_7]':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def localPools(self) -> '_coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    class _coconut_data_fields_Pool(_coconut.typing.NamedTuple("Pool", [("poolConfig", 'PoolConfig[_coconut_typevar_A_7]'), ("localPools", '_coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #88 (line in Coconut source)
        __slots__ = ()  #88 (line in Coconut source)
class Pool(_coconut_data_fields_Pool[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #88 (line in Coconut source)
    """
    data Pool a
    -- a set of resources, such as connections, that threads take turns with
    """  #92 (line in Coconut source)

    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('poolConfig', 'localPools')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        poolConfig: PoolConfig[_coconut_typevar_A_7]  #88 (line in Coconut source)
        localPools: _coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (poolConfig, localPools,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

    def __repr__(self) -> str:  #94 (line in Coconut source)
        return f"<Pool {self.poolConfig.pcLabel}>"  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('poolConfig', 'localPools'))  #94 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #97 (line in Coconut source)

@do  #97 (line in Coconut source)
async def newPool(config: PoolConfig[_coconut_typevar_A_8]) -> IO[Pool[_coconut_typevar_A_8]]:  #98 (line in Coconut source)
    """
    newPool :: PoolConfig a -> IO (Pool a)
    -- a pool that's empty until something is taken from it. Resources that
    --  aren't used for a while are destroyed; destroyAllResources does it
    --  right away
    """  #104 (line in Coconut source)
    stripes = await maybe(getNumCapabilities, pure, config.poolNumStripes)  #105 (line in Coconut source)
    problem = _config_problem(config, stripes)  #106 (line in Coconut source)
    if problem:  #107 (line in Coconut source)
        return throwIO(ValueError(problem))  #108 (line in Coconut source)
    base, extra = divmod(config.poolMaxResources, stripes)  #109 (line in Coconut source)
    pools = await IO(lambda: [  #110 (line in Coconut source)
        LocalPool(n + 1, unIO(newTVarIO(Stripe(base + int(n < extra), (), ()))), config) for n in range(stripes)])  #111 (line in Coconut source)
    return pure(Pool(config, pools))  #113 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPool)  #97 (line in Coconut source)


def _config_problem(config: PoolConfig[T.Any], stripes: int) -> _coconut.typing.Optional[str]:  #116 (line in Coconut source)
    return next((  #116 (line in Coconut source)
        problem for problem, wrong in (  #117 (line in Coconut source)
            ("poolCacheTTL must be at least 0.5", not config.poolCacheTTL >= 0.5),  #119 (line in Coconut source)
            ("poolMaxResources must be at least 1", config.poolMaxResources < 1),  #120 (line in Coconut source)
            ("numStripes must be at least 1", stripes < 1),  #121 (line in Coconut source)
            ("poolMaxResources must not be smaller than numStripes", config.poolMaxResources < stripes)  #122 (line in Coconut source)
        ) if wrong)  #123 (line in Coconut source)
        , None)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_config_problem)  #116 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def createPool(create: IO[_coconut_typevar_A_9], free: _coconut.typing.Callable[[_coconut_typevar_A_9], IO[T.Any]], stripes: int, ttl: float, max_resources: int) -> IO[Pool[_coconut_typevar_A_9]]:  #127 (line in Coconut source)
    """
    createPool :: IO a -> (a -> IO ()) -> Int -> NominalDiffTime -> Int -> IO (Pool a)
    -- the older way to make one, where max_resources is for each stripe
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(newPool)(PoolConfig(create, free, float(ttl), stripes * max_resources, Just(stripes)))  #132 (line in Coconut source)


# Taking resources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createPool)  #127 (line in Coconut source)


class _coconut_union_Acquisition(_coconut.union_base):  #138 (line in Coconut source)
    """
    data Acquisition = Immediate | Delayed
    -- whether a thread had to wait for a resource
    """  #142 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    if TYPE_CHECKING:  #138 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Immediate], _coconut.typing.Type[Delayed]], ...]]'  #138 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Acquisition]]'  #138 (line in Coconut source)
    else:  #138 (line in Coconut source)
        _coconut_union_variants = ('Immediate', 'Delayed')  #138 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Acquisition'))(_coconut_union_Acquisition)  #138 (line in Coconut source)
class Immediate(_coconut_union_Acquisition, _coconut.collections.namedtuple("Immediate", ()), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ()  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)

class Delayed(_coconut_union_Acquisition, _coconut.collections.namedtuple("Delayed", ()), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ()  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)



if TYPE_CHECKING:  #138 (line in Coconut source)
    Acquisition = Immediate | Delayed  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    _coconut_union_Acquisition.__union_variants__ = (Immediate, Delayed)  #138 (line in Coconut source)
    _coconut_union_Acquisition.__union__ = _coconut_union_Acquisition  #138 (line in Coconut source)
    Acquisition = _coconut_union_Acquisition  #138 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    class _coconut_data_fields_Resource(_coconut.typing.Tuple['_coconut_typevar_A_10', 'str', 'int', 'int', 'Acquisition', 'float', 'Maybe[float]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_10]):  #147 (line in Coconut source)
        __match_args__ = ('resource', 'poolLabel', 'stripeNumber', 'availableResources', 'acquisition', 'acquisitionTime', 'creationTime')  #147 (line in Coconut source)
        def __new__(cls,  #147 (line in Coconut source)
            resource: '_coconut_typevar_A_10',  #148 (line in Coconut source)
            poolLabel: 'str',  #149 (line in Coconut source)
            stripeNumber: 'int',  #150 (line in Coconut source)
            availableResources: 'int',  #151 (line in Coconut source)
            acquisition: 'Acquisition',  #152 (line in Coconut source)
            acquisitionTime: 'float',  #153 (line in Coconut source)
            creationTime: 'Maybe[float]'):  #154 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def resource(self) -> '_coconut_typevar_A_10':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def poolLabel(self) -> 'str':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def stripeNumber(self) -> 'int':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def availableResources(self) -> 'int':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def acquisition(self) -> 'Acquisition':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def acquisitionTime(self) -> 'float':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def creationTime(self) -> 'Maybe[float]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    class _coconut_data_fields_Resource(_coconut.typing.NamedTuple("Resource", [("resource", '_coconut_typevar_A_10'), ("poolLabel", 'str'), ("stripeNumber", 'int'), ("availableResources", 'int'), ("acquisition", 'Acquisition'), ("acquisitionTime", 'float'), ("creationTime", 'Maybe[float]')]), _coconut.typing.Generic[_coconut_typevar_A_10]):  #147 (line in Coconut source)
        __slots__ = ()  #147 (line in Coconut source)
class Resource(_coconut_data_fields_Resource[_coconut_typevar_A_10], _coconut.typing.Generic[_coconut_typevar_A_10]):  #147 (line in Coconut source)
    """
    data Resource a
    -- a resource that was taken from a pool, and how many more its stripe has
    --  left, how many seconds were spent waiting for it, and how many creating
    --  it, if it's new
    """  #161 (line in Coconut source)


    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('resource', 'poolLabel', 'stripeNumber', 'availableResources', 'acquisition', 'acquisitionTime', 'creationTime')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        resource: _coconut_typevar_A_10  #147 (line in Coconut source)
        poolLabel: str  #147 (line in Coconut source)
        stripeNumber: int  #147 (line in Coconut source)
        availableResources: int  #147 (line in Coconut source)
        acquisition: Acquisition  #147 (line in Coconut source)
        acquisitionTime: float  #147 (line in Coconut source)
        creationTime: Maybe[float]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resource, poolLabel, stripeNumber, availableResources, acquisition, acquisitionTime, creationTime,) = _coconut.data_field_getters(7)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resource', 'poolLabel', 'stripeNumber', 'availableResources', 'acquisition', 'acquisitionTime', 'creationTime'))  #147 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #164 (line in Coconut source)
if TYPE_CHECKING:  #164 (line in Coconut source)
    _Taken = _coconut.TypeAliasType("_Taken", '(_coconut.typing.Tuple[Resource[_coconut_typevar_A_11], LocalPool[_coconut_typevar_A_11]])', type_params=(_coconut_typevar_A_11,))  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    _Taken = _coconut_type_alias('_Taken', '(_coconut.typing.Tuple[Resource[_coconut_typevar_A_11], LocalPool[_coconut_typevar_A_11]])', _coconut.globals(), None, None, (_coconut_typevar_A_11,))  #164 (line in Coconut source)


_now: IO[float] = IO(_time.monotonic)  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #169 (line in Coconut source)

def _local_pool(pool: Pool[_coconut_typevar_A_12]) -> LocalPool[_coconut_typevar_A_12]:  #169 (line in Coconut source)
    """The part of a pool that this thread takes from."""  #170 (line in Coconut source)
    return pool.localPools[_threading.get_native_id() % len(pool.localPools)]  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_pool)  #169 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #174 (line in Coconut source)

@do  #174 (line in Coconut source)
async def takeFrom(pool: Pool[_coconut_typevar_A_13], wait: bool) -> IO[Maybe[_Taken[_coconut_typevar_A_13]]]:  #175 (line in Coconut source)
    """A resource, waiting for one if there isn't any and wait is true. This has to be masked."""  #176 (line in Coconut source)
    start = await _now  #177 (line in Coconut source)
    local = await IO(lambda: _local_pool(pool))  #178 (line in Coconut source)
    return join(atomically(_reserve(local, wait, start)))  #179 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeFrom)  #174 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #182 (line in Coconut source)

@do  #182 (line in Coconut source)
async def _reserve(local: LocalPool[_coconut_typevar_A_14], wait: bool, start: float) -> STM[IO[Maybe[_Taken[_coconut_typevar_A_14]]]]:  #183 (line in Coconut source)
    """Set aside a resource, resulting in how to get it."""  #184 (line in Coconut source)
    _coconut_case_match_to_0 = await readTVar(local.stripeVar)  #185 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #186 (line in Coconut source)
    if TYPE_CHECKING:  #186 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #186 (line in Coconut source)
        _coconut_match_set_name_cache = _coconut_sentinel  #186 (line in Coconut source)
        _coconut_match_set_name_queue = _coconut_sentinel  #186 (line in Coconut source)
        cache = _coconut_sentinel  #186 (line in Coconut source)
        queue = _coconut_sentinel  #186 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Stripe):  #186 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Stripe and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, Stripe, 'Stripe', 3)  #186 (line in Coconut source)
        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == 0):  #186 (line in Coconut source)
            _coconut_match_set_name_cache = _coconut_match_temp_0[1]  #186 (line in Coconut source)
            _coconut_match_set_name_queue = _coconut_match_temp_0[2]  #186 (line in Coconut source)
            _coconut_case_match_check_0 = True  #186 (line in Coconut source)
    if _coconut_case_match_check_0:  #186 (line in Coconut source)
        cache = _coconut_match_set_name_cache  #186 (line in Coconut source)
        queue = _coconut_match_set_name_queue  #186 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #186 (line in Coconut source)
        if not wait:  #187 (line in Coconut source)
            return pure(IO(lambda: nothing))  #188 (line in Coconut source)
        waiting: TMVar[Maybe[_coconut_typevar_A_14]] = await newEmptyTMVar  #189 (line in Coconut source)
        await writeTVar(local.stripeVar, Stripe(0, cache, (*queue, waiting)))  #190 (line in Coconut source)
        return pure((bind)(_wait_for(local, waiting), _coconut_partial(_taken, local, start, 0, Delayed())))  #191 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #192 (line in Coconut source)
        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #192 (line in Coconut source)
            _coconut_match_set_name_available = _coconut_sentinel  #192 (line in Coconut source)
            _coconut_match_set_name_cache = _coconut_sentinel  #192 (line in Coconut source)
            _coconut_match_set_name_queue = _coconut_sentinel  #192 (line in Coconut source)
            available = _coconut_sentinel  #192 (line in Coconut source)
            cache = _coconut_sentinel  #192 (line in Coconut source)
            queue = _coconut_sentinel  #192 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Stripe):  #192 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Stripe and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, Stripe, 'Stripe', 3)  #192 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #192 (line in Coconut source)
                _coconut_match_set_name_available = _coconut_match_temp_1[0]  #192 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_1[1]  #192 (line in Coconut source)
                _coconut_match_set_name_queue = _coconut_match_temp_1[2]  #192 (line in Coconut source)
                _coconut_case_match_check_0 = True  #192 (line in Coconut source)
        if _coconut_case_match_check_0:  #192 (line in Coconut source)
            available = _coconut_match_set_name_available  #192 (line in Coconut source)
            cache = _coconut_match_set_name_cache  #192 (line in Coconut source)
            queue = _coconut_match_set_name_queue  #192 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #192 (line in Coconut source)
            await writeTVar(local.stripeVar, Stripe(available - 1, cache[1:], queue))  #193 (line in Coconut source)
            cached = Just(cache[0].entry) if cache else nothing  #194 (line in Coconut source)
            return pure(_taken(local, start, available - 1, Immediate(), cached))  #195 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #185 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Stripe):  #185 (line in Coconut source)
                _coconut.match_already_handled()  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #185 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reserve)  #182 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #198 (line in Coconut source)

@do  #198 (line in Coconut source)
async def _taken(  #199 (line in Coconut source)
    local: LocalPool[_coconut_typevar_A_15], start: float, available: int, acquisition: Acquisition, cached: Maybe[_coconut_typevar_A_15]  #200 (line in Coconut source)
    ) -> IO[Maybe[_Taken[_coconut_typevar_A_15]]]:  #201 (line in Coconut source)
    """What was taken, creating it if there wasn't one to reuse."""  #202 (line in Coconut source)
    config = local.localConfig  #203 (line in Coconut source)
    acquired = await _now  #204 (line in Coconut source)
    resource = await maybe((onException)(config.createResource, _release(local, nothing)), pure, cached)  #205 (line in Coconut source)
    created = await _now  #206 (line in Coconut source)
    return pure(Just((  #207 (line in Coconut source)
        Resource(  #208 (line in Coconut source)
            resource, config.pcLabel, local.stripeId, available, acquisition, acquired - start,  #209 (line in Coconut source)
            Just(created - acquired) if cached == nothing else nothing),  #210 (line in Coconut source)
        local)))  #212 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taken)  #198 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def _wait_for(local: LocalPool[_coconut_typevar_A_16], waiting: TMVar[Maybe[_coconut_typevar_A_16]]) -> IO[Maybe[_coconut_typevar_A_16]]:  #216 (line in Coconut source)
    return _coconut_tail_call_of((onException))(atomically(takeTMVar(waiting)), _stop_waiting(local, waiting))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for)  #216 (line in Coconut source)


@do  #220 (line in Coconut source)
async def _stop_waiting(local: LocalPool[T.Any], waiting: TMVar[Maybe[T.Any]]) -> IO[Unit]:  #221 (line in Coconut source)
    _coconut_case_match_to_1 = await atomically(_abandon(waiting))  #222 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #223 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #223 (line in Coconut source)
        _coconut_match_set_name_received = _coconut_sentinel  #223 (line in Coconut source)
        received = _coconut_sentinel  #223 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #223 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut.matched_fields  #223 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #223 (line in Coconut source)
            _coconut_match_set_name_received = _coconut_match_temp_2[0]  #223 (line in Coconut source)
            _coconut_case_match_check_1 = True  #223 (line in Coconut source)
    if _coconut_case_match_check_1:  #223 (line in Coconut source)
        received = _coconut_match_set_name_received  #223 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #223 (line in Coconut source)
        return _release(local, received)  #225 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #226 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #226 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #226 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #226 (line in Coconut source)
                _coconut_case_match_check_1 = True  #226 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #226 (line in Coconut source)
            return pure(())  #227 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #222 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #222 (line in Coconut source)
                _coconut.match_already_handled()  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #222 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop_waiting)  #220 (line in Coconut source)


@do  #230 (line in Coconut source)
async def _abandon(waiting: TMVar[Maybe[T.Any]]) -> STM[Maybe[Maybe[T.Any]]]:  #231 (line in Coconut source)
    received = await tryTakeTMVar(waiting)  #232 (line in Coconut source)
# (a full one is skipped)
    await putTMVar(waiting, nothing)  #234 (line in Coconut source)
    return pure(received)  #235 (line in Coconut source)


# Giving them back:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abandon)  #230 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def _signal(stripe: Stripe[T.Any], returned: Maybe[T.Any], now: float) -> STM[Stripe[T.Any]]:  #241 (line in Coconut source)
        """A stripe, after giving a resource (or, for Nothing, the right to create one) to the next in line."""  #241 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('1 stripe, returned, now', {"stripe": 'Stripe[T.Any]', "returned": 'Maybe[T.Any]', "now": 'float', "return": 'STM[Stripe[T.Any]]'})  #242 (line in Coconut source)
    def _signal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """A stripe, after giving a resource (or, for Nothing, the right to create one) to the next in line."""  #241 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #241 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_0:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_set_name_available = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_returned = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #244 (line in Coconut source)
                available = _coconut_sentinel  #244 (line in Coconut source)
                cache = _coconut_sentinel  #244 (line in Coconut source)
                waiting = _coconut_sentinel  #244 (line in Coconut source)
                rest = _coconut_sentinel  #244 (line in Coconut source)
                returned = _coconut_sentinel  #244 (line in Coconut source)
                now = _coconut_sentinel  #244 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("returned" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #244 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("returned")  #244 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Stripe):  #244 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Stripe and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, Stripe, 'Stripe', 3)  #244 (line in Coconut source)
                    _coconut_match_set_name_returned = _coconut_match_temp_5  #244 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_6  #244 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #244 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_7[0]  #244 (line in Coconut source)
                        _coconut_match_set_name_cache = _coconut_match_temp_7[1]  #244 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[2]  #244 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) >= 1):  #244 (line in Coconut source)
                            _coconut_match_set_name_waiting = _coconut_match_temp_8[0]  #244 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.tuple(_coconut_match_temp_8)[1:]  #244 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_9  #244 (line in Coconut source)
                            if not _coconut_match_kwargs:  #244 (line in Coconut source)
                                _coconut_match_check_0 = True  #244 (line in Coconut source)
            if _coconut_match_check_0:  #244 (line in Coconut source)
                available = _coconut_match_set_name_available  #244 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #244 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #244 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #244 (line in Coconut source)
                returned = _coconut_match_set_name_returned  #244 (line in Coconut source)
                now = _coconut_match_set_name_now  #244 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #244 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _signal:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)

                after = Stripe(available, cache, rest)  #245 (line in Coconut source)
                return _coconut_tail_call_of((bind))(tryPutTMVar(waiting, returned),  #246 (line in Coconut source)
                    (lambda still_waiting: pure(after) if still_waiting else _signal(after, returned, now)))  #247 (line in Coconut source)

        if not _coconut_match_check_0:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #249 (line in Coconut source)
                _coconut_match_set_name_available = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #249 (line in Coconut source)
                available = _coconut_sentinel  #249 (line in Coconut source)
                cache = _coconut_sentinel  #249 (line in Coconut source)
                x = _coconut_sentinel  #249 (line in Coconut source)
                now = _coconut_sentinel  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #249 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #249 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #249 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Stripe)) and (_coconut.isinstance(_coconut_match_temp_11, Just)):  #249 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Stripe and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, Stripe, 'Stripe', 3)  #249 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut.matched_fields  #249 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_12  #249 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #249 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_13[0]  #249 (line in Coconut source)
                        _coconut_match_set_name_cache = _coconut_match_temp_13[1]  #249 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_match_check_0:  #249 (line in Coconut source)
                available = _coconut_match_set_name_available  #249 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #249 (line in Coconut source)
                x = _coconut_match_set_name_x  #249 (line in Coconut source)
                now = _coconut_match_set_name_now  #249 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Stripe(available + 1, (Entry(x, now), *cache), ()))  #249 (line in Coconut source)

        if not _coconut_match_check_0:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #250 (line in Coconut source)
                _coconut_match_set_name_available = _coconut_sentinel  #250 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_sentinel  #250 (line in Coconut source)
                available = _coconut_sentinel  #250 (line in Coconut source)
                cache = _coconut_sentinel  #250 (line in Coconut source)
            if _coconut_match_args_len == 3:  #250 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Stripe):  #250 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Stripe and _coconut.len(_coconut_match_temp_15) == 3 else _coconut_match_data_fields(_coconut_match_temp_15, Stripe, 'Stripe', 3)  #250 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_16[0]  #250 (line in Coconut source)
                        _coconut_match_set_name_cache = _coconut_match_temp_16[1]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_0 = True  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)
                available = _coconut_match_set_name_available  #250 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #250 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Stripe(available + 1, cache, ()))  #250 (line in Coconut source)



        if _coconut_match_check_0 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signal:', _coconut_match_args)  #241 (line in Coconut source)




@do  #253 (line in Coconut source)
async def _release(local: LocalPool[T.Any], returned: Maybe[T.Any]) -> IO[Unit]:  #254 (line in Coconut source)
    now = await _now  #255 (line in Coconut source)
    return mask_((bind)(atomically(_give_back(local, returned, now)),  #256 (line in Coconut source)
        (lambda collect: IO(lambda: _collect_later(local, local.localConfig.poolCacheTTL)) if collect else pure(()))))  #257 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release)  #253 (line in Coconut source)


@do  #261 (line in Coconut source)
async def _give_back(local: LocalPool[T.Any], returned: Maybe[T.Any], now: float) -> STM[bool]:  #262 (line in Coconut source)
    """Whether what's returned is the only thing there, so that nothing is waiting to collect it yet."""  #263 (line in Coconut source)
    before = await readTVar(local.stripeVar)  #264 (line in Coconut source)
    after = await _signal(before, returned, now)  #265 (line in Coconut source)
    await writeTVar(local.stripeVar, after)  #266 (line in Coconut source)
    return pure(not before.cache and len(after.cache) > 0)  #267 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give_back)  #261 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def putResource(local: LocalPool[_coconut_typevar_A_17], x: _coconut_typevar_A_17) -> IO[Unit]:  #270 (line in Coconut source)
    """
    putResource :: LocalPool a -> a -> IO ()
    -- returns a resource to where it was taken from
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(_release)(local, Just(x))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putResource)  #270 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def destroyResource(pool: Pool[_coconut_typevar_A_18], local: LocalPool[_coconut_typevar_A_18], x: _coconut_typevar_A_18) -> IO[Unit]:  #278 (line in Coconut source)
    """
    destroyResource :: Pool a -> LocalPool a -> a -> IO ()
    -- destroys a resource that was taken, making room for another
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(_release(local, nothing), (lambda _: pool.poolConfig.freeResource(x))))  #283 (line in Coconut source)


# Destroying the ones that aren't used:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyResource)  #278 (line in Coconut source)


def _collect_later(local: LocalPool[T.Any], seconds: float) -> Unit:  #289 (line in Coconut source)
    """
    Destroy a stripe's old resources after a while. (Haskell has a thread for
    each stripe, but one that's always waiting would keep deadlocks from being
    noticed, so here there's only one while there's something to destroy.)
    """  #294 (line in Coconut source)
    timer = _threading.Timer(max(seconds, 0), _coconut_partial(_collect, local))  #295 (line in Coconut source)
    timer.name = f"resource-pool: collector #{local.stripeId} ({local.localConfig.pcLabel})"  # NOQA (configuring the timer thread)  #296 (line in Coconut source)
    timer.daemon = True  # NOQA (configuring the timer thread)  #297 (line in Coconut source)
    timer.start()  #298 (line in Coconut source)
    return ()  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect_later)  #289 (line in Coconut source)


def _collect(local: LocalPool[T.Any]) -> None:  #302 (line in Coconut source)
    ttl = local.localConfig.poolCacheTTL  #303 (line in Coconut source)
    try:  #304 (line in Coconut source)
        unIO(cleanStripe(lambda old: _time.monotonic() - old.lastUsed >= ttl, local))  #305 (line in Coconut source)
    finally:  #306 (line in Coconut source)
# (the last is the oldest)
        left = unIO(atomically(readTVar(local.stripeVar))).cache  #308 (line in Coconut source)
        if left:  #309 (line in Coconut source)
            _collect_later(local, left[-1].lastUsed + ttl - _time.monotonic())  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #302 (line in Coconut source)


@do  #313 (line in Coconut source)
async def cleanStripe(is_stale: _coconut.typing.Callable[[Entry[T.Any]], bool], local: LocalPool[T.Any]) -> IO[Unit]:  #314 (line in Coconut source)
    """Destroy the resources in a stripe that is_stale is true of."""  #315 (line in Coconut source)
    return mask_((bind)(atomically(_take_stale(is_stale, local.stripeVar)), _coconut_partial(_free_all, local.localConfig.freeResource)))  #316 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(cleanStripe)  #313 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #319 (line in Coconut source)

@do  #319 (line in Coconut source)
async def _take_stale(is_stale: _coconut.typing.Callable[[Entry[_coconut_typevar_A_19]], bool], var: TVar[Stripe[_coconut_typevar_A_19]]) -> STM[_coconut.typing.Sequence[_coconut_typevar_A_19]]:  #320 (line in Coconut source)
    stripe = await readTVar(var)  #321 (line in Coconut source)
    await writeTVar(var, Stripe(stripe.available, tuple(filter(_coconut_base_compose(is_stale, ((_coconut.operator.not_), 0, False)), stripe.cache)), stripe.queue))  #322 (line in Coconut source)
    return pure([old.entry for old in stripe.cache if is_stale(old)])  #323 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_stale)  #319 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #326 (line in Coconut source)

@do  #326 (line in Coconut source)
async def _free_all(free: _coconut.typing.Callable[[_coconut_typevar_A_20], IO[T.Any]], stale: _coconut.typing.Sequence[_coconut_typevar_A_20]) -> IO[Unit]:  #327 (line in Coconut source)
# every one is freed, even if freeing another fails; only an
# asynchronous exception is thrown
    results = await mapM(lambda x: try_(free(x), BaseException), stale)  #330 (line in Coconut source)
    interrupted = [exc for exc in lefts(results) if (isinstance)(exc, SomeAsyncException)]  #331 (line in Coconut source)
    return throwIO(interrupted[0]) if interrupted else pure(())  #332 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_free_all)  #326 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def destroyAllResources(pool: Pool[T.Any]) -> IO[Unit]:  #335 (line in Coconut source)
    """
    destroyAllResources :: Pool a -> IO ()
    -- destroys the resources that aren't being used, such as when you're done
    --  with the pool, or they're all broken
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_partial(cleanStripe, const(True)), pool.localPools)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyAllResources)  #335 (line in Coconut source)


__all__ = [  #344 (line in Coconut source)
    "newPool",  #345 (line in Coconut source)
    "takeFrom",  #346 (line in Coconut source)
    "cleanStripe",  #347 (line in Coconut source)
    "PoolConfig",  #348 (line in Coconut source)
    "defaultPoolConfig",  #349 (line in Coconut source)
    "setNumStripes",  #350 (line in Coconut source)
    "setPoolLabel",  #351 (line in Coconut source)
    "Entry",  #352 (line in Coconut source)
    "Stripe",  #353 (line in Coconut source)
    "LocalPool",  #354 (line in Coconut source)
    "Pool",  #355 (line in Coconut source)
    "createPool",  #356 (line in Coconut source)
    "Acquisition",  #357 (line in Coconut source)
    "Resource",  #358 (line in Coconut source)
    "putResource",  #359 (line in Coconut source)
    "destroyResource",  #360 (line in Coconut source)
    "destroyAllResources",  #361 (line in Coconut source)
    "Immediate",  #362 (line in Coconut source)
    "Delayed"]  #363 (line in Coconut source)
