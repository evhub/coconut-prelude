#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12e11a29

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Pool/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Pool.Internal (from the resource-pool package): how pools hand out
resources.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
from prelude.Control.Exception import SomeAsyncException  #24 (line in Coconut source)
from prelude.Control.Exception import mask_  #24 (line in Coconut source)
from prelude.Control.Exception import onException  #24 (line in Coconut source)
from prelude.Control.Exception import throwIO  #24 (line in Coconut source)
from prelude.Control.Exception import try_  #24 (line in Coconut source)
from prelude.Data.Either import lefts  #31 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #32 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #32 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #32 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #32 (line in Coconut source)


# Configuration:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_PoolConfig(_coconut.typing.Tuple['IO[_coconut_typevar_A_0]', '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]', 'float', 'int', 'Maybe[int]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('createResource', 'freeResource', 'poolCacheTTL', 'poolMaxResources', 'poolNumStripes', 'pcLabel')  #45 (line in Coconut source)
        def __new__(cls,  #45 (line in Coconut source)
            createResource: 'IO[_coconut_typevar_A_0]',  #46 (line in Coconut source)
            freeResource: '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]',  #47 (line in Coconut source)
            poolCacheTTL: 'float',  #48 (line in Coconut source)
            poolMaxResources: 'int',  #49 (line in Coconut source)
            poolNumStripes: 'Maybe[int]',  #50 (line in Coconut source)
            pcLabel: 'str'):  #51 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def createResource(self) -> 'IO[_coconut_typevar_A_0]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def freeResource(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def poolCacheTTL(self) -> 'float':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def poolMaxResources(self) -> 'int':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def poolNumStripes(self) -> 'Maybe[int]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def pcLabel(self) -> 'str':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_PoolConfig(_coconut.NamedTuple("PoolConfig", [("createResource", 'IO[_coconut_typevar_A_0]'), ("freeResource", '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]'), ("poolCacheTTL", 'float'), ("poolMaxResources", 'int'), ("poolNumStripes", 'Maybe[int]'), ("pcLabel", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class PoolConfig(_coconut_data_fields_PoolConfig[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
    """
    data PoolConfig a
    -- how to make a pool's resources, and how many to keep for how long
    """  #56 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('createResource', 'freeResource', 'poolCacheTTL', 'poolMaxResources', 'poolNumStripes', 'pcLabel')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        createResource: IO[_coconut_typevar_A_0]  #45 (line in Coconut source)
        freeResource: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]  #45 (line in Coconut source)
        poolCacheTTL: float  #45 (line in Coconut source)
        poolMaxResources: int  #45 (line in Coconut source)
        poolNumStripes: Maybe[int]  #45 (line in Coconut source)
        pcLabel: str  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (createResource, freeResource, poolCacheTTL, poolMaxResources, poolNumStripes, pcLabel,) = _coconut.data_field_getters(6)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    def __new__(cls,  #45 (line in Coconut source)
        createResource: IO[_coconut_typevar_A_0],  #46 (line in Coconut source)
        freeResource: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]],  #47 (line in Coconut source)
        poolCacheTTL: float,  #48 (line in Coconut source)
        poolMaxResources: int,  #49 (line in Coconut source)
        poolNumStripes: Maybe[int]=Just(1),  #50 (line in Coconut source)
        pcLabel: str=""):  #51 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (createResource, freeResource, poolCacheTTL, poolMaxResources, poolNumStripes, pcLabel))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1]}  #45 (line in Coconut source)
        _field_defaults = {"poolNumStripes": __new__.__defaults__[0], "pcLabel": __new__.__defaults__[1]}  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('createResource', 'freeResource', 'poolCacheTTL', 'poolMaxResources', 'poolNumStripes', 'pcLabel'))  #45 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)

def defaultPoolConfig(  #59 (line in Coconut source)
    create: IO[_coconut_typevar_A_1],  #60 (line in Coconut source)
    free: _coconut.typing.Callable[[_coconut_typevar_A_1], IO[T.Any]],  #61 (line in Coconut source)
    ttl: float,  #62 (line in Coconut source)
    max_resources: int  #63 (line in Coconut source)
    ) -> PoolConfig[_coconut_typevar_A_1]:  #64 (line in Coconut source)
    """
    defaultPoolConfig :: IO a -> (a -> IO ()) -> Double -> Int -> PoolConfig a
    -- with what creates a resource, what destroys one, how many seconds to
    --  keep an unused one for (at least 0.5), and how many there can be
    """  #69 (line in Coconut source)
    return PoolConfig(create, free, ttl, max_resources)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultPoolConfig)  #59 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def setNumStripes(stripes: Maybe[int], config: PoolConfig[_coconut_typevar_A_2]) -> PoolConfig[_coconut_typevar_A_2]:  #73 (line in Coconut source)
    """
    setNumStripes :: Maybe Int -> PoolConfig a -> PoolConfig a
    -- the number of separate pools that threads are divided between (1 by
    --  default), or, for Nothing, one for each processor
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(poolNumStripes=stripes)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNumStripes)  #73 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def setPoolLabel(label: str, config: PoolConfig[_coconut_typevar_A_3]) -> PoolConfig[_coconut_typevar_A_3]:  #82 (line in Coconut source)
    """
    setPoolLabel :: Text -> PoolConfig a -> PoolConfig a
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(pcLabel=label)  #86 (line in Coconut source)


# Pools:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPoolLabel)  #82 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #92 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    class _coconut_data_fields_Entry(_coconut.typing.Tuple['_coconut_typevar_A_4', 'float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #92 (line in Coconut source)
        __match_args__ = ('entry', 'lastUsed')  #92 (line in Coconut source)
        def __new__(cls, entry: '_coconut_typevar_A_4', lastUsed: 'float'):  #92 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def entry(self) -> '_coconut_typevar_A_4':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def lastUsed(self) -> 'float':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    class _coconut_data_fields_Entry(_coconut.NamedTuple("Entry", [("entry", '_coconut_typevar_A_4'), ("lastUsed", 'float')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #92 (line in Coconut source)
        __slots__ = ()  #92 (line in Coconut source)
