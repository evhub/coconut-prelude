#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7640efeb

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Network/Wai/RateLimit/Backend.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.RateLimit.Backend (the wai-rate-limit package): where to keep how
often something was used.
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



import time as _time  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #13 (line in Coconut source)
from prelude.Control.Monad import mapM_  #16 (line in Coconut source)
from prelude.Control.Monad import when  #16 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #17 (line in Coconut source)
from prelude.ListT import toList  #18 (line in Coconut source)
import prelude.StmContainers.Map as Map  #19 (line in Coconut source)


class BackendError(Exception):  #22 (line in Coconut source)
    """
    data BackendError
    -- something went wrong in a backend. The exception that did is its cause
    """  #26 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_Backend(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_K_0], IO[int]]', '_coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[int]]', '_coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0]):  #29 (line in Coconut source)
        __match_args__ = ('backendGetUsage', 'backendIncAndGetUsage', 'backendExpireIn')  #29 (line in Coconut source)
        def __new__(cls,  #29 (line in Coconut source)
            backendGetUsage: '_coconut.typing.Callable[[_coconut_typevar_K_0], IO[int]]',  #30 (line in Coconut source)
            backendIncAndGetUsage: '_coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[int]]',  #31 (line in Coconut source)
            backendExpireIn: '_coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[Unit]]'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def backendGetUsage(self) -> '_coconut.typing.Callable[[_coconut_typevar_K_0], IO[int]]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def backendIncAndGetUsage(self) -> '_coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[int]]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def backendExpireIn(self) -> '_coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[Unit]]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_Backend(_coconut.NamedTuple("Backend", [("backendGetUsage", '_coconut.typing.Callable[[_coconut_typevar_K_0], IO[int]]'), ("backendIncAndGetUsage", '_coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[int]]'), ("backendExpireIn", '_coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_K_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class Backend(_coconut_data_fields_Backend[_coconut_typevar_K_0], _coconut.typing.Generic[_coconut_typevar_K_0]):  #29 (line in Coconut source)
    """
    data Backend key = MkBackend {
        backendGetUsage :: key -> IO Integer,
        backendIncAndGetUsage :: key -> Integer -> IO Integer,
        backendExpireIn :: key -> Integer -> IO ()
    }
    -- how much a key was used, how to add to that, and how to forget it in so
    --  many seconds
    """  #42 (line in Coconut source)


    # In memory:


    #: a key's usage, and when that's forgotten
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('backendGetUsage', 'backendIncAndGetUsage', 'backendExpireIn')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        backendGetUsage: _coconut.typing.Callable[[_coconut_typevar_K_0], IO[int]]  #29 (line in Coconut source)
        backendIncAndGetUsage: _coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[int]]  #29 (line in Coconut source)
        backendExpireIn: _coconut.typing.Callable[[_coconut_typevar_K_0, int], IO[Unit]]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (backendGetUsage, backendIncAndGetUsage, backendExpireIn,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('backendGetUsage', 'backendIncAndGetUsage', 'backendExpireIn'))  #29 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    _Usage = _coconut.TypeAliasType("_Usage", '(_coconut.typing.Tuple[int, float])')  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _Usage = _coconut_type_alias('_Usage', '(_coconut.typing.Tuple[int, float])', _coconut.globals())  #49 (line in Coconut source)



def _current(usage: Maybe[_Usage], now: float) -> _Usage:  #52 (line in Coconut source)
    used, expires = fromMaybe((0, float("inf")), usage)  #53 (line in Coconut source)
    return (used, expires) if now < expires else (0, float("inf"))  #54 (line in Coconut source)


#: how many times usage is added before looking for what's expired
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_current)  #52 (line in Coconut source)


_ENOUGH = 1024  #58 (line in Coconut source)


@do  #61 (line in Coconut source)
@_coconut_lazy_annotated  #62 (line in Coconut source)
async def memoryBackendWith(clock: IO[float]) -> IO[Backend[T.Any]]:  #62 (line in Coconut source)
    """
    memoryBackendWith :: Ord key => IO Double -> IO (Backend key)
    -- with a clock of your own, in seconds, such as one for tests
    """  #66 (line in Coconut source)
    usages = await Map.newIO()  #67 (line in Coconut source)
    # how many times are left until what's expired is taken out
    left = await newTVarIO(_ENOUGH)  #69 (line in Coconut source)

    @do  #71 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"float": lambda: not TYPE_CHECKING and float, "STM": lambda: not TYPE_CHECKING and STM, "Unit": lambda: not TYPE_CHECKING and Unit})  #72 (line in Coconut source)
    async def clean(now: float) -> STM[Unit]:  #72 (line in Coconut source)
        every = await toList(Map.listT(usages))  #73 (line in Coconut source)
        expired = [key for key, (_, expires) in every if expires <= now]  #74 (line in Coconut source)
        await mapM_(lambda key: Map.delete(key, usages), expired)  #75 (line in Coconut source)
        return writeTVar(left, max(_ENOUGH, len(every) - len(expired)))  #76 (line in Coconut source)


    @do  #78 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO})  #79 (line in Coconut source)
    async def add(key: T.Any, by: int) -> IO[int]:  #79 (line in Coconut source)
        now = await clock  #80 (line in Coconut source)

        @do  #82 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"STM": lambda: not TYPE_CHECKING and STM, "int": lambda: not TYPE_CHECKING and int})  #83 (line in Coconut source)
        async def added() -> STM[int]:  #83 (line in Coconut source)
            used, expires = _current(await Map.lookup(key, usages), now)  #84 (line in Coconut source)
            await Map.insert((used + by, expires), key, usages)  #85 (line in Coconut source)
            await modifyTVar(left, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))  #86 (line in Coconut source)
            await when(await readTVar(left) <= 0, clean(now))  #87 (line in Coconut source)
            return pure(used + by)  #88 (line in Coconut source)


        return atomically(added())  #90 (line in Coconut source)


    @do  #92 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #93 (line in Coconut source)
    async def expire(key: T.Any, seconds: int) -> IO[Unit]:  #93 (line in Coconut source)
        now = await clock  #94 (line in Coconut source)
        return atomically((bind)(Map.lookup(key, usages),  #95 (line in Coconut source)
            (lambda usage: Map.insert((_current(usage, now)[0], now + seconds), key, usages))))  #96 (line in Coconut source)


    @do  #99 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #100 (line in Coconut source)
    async def get(key: T.Any) -> IO[int]:  #100 (line in Coconut source)
        now = await clock  #101 (line in Coconut source)
        usage = await atomically(Map.lookup(key, usages))  #102 (line in Coconut source)
        return pure(_current(usage, now)[0])  #103 (line in Coconut source)


    return pure(Backend(get, add, expire))  #105 (line in Coconut source)


#: memoryBackend :: Ord key => IO (Backend key)
#: -- keeps usage in memory, for a program that's the only one answering
#: --  requests. Haskell's package only has a backend for Redis

memoryBackend: IO[Backend[T.Any]] = memoryBackendWith(IO(_time.monotonic))  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


__all__ = [  #114 (line in Coconut source)
    "BackendError",  #115 (line in Coconut source)
    "Backend",  #116 (line in Coconut source)
    "memoryBackendWith",  #117 (line in Coconut source)
    "memoryBackend"]  #118 (line in Coconut source)