class Entry(_coconut_data_fields_Entry[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #92 (line in Coconut source)
    """A resource that's in a pool, and when it was put there."""  #93 (line in Coconut source)


    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('entry', 'lastUsed')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        entry: _coconut_typevar_A_4  #92 (line in Coconut source)
        lastUsed: float  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entry, lastUsed,) = _coconut.data_field_getters(2)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entry', 'lastUsed'))  #92 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #96 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields_Stripe(_coconut.typing.Tuple['int', 'T.Tuple[Entry[_coconut_typevar_A_5], ...]', 'T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #96 (line in Coconut source)
        __match_args__ = ('available', 'cache', 'queue')  #96 (line in Coconut source)
        def __new__(cls,  #96 (line in Coconut source)
            available: 'int',  #97 (line in Coconut source)
            cache: 'T.Tuple[Entry[_coconut_typevar_A_5], ...]',  #98 (line in Coconut source)
            queue: 'T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]'):  #99 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def available(self) -> 'int':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def cache(self) -> 'T.Tuple[Entry[_coconut_typevar_A_5], ...]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def queue(self) -> 'T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields_Stripe(_coconut.NamedTuple("Stripe", [("available", 'int'), ("cache", 'T.Tuple[Entry[_coconut_typevar_A_5], ...]'), ("queue", 'T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class Stripe(_coconut_data_fields_Stripe[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #96 (line in Coconut source)
    """
    How many more resources can be taken, the ones there are (newest first),
    and, if none can be, the threads that are waiting for one, each of which
    will get a resource, or Nothing to say that it can make one.
    """  #105 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('available', 'cache', 'queue')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        available: int  #96 (line in Coconut source)
        cache: T.Tuple[Entry[_coconut_typevar_A_5], ...]  #96 (line in Coconut source)
        queue: T.Tuple[TMVar[Maybe[_coconut_typevar_A_5]], ...]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (available, cache, queue,) = _coconut.data_field_getters(3)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('available', 'cache', 'queue'))  #96 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #108 (line in Coconut source)
if TYPE_CHECKING:  #108 (line in Coconut source)
    class _coconut_data_fields_LocalPool(_coconut.typing.Tuple['int', 'TVar[Stripe[_coconut_typevar_A_6]]', 'PoolConfig[_coconut_typevar_A_6]', 'TVar[_coconut.typing.Optional[_threading.Timer]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #108 (line in Coconut source)
        __match_args__ = ('stripeId', 'stripeVar', 'localConfig', 'collector')  #108 (line in Coconut source)
        def __new__(cls,  #108 (line in Coconut source)
            stripeId: 'int',  #109 (line in Coconut source)
            stripeVar: 'TVar[Stripe[_coconut_typevar_A_6]]',  #110 (line in Coconut source)
            localConfig: 'PoolConfig[_coconut_typevar_A_6]',  #111 (line in Coconut source)
            collector: 'TVar[_coconut.typing.Optional[_threading.Timer]]'):  #112 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def stripeId(self) -> 'int':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def stripeVar(self) -> 'TVar[Stripe[_coconut_typevar_A_6]]':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def localConfig(self) -> 'PoolConfig[_coconut_typevar_A_6]':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def collector(self) -> 'TVar[_coconut.typing.Optional[_threading.Timer]]':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    class _coconut_data_fields_LocalPool(_coconut.NamedTuple("LocalPool", [("stripeId", 'int'), ("stripeVar", 'TVar[Stripe[_coconut_typevar_A_6]]'), ("localConfig", 'PoolConfig[_coconut_typevar_A_6]'), ("collector", 'TVar[_coconut.typing.Optional[_threading.Timer]]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #108 (line in Coconut source)
        __slots__ = ()  #108 (line in Coconut source)
class LocalPool(_coconut_data_fields_LocalPool[_coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_A_6]):  #108 (line in Coconut source)
    """
    data LocalPool a
    -- which part of a pool a resource came from, and the thread that will
    --  destroy what's in it, if there has been anything
    """  #118 (line in Coconut source)

    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('stripeId', 'stripeVar', 'localConfig', 'collector')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        stripeId: int  #108 (line in Coconut source)
        stripeVar: TVar[Stripe[_coconut_typevar_A_6]]  #108 (line in Coconut source)
        localConfig: PoolConfig[_coconut_typevar_A_6]  #108 (line in Coconut source)
        collector: TVar[_coconut.typing.Optional[_threading.Timer]]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stripeId, stripeVar, localConfig, collector,) = _coconut.data_field_getters(4)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

    def __repr__(self) -> str:  #120 (line in Coconut source)
        return f"<LocalPool {self.stripeId}>"  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stripeId', 'stripeVar', 'localConfig', 'collector'))  #120 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #123 (line in Coconut source)
if TYPE_CHECKING:  #123 (line in Coconut source)
    class _coconut_data_fields_Pool(_coconut.typing.Tuple['PoolConfig[_coconut_typevar_A_7]', '_coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #123 (line in Coconut source)
        __match_args__ = ('poolConfig', 'localPools')  #123 (line in Coconut source)
        def __new__(cls, poolConfig: 'PoolConfig[_coconut_typevar_A_7]', localPools: '_coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]'):  #123 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #123 (line in Coconut source)
        @_coconut.property  #123 (line in Coconut source)
        def poolConfig(self) -> 'PoolConfig[_coconut_typevar_A_7]':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
        @_coconut.property  #123 (line in Coconut source)
        def localPools(self) -> '_coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    class _coconut_data_fields_Pool(_coconut.NamedTuple("Pool", [("poolConfig", 'PoolConfig[_coconut_typevar_A_7]'), ("localPools", '_coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #123 (line in Coconut source)
        __slots__ = ()  #123 (line in Coconut source)
class Pool(_coconut_data_fields_Pool[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #123 (line in Coconut source)
    """
    data Pool a
    -- a set of resources, such as connections, that threads take turns with
    """  #127 (line in Coconut source)

    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('poolConfig', 'localPools')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        poolConfig: PoolConfig[_coconut_typevar_A_7]  #123 (line in Coconut source)
        localPools: _coconut.typing.Sequence[LocalPool[_coconut_typevar_A_7]]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (poolConfig, localPools,) = _coconut.data_field_getters(2)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

    def __repr__(self) -> str:  #129 (line in Coconut source)
        return f"<Pool {self.poolConfig.pcLabel}>"  #129 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('poolConfig', 'localPools'))  #129 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #133 (line in Coconut source)

@do  #132 (line in Coconut source)
@_coconut_lazy_annotated  #133 (line in Coconut source)
async def newPool(config: PoolConfig[_coconut_typevar_A_8]) -> IO[Pool[_coconut_typevar_A_8]]:  #133 (line in Coconut source)
    """
    newPool :: PoolConfig a -> IO (Pool a)
    -- a pool that's empty until something is taken from it. Resources that
    --  aren't used for a while are destroyed; destroyAllResources does it
    --  right away
    """  #139 (line in Coconut source)
    stripes = await maybe(getNumCapabilities, pure, config.poolNumStripes)  #140 (line in Coconut source)
    problem = _config_problem(config, stripes)  #141 (line in Coconut source)
    if problem:  #142 (line in Coconut source)
        return throwIO(ValueError(problem))  #143 (line in Coconut source)
    base, extra = divmod(config.poolMaxResources, stripes)  #144 (line in Coconut source)
    pools = await IO(lambda: [  #145 (line in Coconut source)
        LocalPool(  #146 (line in Coconut source)
            n + 1,  #147 (line in Coconut source)
            unIO(newTVarIO(Stripe(base + int(n < extra), (), ()))),  #148 (line in Coconut source)
            config,  #149 (line in Coconut source)
            unIO(newTVarIO(None)))  #150 (line in Coconut source)
        for n in range(stripes)])  #152 (line in Coconut source)
    return pure(Pool(config, pools))  #154 (line in Coconut source)



def _config_problem(config: PoolConfig[T.Any], stripes: int) -> _coconut.typing.Optional[str]:  #157 (line in Coconut source)
    return next((  #157 (line in Coconut source)
        problem for problem, wrong in (  #158 (line in Coconut source)
            # (which NaN isn't either)
            ("poolCacheTTL must be at least 0.5", not config.poolCacheTTL >= 0.5),  #160 (line in Coconut source)
            ("poolMaxResources must be at least 1", config.poolMaxResources < 1),  #161 (line in Coconut source)
            ("numStripes must be at least 1", stripes < 1), (  #162 (line in Coconut source)
                "poolMaxResources must not be smaller than numStripes",  #164 (line in Coconut source)
                config.poolMaxResources < stripes)  #165 (line in Coconut source)
        ) if wrong)  #167 (line in Coconut source)
        , None)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_config_problem)  #157 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def createPool(  #171 (line in Coconut source)
    create: IO[_coconut_typevar_A_9],  #172 (line in Coconut source)
    free: _coconut.typing.Callable[[_coconut_typevar_A_9], IO[T.Any]],  #173 (line in Coconut source)
    stripes: int,  #174 (line in Coconut source)
    ttl: float,  #175 (line in Coconut source)
    max_resources: int  #176 (line in Coconut source)
    ) -> IO[Pool[_coconut_typevar_A_9]]:  #177 (line in Coconut source)
    """
    createPool :: IO a -> (a -> IO ()) -> Int -> NominalDiffTime -> Int -> IO (Pool a)
    -- the older way to make one, where max_resources is for each stripe
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(newPool)(PoolConfig(create, free, float(ttl), stripes * max_resources, Just(stripes)))  #182 (line in Coconut source)


# Taking resources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createPool)  #171 (line in Coconut source)


class _coconut_union_Acquisition(_coconut.union_base):  #188 (line in Coconut source)
    """
    data Acquisition = Immediate | Delayed
    -- whether a thread had to wait for a resource
    """  #192 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    if TYPE_CHECKING:  #188 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Immediate], _coconut.typing.Type[Delayed]], ...]]'  #188 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Acquisition]]'  #188 (line in Coconut source)
    else:  #188 (line in Coconut source)
        _coconut_union_variants = ('Immediate', 'Delayed')  #188 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Acquisition = _coconut.class_named(_coconut_py_str('Acquisition'))(_coconut_union_Acquisition)  #188 (line in Coconut source)
class Immediate(_coconut_union_Acquisition, _coconut.collections.namedtuple("Immediate", ()), _coconut.union_variant):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ()  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

class Delayed(_coconut_union_Acquisition, _coconut.collections.namedtuple("Delayed", ()), _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ()  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)



if TYPE_CHECKING:  #188 (line in Coconut source)
    Acquisition: _coconut.typing.TypeAlias = Immediate | Delayed  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    _coconut_union_Acquisition.__union_variants__ = (Immediate, Delayed)  #188 (line in Coconut source)
    _coconut_union_Acquisition.__union__ = _coconut_union_Acquisition  #188 (line in Coconut source)
    Acquisition = _coconut_union_Acquisition  #188 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #197 (line in Coconut source)
if TYPE_CHECKING:  #197 (line in Coconut source)
    class _coconut_data_fields_Resource(_coconut.typing.Tuple['_coconut_typevar_A_10', 'str', 'int', 'int', 'Acquisition', 'float', 'Maybe[float]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_10]):  #197 (line in Coconut source)
        __match_args__ = ('resource', 'poolLabel', 'stripeNumber', 'availableResources', 'acquisition', 'acquisitionTime', 'creationTime')  #197 (line in Coconut source)
        def __new__(cls,  #197 (line in Coconut source)
            resource: '_coconut_typevar_A_10',  #198 (line in Coconut source)
            poolLabel: 'str',  #199 (line in Coconut source)
            stripeNumber: 'int',  #200 (line in Coconut source)
            availableResources: 'int',  #201 (line in Coconut source)
            acquisition: 'Acquisition',  #202 (line in Coconut source)
            acquisitionTime: 'float',  #203 (line in Coconut source)
            creationTime: 'Maybe[float]'):  #204 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #197 (line in Coconut source)
        @_coconut.property  #197 (line in Coconut source)
        def resource(self) -> '_coconut_typevar_A_10':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
        @_coconut.property  #197 (line in Coconut source)
        def poolLabel(self) -> 'str':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
        @_coconut.property  #197 (line in Coconut source)
        def stripeNumber(self) -> 'int':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
        @_coconut.property  #197 (line in Coconut source)
        def availableResources(self) -> 'int':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
        @_coconut.property  #197 (line in Coconut source)
        def acquisition(self) -> 'Acquisition':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
        @_coconut.property  #197 (line in Coconut source)
        def acquisitionTime(self) -> 'float':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
        @_coconut.property  #197 (line in Coconut source)
        def creationTime(self) -> 'Maybe[float]':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    class _coconut_data_fields_Resource(_coconut.NamedTuple("Resource", [("resource", '_coconut_typevar_A_10'), ("poolLabel", 'str'), ("stripeNumber", 'int'), ("availableResources", 'int'), ("acquisition", 'Acquisition'), ("acquisitionTime", 'float'), ("creationTime", 'Maybe[float]')]), _coconut.typing.Generic[_coconut_typevar_A_10]):  #197 (line in Coconut source)
        __slots__ = ()  #197 (line in Coconut source)
class Resource(_coconut_data_fields_Resource[_coconut_typevar_A_10], _coconut.typing.Generic[_coconut_typevar_A_10]):  #197 (line in Coconut source)
    """
    data Resource a
    -- a resource that was taken from a pool, and how many more its stripe has
    --  left, how many seconds were spent waiting for it, and how many creating
    --  it, if it's new
    """  #211 (line in Coconut source)


    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ('resource', 'poolLabel', 'stripeNumber', 'availableResources', 'acquisition', 'acquisitionTime', 'creationTime')  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        resource: _coconut_typevar_A_10  #197 (line in Coconut source)
        poolLabel: str  #197 (line in Coconut source)
        stripeNumber: int  #197 (line in Coconut source)
        availableResources: int  #197 (line in Coconut source)
        acquisition: Acquisition  #197 (line in Coconut source)
        acquisitionTime: float  #197 (line in Coconut source)
        creationTime: Maybe[float]  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #197 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resource, poolLabel, stripeNumber, availableResources, acquisition, acquisitionTime, creationTime,) = _coconut.data_field_getters(7)  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resource', 'poolLabel', 'stripeNumber', 'availableResources', 'acquisition', 'acquisitionTime', 'creationTime'))  #197 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #214 (line in Coconut source)
if TYPE_CHECKING:  #214 (line in Coconut source)
    _Taken = _coconut.TypeAliasType("_Taken", '(_coconut.typing.Tuple[Resource[_coconut_typevar_A_11], LocalPool[_coconut_typevar_A_11]])', type_params=(_coconut_typevar_A_11,))  # type: _coconut.typing.TypeAlias  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    _Taken = _coconut_type_alias('_Taken', '(_coconut.typing.Tuple[Resource[_coconut_typevar_A_11], LocalPool[_coconut_typevar_A_11]])', _coconut.globals(), None, None, (_coconut_typevar_A_11,))  #214 (line in Coconut source)


_now: IO[float] = IO(_time.monotonic)  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #219 (line in Coconut source)

def _local_pool(pool: Pool[_coconut_typevar_A_12]) -> LocalPool[_coconut_typevar_A_12]:  #219 (line in Coconut source)
    """The part of a pool that this thread takes from."""  #220 (line in Coconut source)
    return pool.localPools[_threading.get_native_id() % len(pool.localPools)]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_pool)  #219 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #225 (line in Coconut source)

@do  #224 (line in Coconut source)
@_coconut_lazy_annotated  #225 (line in Coconut source)
async def takeFrom(pool: Pool[_coconut_typevar_A_13], wait: bool) -> IO[Maybe[_Taken[_coconut_typevar_A_13]]]:  #225 (line in Coconut source)
    """A resource, waiting for one if there isn't any and wait is true. This has to be masked."""  #226 (line in Coconut source)
    start = await _now  #227 (line in Coconut source)
    local = await IO(lambda: _local_pool(pool))  #228 (line in Coconut source)
    return join(atomically(_reserve(local, wait, start)))  #229 (line in Coconut source)



_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #233 (line in Coconut source)

@do  #232 (line in Coconut source)
@_coconut_lazy_annotated  #233 (line in Coconut source)
async def _reserve(  #233 (line in Coconut source)
    local: LocalPool[_coconut_typevar_A_14],  #234 (line in Coconut source)
    wait: bool,  #235 (line in Coconut source)
    start: float  #236 (line in Coconut source)
    ) -> STM[IO[Maybe[_Taken[_coconut_typevar_A_14]]]]:  #237 (line in Coconut source)
    """Set aside a resource, resulting in how to get it."""  #238 (line in Coconut source)
    _coconut_case_match_to_0 = await readTVar(local.stripeVar)  #239 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Stripe)  #240 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #240 (line in Coconut source)
            _coconut_match_set_name_cache = _coconut.unmatched  #240 (line in Coconut source)
            _coconut_match_set_name_queue = _coconut.unmatched  #240 (line in Coconut source)
            cache = _coconut.unmatched  #240 (line in Coconut source)
            queue = _coconut.unmatched  #240 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Stripe)):  #240 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Stripe and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, Stripe, 'Stripe', 3)  #240 (line in Coconut source)
            if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == 0):  #240 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_0[1]  #240 (line in Coconut source)
                _coconut_match_set_name_queue = _coconut_match_temp_0[2]  #240 (line in Coconut source)
                _coconut_case_match_check_0 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_0:  #240 (line in Coconut source)
            cache = _coconut_match_set_name_cache  #240 (line in Coconut source)
            queue = _coconut_match_set_name_queue  #240 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #240 (line in Coconut source)
        if not wait:  #241 (line in Coconut source)
            return pure(IO(lambda: nothing))  #242 (line in Coconut source)
        waiting: TMVar[Maybe[_coconut_typevar_A_14]] = await newEmptyTMVar  #243 (line in Coconut source)
        await writeTVar(local.stripeVar, Stripe(0, cache, (*queue, waiting)))  #244 (line in Coconut source)
        return pure(  #245 (line in Coconut source)
            (bind)(_wait_for(local, waiting), _coconut_partial(_taken, local, start, 0, Delayed())))  #246 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #248 (line in Coconut source)
                _coconut_match_set_name_available = _coconut.unmatched  #248 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut.unmatched  #248 (line in Coconut source)
                _coconut_match_set_name_queue = _coconut.unmatched  #248 (line in Coconut source)
                available = _coconut.unmatched  #248 (line in Coconut source)
                cache = _coconut.unmatched  #248 (line in Coconut source)
                queue = _coconut.unmatched  #248 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Stripe)):  #248 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Stripe and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, Stripe, 'Stripe', 3)  #248 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #248 (line in Coconut source)
                    _coconut_match_set_name_available = _coconut_match_temp_1[0]  #248 (line in Coconut source)
                    _coconut_match_set_name_cache = _coconut_match_temp_1[1]  #248 (line in Coconut source)
                    _coconut_match_set_name_queue = _coconut_match_temp_1[2]  #248 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #248 (line in Coconut source)
            if _coconut_case_match_check_0:  #248 (line in Coconut source)
                available = _coconut_match_set_name_available  #248 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #248 (line in Coconut source)
                queue = _coconut_match_set_name_queue  #248 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #248 (line in Coconut source)
            await writeTVar(local.stripeVar, Stripe(available - 1, cache[1:], queue))  #249 (line in Coconut source)
            cached = Just(cache[0].entry) if cache else nothing  #250 (line in Coconut source)
            return pure(_taken(local, start, available - 1, Immediate(), cached))  #251 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #239 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Stripe):  #239 (line in Coconut source)
                _coconut.match_already_handled()  #239 (line in Coconut source)
            else:  #239 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #239 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #239 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #255 (line in Coconut source)

@do  #254 (line in Coconut source)
@_coconut_lazy_annotated  #255 (line in Coconut source)
async def _taken(  #255 (line in Coconut source)
    local: LocalPool[_coconut_typevar_A_15],  #256 (line in Coconut source)
    start: float,  #257 (line in Coconut source)
    available: int,  #258 (line in Coconut source)
    acquisition: Acquisition,  #259 (line in Coconut source)
    cached: Maybe[_coconut_typevar_A_15]  #260 (line in Coconut source)
    ) -> IO[Maybe[_Taken[_coconut_typevar_A_15]]]:  #261 (line in Coconut source)
    """What was taken, creating it if there wasn't one to reuse."""  #262 (line in Coconut source)
    config = local.localConfig  #263 (line in Coconut source)
    acquired = await _now  #264 (line in Coconut source)
    resource = await maybe(  #265 (line in Coconut source)
        (onException)(config.createResource, _release(local, nothing)), pure, cached)  #266 (line in Coconut source)
    created = await _now  #268 (line in Coconut source)
    return pure(Just((  #269 (line in Coconut source)
        Resource(  #270 (line in Coconut source)
            resource,  #271 (line in Coconut source)
            config.pcLabel,  #272 (line in Coconut source)
            local.stripeId,  #273 (line in Coconut source)
            available,  #274 (line in Coconut source)
            acquisition,  #275 (line in Coconut source)
            acquired - start,  #276 (line in Coconut source)
            Just(created - acquired) if cached == nothing else nothing),  #277 (line in Coconut source)
        local)))  #279 (line in Coconut source)



_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def _wait_for(local: LocalPool[_coconut_typevar_A_16], waiting: TMVar[Maybe[_coconut_typevar_A_16]]) -> IO[Maybe[_coconut_typevar_A_16]]:  #283 (line in Coconut source)
    return _coconut_tail_call_of((onException))(atomically(takeTMVar(waiting)), _stop_waiting(local, waiting))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for)  #283 (line in Coconut source)


@do  #287 (line in Coconut source)
@_coconut_lazy_annotated  #288 (line in Coconut source)
async def _stop_waiting(  #288 (line in Coconut source)
    local: LocalPool[T.Any],  #289 (line in Coconut source)
    waiting: TMVar[Maybe[T.Any]]  #290 (line in Coconut source)
    ) -> IO[Unit]:  #291 (line in Coconut source)
    _coconut_case_match_to_1 = await atomically(_abandon(waiting))  #292 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #293 (line in Coconut source)
    if TYPE_CHECKING:  #293 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #293 (line in Coconut source)
        _coconut_match_set_name_received = _coconut.unmatched  #293 (line in Coconut source)
        received = _coconut.unmatched  #293 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #293 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #293 (line in Coconut source)
            _coconut_match_set_name_received = _coconut_match_temp_2[0]  #293 (line in Coconut source)
            _coconut_case_match_check_1 = True  #293 (line in Coconut source)
    if _coconut_case_match_check_1:  #293 (line in Coconut source)
        received = _coconut_match_set_name_received  #293 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #293 (line in Coconut source)
        # it was just given one, which someone else can have
        return _release(local, received)  #295 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #296 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #296 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #296 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #296 (line in Coconut source)
                _coconut_case_match_check_1 = True  #296 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #296 (line in Coconut source)
            return pure(())  #297 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #292 (line in Coconut source)
        if TYPE_CHECKING:  #292 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #292 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #292 (line in Coconut source)
                _coconut.match_already_handled()  #292 (line in Coconut source)
            else:  #292 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #292 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #292 (line in Coconut source)


@do  #300 (line in Coconut source)
@_coconut_lazy_annotated  #301 (line in Coconut source)
async def _abandon(waiting: TMVar[Maybe[T.Any]]) -> STM[Maybe[Maybe[T.Any]]]:  #301 (line in Coconut source)
    received = await tryTakeTMVar(waiting)  #302 (line in Coconut source)
    # (a full one is skipped)
    await putTMVar(waiting, nothing)  #304 (line in Coconut source)
    return pure(received)  #305 (line in Coconut source)


# Giving them back:



if TYPE_CHECKING:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def _signal(stripe: Stripe[T.Any], returned: Maybe[T.Any], now: float) -> STM[Stripe[T.Any]]:  #311 (line in Coconut source)
        """A stripe, after giving a resource (or, for Nothing, the right to create one) to the next in line."""  #311 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        if _coconut.isinstance(stripe, Stripe) and _coconut.isinstance(stripe.queue, _coconut.abc.Sequence) and not _coconut.isinstance(stripe.queue, (_coconut.str, _coconut.bytes)) and _coconut.len(stripe.queue) >= 1 and _coconut.bool():  #314 (line in Coconut source)
            _coconut_case_available_0 = stripe.available  #314 (line in Coconut source)
            _coconut_case_cache_0 = stripe.cache  #314 (line in Coconut source)
            waiting = stripe.queue[0]  # pyright: ignore[reportGeneralTypeIssues]  #314 (line in Coconut source)
            rest = _coconut.tuple(stripe.queue)[1:]  #314 (line in Coconut source)
            after = Stripe(_coconut_case_available_0, _coconut_case_cache_0, rest)  #315 (line in Coconut source)
            return (bind)(tryPutTMVar(waiting, returned),  #316 (line in Coconut source)
                (lambda still_waiting: pure(after) if still_waiting else _signal(  #317 (line in Coconut source)
                    after, returned, now)))  #318 (line in Coconut source)
        _coconut_case_item_0 = stripe  #321 (line in Coconut source)
        _coconut_case_item_1 = returned  #321 (line in Coconut source)
        if _coconut.bool():  #321 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Stripe)  #321 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #321 (line in Coconut source)
            _coconut_case_available_1 = _coconut_case_item_0.available  #321 (line in Coconut source)
            _coconut_case_cache_1 = _coconut_case_item_0.cache  #321 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #321 (line in Coconut source)
            return pure(  #321 (line in Coconut source)
                Stripe(_coconut_case_available_1 + 1, (Entry(x, now), *_coconut_case_cache_1), ()))  #322 (line in Coconut source)
        if _coconut.isinstance(stripe, Stripe):  #324 (line in Coconut source)
            _coconut_case_available_2 = stripe.available  #324 (line in Coconut source)
            _coconut_case_cache_2 = stripe.cache  #324 (line in Coconut source)
            return pure(Stripe(_coconut_case_available_2 + 1, _coconut_case_cache_2, ()))  #324 (line in Coconut source)


        raise _coconut.NotImplementedError  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('1 stripe, returned, now', {"stripe": 'Stripe[T.Any]', "returned": 'Maybe[T.Any]', "now": 'float', "return": 'STM[Stripe[T.Any]]'})  #311 (line in Coconut source)
    def _signal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        """A stripe, after giving a resource (or, for Nothing, the right to create one) to the next in line."""  #311 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
        if not _coconut_match_check_0:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("returned" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("returned")  #314 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Stripe):  #314 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Stripe and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, Stripe, 'Stripe', 3)  #314 (line in Coconut source)
                    _coconut_match_set_name_returned = _coconut_match_temp_5  #314 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_6  #314 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_7[0]  #314 (line in Coconut source)
                        _coconut_match_set_name_cache = _coconut_match_temp_7[1]  #314 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[2]  #314 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) >= 1):  #314 (line in Coconut source)
                            _coconut_match_set_name_waiting = _coconut_match_temp_8[0]  #314 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.tuple(_coconut_match_temp_8)[1:]  #314 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_9  #314 (line in Coconut source)
                            if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                _coconut_match_check_0 = True  #314 (line in Coconut source)
            if _coconut_match_check_0:  #314 (line in Coconut source)
                available = _coconut_match_set_name_available  #314 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #314 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #314 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #314 (line in Coconut source)
                returned = _coconut_match_set_name_returned  #314 (line in Coconut source)
                now = _coconut_match_set_name_now  #314 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #314 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Stripe(available, cache, (waiting,) + rest), returned, now)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #314 (line in Coconut source)

                after = Stripe(available, cache, rest)  #315 (line in Coconut source)
                return _coconut_tail_call_of((bind))(tryPutTMVar(waiting, returned),  #316 (line in Coconut source)
                    (lambda still_waiting: pure(after) if still_waiting else _signal(  #317 (line in Coconut source)
                        after, returned, now)))  #318 (line in Coconut source)

        if not _coconut_match_check_0:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #321 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #321 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #321 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Stripe)) and (_coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #321 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Stripe and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, Stripe, 'Stripe', 3)  #321 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_12  #321 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #321 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_13[0]  #321 (line in Coconut source)
                        _coconut_match_set_name_cache = _coconut_match_temp_13[1]  #321 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_0 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #321 (line in Coconut source)
                        _coconut_match_check_0 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Just, 'Just', 1, ())  #321 (line in Coconut source)
            if _coconut_match_check_0:  #321 (line in Coconut source)
                available = _coconut_match_set_name_available  #321 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #321 (line in Coconut source)
                x = _coconut_match_set_name_x  #321 (line in Coconut source)
                now = _coconut_match_set_name_now  #321 (line in Coconut source)

                return _coconut_tail_call_of(pure)(  #321 (line in Coconut source)
                    Stripe(available + 1, (Entry(x, now), *cache), ()))  #322 (line in Coconut source)

        if not _coconut_match_check_0:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 3:  #324 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Stripe):  #324 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Stripe and _coconut.len(_coconut_match_temp_15) == 3 else _coconut_match_data_fields(_coconut_match_temp_15, Stripe, 'Stripe', 3)  #324 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_16[0]  #324 (line in Coconut source)
                        _coconut_match_set_name_cache = _coconut_match_temp_16[1]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_0 = True  #324 (line in Coconut source)
            if _coconut_match_check_0:  #324 (line in Coconut source)
                available = _coconut_match_set_name_available  #324 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #324 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Stripe(available + 1, cache, ()))  #324 (line in Coconut source)



        if not _coconut_match_check_0:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signal', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #311 (line in Coconut source)




@do  #327 (line in Coconut source)
@_coconut_lazy_annotated  #328 (line in Coconut source)
async def _release(local: LocalPool[T.Any], returned: Maybe[T.Any]) -> IO[T.Any]:  #328 (line in Coconut source)
    now = await _now  #329 (line in Coconut source)
    return mask_((bind)(atomically(_give_back(local, returned, now)), _started))  #330 (line in Coconut source)



@do  #333 (line in Coconut source)
@_coconut_lazy_annotated  #334 (line in Coconut source)
async def _give_back(  #334 (line in Coconut source)
    local: LocalPool[T.Any],  #335 (line in Coconut source)
    returned: Maybe[T.Any],  #336 (line in Coconut source)
    now: float  #337 (line in Coconut source)
    ) -> STM[_coconut.typing.Optional[_threading.Timer]]:  #338 (line in Coconut source)
    """Give back a resource, and maybe a thread to start, that will collect it."""  #339 (line in Coconut source)
    after = await _signal(await readTVar(local.stripeVar), returned, now)  #340 (line in Coconut source)
    await writeTVar(local.stripeVar, after)  #341 (line in Coconut source)
    collector = await readTVar(local.collector)  #342 (line in Coconut source)
    return (  #343 (line in Coconut source)
        pure(None) if collector is not None else _next_collector(local, after.cache, now))  #344 (line in Coconut source)



_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def putResource(local: LocalPool[_coconut_typevar_A_17], x: _coconut_typevar_A_17) -> IO[T.Any]:  #348 (line in Coconut source)
    """
    putResource :: LocalPool a -> a -> IO ()
    -- returns a resource to where it was taken from
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(_release)(local, Just(x))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putResource)  #348 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #356 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def destroyResource(pool: Pool[_coconut_typevar_A_18], local: LocalPool[_coconut_typevar_A_18], x: _coconut_typevar_A_18) -> IO[Unit]:  #356 (line in Coconut source)
    """
    destroyResource :: Pool a -> LocalPool a -> a -> IO ()
    -- destroys a resource that was taken, making room for another
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(_release(local, nothing), (lambda _: pool.poolConfig.freeResource(x))))  #361 (line in Coconut source)


# Destroying the ones that aren't used:


# Haskell has a thread for each stripe, but one that's always waiting would
# keep deadlocks from being noticed, so here there's only one while there may
# be something to destroy


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyResource)  #356 (line in Coconut source)


@do  #372 (line in Coconut source)
@_coconut_lazy_annotated  #373 (line in Coconut source)
async def _next_collector(  #373 (line in Coconut source)
    local: LocalPool[T.Any],  #374 (line in Coconut source)
    cache: T.Tuple[Entry[T.Any], ...],  #375 (line in Coconut source)
    now: float  #376 (line in Coconut source)
    ) -> STM[_coconut.typing.Optional[_threading.Timer]]:  #377 (line in Coconut source)
    """A thread that will destroy the oldest of a stripe's resources once it's too old, if it has any."""  #378 (line in Coconut source)
    seconds = cache[-1].lastUsed + local.localConfig.poolCacheTTL - now if cache else 0  #379 (line in Coconut source)
    timer = _collector(local, seconds) if cache else None  #380 (line in Coconut source)
    await writeTVar(local.collector, timer)  #381 (line in Coconut source)
    return pure(timer)  #382 (line in Coconut source)



def _collector(local: LocalPool[T.Any], seconds: float) -> _threading.Timer:  #385 (line in Coconut source)
    timer = _threading.Timer(max(seconds, 0), _coconut_partial(_collect, local))  #386 (line in Coconut source)
    timer.name = f"resource-pool: collector #{local.stripeId} ({local.localConfig.pcLabel})"  # NOQA (configuring the timer thread)  #387 (line in Coconut source)
    timer.daemon = True  # NOQA (configuring the timer thread)  #388 (line in Coconut source)
    return timer  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collector)  #385 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _started(timer: _coconut.typing.Optional[_threading.Timer]) -> IO[None]:  #392 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #392 (line in Coconut source)
        lambda: timer.start() if timer is not None else None)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #392 (line in Coconut source)


def _collect(local: LocalPool[T.Any]) -> None:  #397 (line in Coconut source)
    ttl = local.localConfig.poolCacheTTL  #398 (line in Coconut source)
    try:  #399 (line in Coconut source)
        unIO(cleanStripe(lambda old: _time.monotonic() - old.lastUsed >= ttl, local))  #400 (line in Coconut source)
    finally:  #401 (line in Coconut source)
        unIO(  #402 (line in Coconut source)
            (bind)(  #406 (line in Coconut source)
            atomically(  #403 (line in Coconut source)
                _collect_again(local, _threading.current_thread(), _time.monotonic())),  #404 (line in Coconut source)
            _started))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #397 (line in Coconut source)


@do  #410 (line in Coconut source)
@_coconut_lazy_annotated  #411 (line in Coconut source)
async def _collect_again(  #411 (line in Coconut source)
    local: LocalPool[T.Any],  #412 (line in Coconut source)
    me: _threading.Thread,  #413 (line in Coconut source)
    now: float  #414 (line in Coconut source)
    ) -> STM[_coconut.typing.Optional[_threading.Timer]]:  #415 (line in Coconut source)
    # (after destroyAllResources, there may be another by now)
    if await readTVar(local.collector) is not me:  #417 (line in Coconut source)
        return pure(None)  #418 (line in Coconut source)
    stripe = await readTVar(local.stripeVar)  #419 (line in Coconut source)
    return _next_collector(local, stripe.cache, now)  #420 (line in Coconut source)



@do  #423 (line in Coconut source)
@_coconut_lazy_annotated  #424 (line in Coconut source)
async def _dismissed(local: LocalPool[T.Any]) -> STM[_coconut.typing.Optional[_threading.Timer]]:  #424 (line in Coconut source)
    """The thread that would have collected a stripe's resources, which it won't have again."""  #425 (line in Coconut source)
    collector = await readTVar(local.collector)  #426 (line in Coconut source)
    await writeTVar(local.collector, None)  #427 (line in Coconut source)
    return pure(collector)  #428 (line in Coconut source)



@do  #431 (line in Coconut source)
@_coconut_lazy_annotated  #432 (line in Coconut source)
async def cleanStripe(  #432 (line in Coconut source)
    is_stale: _coconut.typing.Callable[[Entry[T.Any]], bool],  #433 (line in Coconut source)
    local: LocalPool[T.Any]  #434 (line in Coconut source)
    ) -> IO[Unit]:  #435 (line in Coconut source)
    """Destroy the resources in a stripe that is_stale is true of."""  #436 (line in Coconut source)
    return mask_(  #437 (line in Coconut source)
        (bind)(  #439 (line in Coconut source)
        atomically(_take_stale(is_stale, local.stripeVar)),  #438 (line in Coconut source)
        _coconut_partial(_free_all, local.localConfig.freeResource)))  #439 (line in Coconut source)



_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #444 (line in Coconut source)

@do  #443 (line in Coconut source)
@_coconut_lazy_annotated  #444 (line in Coconut source)
async def _take_stale(is_stale: _coconut.typing.Callable[[Entry[_coconut_typevar_A_19]], bool], var: TVar[Stripe[_coconut_typevar_A_19]]) -> STM[_coconut.typing.Sequence[_coconut_typevar_A_19]]:  #444 (line in Coconut source)
    stripe = await readTVar(var)  #445 (line in Coconut source)
    await writeTVar(  #446 (line in Coconut source)
        var,  #447 (line in Coconut source)
        Stripe(  #448 (line in Coconut source)
            stripe.available,  #449 (line in Coconut source)
            tuple(filter(_coconut_base_compose(is_stale, ((_coconut.operator.not_), 0, False)), stripe.cache)),  #450 (line in Coconut source)
            stripe.queue))  #451 (line in Coconut source)
    return pure([old.entry for old in stripe.cache if is_stale(old)])  #454 (line in Coconut source)



_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #458 (line in Coconut source)
# every one is freed, even if freeing another fails; only an
@do  #457 (line in Coconut source)
@_coconut_lazy_annotated  #458 (line in Coconut source)
async def _free_all(free: _coconut.typing.Callable[[_coconut_typevar_A_20], IO[T.Any]], stale: _coconut.typing.Sequence[_coconut_typevar_A_20]) -> IO[Unit]:  #458 (line in Coconut source)

    # asynchronous exception is thrown
    results = await mapM(lambda x: try_(free(x), BaseException), stale)  #461 (line in Coconut source)
    interrupted = [exc for exc in lefts(results) if (isinstance)(exc, SomeAsyncException)]  #462 (line in Coconut source)
    return throwIO(interrupted[0]) if interrupted else pure(())  #463 (line in Coconut source)



@_coconut_tco  #466 (line in Coconut source)
def destroyAllResources(pool: Pool[T.Any]) -> IO[Unit]:  #466 (line in Coconut source)
    """
    destroyAllResources :: Pool a -> IO ()
    -- destroys the resources that aren't being used, such as when you're done
    --  with the pool, or they're all broken
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_destroy_all, pool.localPools)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyAllResources)  #466 (line in Coconut source)


@do  #475 (line in Coconut source)
@_coconut_lazy_annotated  #476 (line in Coconut source)
async def _destroy_all(local: LocalPool[T.Any]) -> IO[Unit]:  #476 (line in Coconut source)
    collector = await atomically(_dismissed(local))  #477 (line in Coconut source)
    if collector is not None:  #478 (line in Coconut source)
        await IO(collector.cancel)  #479 (line in Coconut source)
    return cleanStripe(const(True), local)  #480 (line in Coconut source)



__all__ = [  #483 (line in Coconut source)
    "newPool",  #484 (line in Coconut source)
    "takeFrom",  #485 (line in Coconut source)
    "cleanStripe",  #486 (line in Coconut source)
    "PoolConfig",  #487 (line in Coconut source)
    "defaultPoolConfig",  #488 (line in Coconut source)
    "setNumStripes",  #489 (line in Coconut source)
    "setPoolLabel",  #490 (line in Coconut source)
    "Entry",  #491 (line in Coconut source)
    "Stripe",  #492 (line in Coconut source)
    "LocalPool",  #493 (line in Coconut source)
    "Pool",  #494 (line in Coconut source)
    "createPool",  #495 (line in Coconut source)
    "Acquisition",  #496 (line in Coconut source)
    "Resource",  #497 (line in Coconut source)
    "putResource",  #498 (line in Coconut source)
    "destroyResource",  #499 (line in Coconut source)
    "destroyAllResources",  #500 (line in Coconut source)
    "Immediate",  #501 (line in Coconut source)
    "Delayed"]  #502 (line in Coconut source)
