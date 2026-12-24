#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa677c0c1

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/Resource/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Resource (the resourcet package): a monad transformer in
which any resource that's allocated is freed at the end, however it ends.

    @do
    async def copy() -> ResourceT[Unit]:
        _, source = await allocate(openFile("in", ReadMode), hClose)
        _, target = await allocate(openFile("out", WriteMode), hClose)
        return liftIO(hGetContents(source) `bind` hPutStr$(target))

    runResourceT(copy())  # an IO action that closes both files, whatever happens

It does the same as bracket, but doesn't need what uses a resource to be inside
of what allocates it. release frees one early.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.classes import ByType  #20 (line in Coconut source)
from prelude.base.classes import asActionOf  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import noInstance  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import liftIO  #20 (line in Coconut source)
from prelude.base.classes import seqM  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.io import unIO  #30 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.base.types import maybe  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.base.types import Either  #31 (line in Coconut source)
from prelude.base.types import Left  #31 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #32 (line in Coconut source)
from prelude.Control.Exception import catch  #33 (line in Coconut source)
from prelude.Control.Exception import mask  #33 (line in Coconut source)
from prelude.Control.Exception import mask_  #33 (line in Coconut source)
from prelude.Control.Exception import throwIO  #33 (line in Coconut source)
from prelude.Control.Exception import try_  #33 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #35 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #36 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #36 (line in Coconut source)
from prelude.Data.Acquire import Acquire  #37 (line in Coconut source)
from prelude.Data.Acquire import ReleaseType  #37 (line in Coconut source)
from prelude.Data.Acquire import ReleaseEarly  #37 (line in Coconut source)
from prelude.Data.Acquire import ReleaseNormal  #37 (line in Coconut source)
from prelude.Data.Acquire import ReleaseExceptionWith  #37 (line in Coconut source)
from prelude.Data.IORef import IORef  #44 (line in Coconut source)
from prelude.Data.IORef import newIORef  #44 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #44 (line in Coconut source)


# What there is to free, with the newest first:


class _coconut_union_ReleaseMap(_coconut.union_base):  #50 (line in Coconut source)
    """What a ResourceT has to free, how many threads are using it, and the key for the next thing."""  #51 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Open], _coconut.typing.Type[_Closed]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ReleaseMap]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('_Open', '_Closed')  #50 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ReleaseMap'))(_coconut_union_ReleaseMap)  #50 (line in Coconut source)
class _Open(_coconut_union_ReleaseMap, _coconut.typing.NamedTuple("_Open", [("next_key", 'int'), ("threads", 'int'), ("releases", 'T.Mapping[int, _coconut.typing.Callable[[ReleaseType], IO[T.Any]]]')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('next_key', 'threads', 'releases')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        next_key: int  #52 (line in Coconut source)
        threads: int  #52 (line in Coconut source)
        releases: T.Mapping[int, _coconut.typing.Callable[[ReleaseType], IO[T.Any]]]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (next_key, threads, releases,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('next_key', 'threads', 'releases'))  #52 (line in Coconut source)
class _Closed(_coconut_union_ReleaseMap, _coconut.collections.namedtuple("_Closed", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    ReleaseMap = _Open | _Closed  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_ReleaseMap.__union_variants__ = (_Open, _Closed)  #50 (line in Coconut source)
    _coconut_union_ReleaseMap.__union__ = _coconut_union_ReleaseMap  #50 (line in Coconut source)
    ReleaseMap = _coconut_union_ReleaseMap  #50 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    InternalState = _coconut.TypeAliasType("InternalState", 'IORef[ReleaseMap]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    InternalState = _coconut_type_alias('InternalState', 'IORef[ReleaseMap]', _coconut.globals())  #60 (line in Coconut source)



class ReleaseKey(_coconut.typing.NamedTuple("ReleaseKey", [("state", 'InternalState'), ("key", 'int')])):  #63 (line in Coconut source)
    """
    data ReleaseKey
    -- what release frees
    """  #67 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('state', 'key')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        state: InternalState  #63 (line in Coconut source)
        key: int  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, key,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    def __repr__(self) -> str:  #68 (line in Coconut source)
        return "<ReleaseKey>"  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'key'))  #68 (line in Coconut source)

class InvalidAccess(Exception):  #71 (line in Coconut source)
    """
    newtype InvalidAccess = InvalidAccess {functionName :: String}
    -- a resource was allocated after its ResourceT ended
    """  #75 (line in Coconut source)

    def __init__(self, functionName: str) -> None:  #77 (line in Coconut source)
        super().__init__(  #78 (line in Coconut source)
            f"Control.Monad.Trans.Resource.{functionName}: The mutable state is being accessed after cleanup.")  #79 (line in Coconut source)
        self.functionName = functionName  # NOQA (an exception's own fields)  #81 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's own fields)  #81 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's own fields)  #81 (line in Coconut source)

class ResourceCleanupException(Exception):  #84 (line in Coconut source)
    """
    data ResourceCleanupException
    -- something failed while it was being freed: the exception that ended the
    --  ResourceT, if there was one, the first failure, and any others
    """  #89 (line in Coconut source)

    def __init__(  #91 (line in Coconut source)
        self,  #92 (line in Coconut source)
        rceOriginalException: Maybe[BaseException],  #93 (line in Coconut source)
        rceFirstCleanupException: BaseException,  #94 (line in Coconut source)
        rceOtherCleanupExceptions: T.List[BaseException]  #95 (line in Coconut source)
        ) -> None:  #96 (line in Coconut source)
        super().__init__(  #97 (line in Coconut source)
            rceOriginalException, rceFirstCleanupException, rceOtherCleanupExceptions)  #98 (line in Coconut source)
        self.rceOriginalException = rceOriginalException  # NOQA (an exception's own fields)  #100 (line in Coconut source)
        self.rceFirstCleanupException = rceFirstCleanupException  # NOQA  #101 (line in Coconut source)
        self.rceOtherCleanupExceptions = rceOtherCleanupExceptions  # NOQA  #102 (line in Coconut source)


# ResourceT:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA  #102 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA  #102 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #108 (line in Coconut source)
if TYPE_CHECKING:  #108 (line in Coconut source)
    class _coconut_data_fields_ResourceT(_coconut.typing.Tuple['ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #108 (line in Coconut source)
        __match_args__ = ('reader',)  #108 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #108 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def reader(self) -> 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    class _coconut_data_fields_ResourceT(_coconut.typing.NamedTuple("ResourceT", [("reader", 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #108 (line in Coconut source)
        __slots__ = ()  #108 (line in Coconut source)
class ResourceT(_coconut_data_fields_ResourceT[_coconut_typevar_M_0, _coconut_typevar_A_0], TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #108 (line in Coconut source)
    """
    newtype ResourceT m a
    -- a Monad, MonadTrans, MonadIO, and Alternative; get, ask, catch, etc.
    --  work in it if they do in m
    """  #113 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('reader',)  #108 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        reader: ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

    @staticmethod  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def __liftResourceT__(m: T.Any) -> ResourceT:  #115 (line in Coconut source)
        return _coconut_tail_call_of(transResourceT)(liftIO, m)  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #115 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #118 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    ResIO = _coconut.TypeAliasType("ResIO", 'ResourceT[IO, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    ResIO = _coconut_type_alias('ResIO', 'ResourceT[IO, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #118 (line in Coconut source)



@_coconut_tco  #121 (line in Coconut source)
def asResourceT(m: T.Any) -> ResourceT:  #121 (line in Coconut source)
    """
    asResourceT :: ResourceT m a -> ResourceT m a
    -- resolves placeholders like pure(x), lift(m), and allocate(...) to ResourceT
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullResourceT)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asResourceT)  #121 (line in Coconut source)


_nullResourceT: ResourceT = ResourceT.__pure__(None)  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


def withInternalState(func: _coconut.typing.Callable[[InternalState], T.Any]) -> ResourceT:  #132 (line in Coconut source)
    """
    withInternalState :: (InternalState -> m a) -> ResourceT m a
    """  #135 (line in Coconut source)
    return ResourceT(ReaderT(func))  #136 (line in Coconut source)


#: getInternalState :: Monad m => ResourceT m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withInternalState)  #132 (line in Coconut source)


getInternalState: ResourceT = withInternalState(pure)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def runInternalState(m: T.Any, state: InternalState) -> T.Any:  #143 (line in Coconut source)
    """
    runInternalState :: ResourceT m a -> InternalState -> m a
    -- runs m with resources that something else frees (closeInternalState)
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asResourceT(m).reader, state)  #148 (line in Coconut source)


#: createInternalState :: MonadIO m => m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInternalState)  #143 (line in Coconut source)


createInternalState: T.Any = liftIO(newIORef(_Open(0, 1, frozendict())))  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def closeInternalState(state: InternalState) -> T.Any:  #155 (line in Coconut source)
    """
    closeInternalState :: MonadIO m => InternalState -> m ()
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_release_all(ReleaseNormal(), state).__fmap__(const(())))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeInternalState)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def runResourceT(m: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    runResourceT :: MonadUnliftIO m => ResourceT m a -> m a
    -- runs m, and then frees everything that it allocated, newest first (or,
    --  if m forked threads with resourceForkIO, once they've all ended). m can
    --  be in any stack of transformers over IO.
    """  #168 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            restore = run = state = _coconut.typing.cast(_coconut.typing.Any, None)  #169 (line in Coconut source)
        else:  #169 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #169 (line in Coconut source)
            except _coconut.NameError: pass  #169 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #169 (line in Coconut source)
            except _coconut.NameError: pass  #169 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #169 (line in Coconut source)
            except _coconut.NameError: pass  #169 (line in Coconut source)
        @_coconut_tco  #169 (line in Coconut source)
        def _coconut_lambda_0(e: BaseException):  #170 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(_release_checked(Just(e), state), throwIO(e))  #171 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #169 (line in Coconut source)
            lambda: {"BaseException": lambda: BaseException})  #170 (line in Coconut source)



        return _coconut_lambda_0  #174 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: (bind)(createInternalState, (lambda state: mask(lambda restore: (  #169 (line in Coconut source)
        catch(restore(run(runInternalState(m, state))), _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: run  #170 (line in Coconut source)
            , lambda: state, ))  #171 (line in Coconut source)
        )).__bind__(lambda result: (seqM)(_release_checked(nothing, state), pure(result))))))))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResourceT)  #162 (line in Coconut source)


runResourceTChecked = runResourceT  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def transResourceT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ResourceT:  #179 (line in Coconut source)
    """
    transResourceT :: (m a -> n b) -> ResourceT m a -> ResourceT n b
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: func(runInternalState(m, state)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transResourceT)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def joinResourceT(m: T.Any) -> ResourceT:  #186 (line in Coconut source)
    """
    joinResourceT :: ResourceT (ResourceT m) a -> ResourceT m a
    -- the resources of both layers are freed together
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: runInternalState(runInternalState(m, state), state))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinResourceT)  #186 (line in Coconut source)


mapResourceT = transResourceT  #194 (line in Coconut source)


# Allocating and releasing, which any monad over a ResourceT can do:


if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _liftResourceT_at(m: T.Any, example: T.Any) -> T.Any:  #200 (line in Coconut source)

        _coconut_case_m_0 = m  #202 (line in Coconut source)
        _coconut_case_example_0 = example  #202 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__liftResourceT__"):  #204 (line in Coconut source)
            return method(_coconut_case_example_0, "__liftResourceT__")(_coconut_case_m_0)  #205 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #206 (line in Coconut source)
        _coconut_case_m_1 = m  #206 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #206 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(  #206 (line in Coconut source)
                liftResourceT(_coconut_case_m_1))  #207 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #209 (line in Coconut source)
        return noInstance("MonadResource", _coconut_case_example_2)  #209 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 m, example', {"m": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #201 (line in Coconut source)
    def _liftResourceT_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
        if not _coconut_match_check_0:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #202 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #202 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0  #202 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)
                m = _coconut_match_set_name_m  #202 (line in Coconut source)
                example = _coconut_match_set_name_example  #202 (line in Coconut source)
                if (defines)(example, "__liftResourceT__"):  #204 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__liftResourceT__"))(m)  #205 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_0 = False  #202 (line in Coconut source)

        if not _coconut_match_check_0:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #206 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #206 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #206 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                m = _coconut_match_set_name_m  #206 (line in Coconut source)
                example = _coconut_match_set_name_example  #206 (line in Coconut source)
                if (defines)(example, "__lift__"):  #206 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #206 (line in Coconut source)
                        liftResourceT(m))  #207 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_check_0 = False  #206 (line in Coconut source)

        if not _coconut_match_check_0:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #209 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                example = _coconut_match_set_name_example  #209 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadResource", example)  #209 (line in Coconut source)



        if _coconut_match_check_0 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _liftResourceT_at:', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




@_coconut_tco  #212 (line in Coconut source)
def liftResourceT(m: T.Any) -> T.Any:  #212 (line in Coconut source)
    """
    liftResourceT :: MonadResource m => ResourceT IO a -> m a
    -- in any transformer over a ResourceT over IO, or a monad with a static
    --  __liftResourceT__ method
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("liftResourceT", _coconut_partial(_liftResourceT_at, m))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftResourceT)  #212 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def allocate(acquire: IO[T.Any], free: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> T.Any:  #221 (line in Coconut source)
    """
    allocate :: MonadResource m => IO a -> (a -> IO ()) -> m (ReleaseKey, a)
    -- runs acquire, and free at the end of the ResourceT, or once it's
    --  released with the key
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: (  #227 (line in Coconut source)
        mask_(  #228 (line in Coconut source)
            acquire.__bind__(  #229 (line in Coconut source)
                lambda x: _register(state, lambda _: free(x)).__fmap__(lambda key: (key, x)))))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate)  #221 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def allocate_(acquire: IO[T.Any], free: IO[T.Any]) -> T.Any:  #236 (line in Coconut source)
    """
    allocate_ :: MonadResource m => IO a -> IO () -> m ReleaseKey
    -- allocate, for something whose value isn't needed
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), allocate(acquire, const(free)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate_)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _allocate_type(resource: Acquire[T.Any]) -> T.Any:  #244 (line in Coconut source)
    """allocateAcquire, which is in Data.Acquire."""  #245 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            restore = state = _coconut.typing.cast(_coconut.typing.Any, None)  #246 (line in Coconut source)
        else:  #246 (line in Coconut source)
            try: restore = _coconut_lambda_locals_1['restore'] if 'restore' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #246 (line in Coconut source)
            except _coconut.NameError: pass  #246 (line in Coconut source)
            try: state = _coconut_lambda_locals_1['state'] if 'state' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #246 (line in Coconut source)
            except _coconut.NameError: pass  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #247 (line in Coconut source)
        else:  #246 (line in Coconut source)
            @_coconut_tco  #246 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #246 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
                _coconut_match_check_1 = False  #246 (line in Coconut source)
                if TYPE_CHECKING:  #246 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #246 (line in Coconut source)
                    _coconut_match_set_name_free = _coconut_sentinel  #246 (line in Coconut source)
                    x = _coconut_sentinel  #246 (line in Coconut source)
                    free = _coconut_sentinel  #246 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
                if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #246 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #246 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #246 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut_match_temp_5[1]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_1 = True  #246 (line in Coconut source)
                if _coconut_match_check_1:  #246 (line in Coconut source)
                    x = _coconut_match_set_name_x  #246 (line in Coconut source)
                    free = _coconut_match_set_name_free  #246 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #246 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'resource.run(restore).__bind__(def ((x, free)) => _register(state, free).__fmap__(key => (key, x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #246 (line in Coconut source)
                if _coconut_match_check_1 is False:  #246 (line in Coconut source)
                    raise _coconut_FunctionMatchError('resource.run(restore).__bind__(def ((x, free)) => _register(state, free).__fmap__(key => (key, x)))', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)
                return _coconut_tail_call_of(_register(state, free).__fmap__)(lambda key: (key, x))  #247 (line in Coconut source)

        return _coconut_lambda_1  #246 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: mask(lambda restore: (  #246 (line in Coconut source)
        resource.run(restore).__bind__(((lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: state, )))))))))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allocate_type)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def register(action: IO[T.Any]) -> T.Any:  #251 (line in Coconut source)
    """
    register :: MonadResource m => IO () -> m ReleaseKey
    -- something to do at the end
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: _register(state, const(action))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(register)  #251 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def release(key: ReleaseKey) -> T.Any:  #259 (line in Coconut source)
    """
    release :: MonadIO m => ReleaseKey -> m ()
    -- frees something now, which does nothing if it's been freed already
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(mask_(_unregister(key).__bind__(_free_now)))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #259 (line in Coconut source)


if TYPE_CHECKING:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def _free_now(releasing: Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]) -> IO[Unit]:  #267 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #267 (line in Coconut source)
            if _coconut.isinstance(releasing, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(releasing, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #267 (line in Coconut source)
                pass  #267 (line in Coconut source)
            else:  #267 (line in Coconut source)
                _coconut.match_must_be_total(releasing)  #267 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        if _coconut.isinstance(releasing, Just):  #269 (line in Coconut source)
            free = _coconut.fields_of(Just)(releasing)[0]  #269 (line in Coconut source)
            return free(ReleaseEarly()).__fmap__(const(()))  #269 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #270 (line in Coconut source)
        if _coconut.is_instance(releasing, _coconut_case_instance_0):  #270 (line in Coconut source)
            return IO.__pure__(())  #270 (line in Coconut source)


        raise _coconut.NotImplementedError  #267 (line in Coconut source)
else:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    @_coconut_match_params('1 releasing', {"releasing": 'Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]', "return": 'IO[Unit]'})  #268 (line in Coconut source)
    def _free_now(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
        if not _coconut_match_check_2:  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #269 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut_match_temp_7[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_2 = True  #269 (line in Coconut source)
            if _coconut_match_check_2:  #269 (line in Coconut source)
                free = _coconut_match_set_name_free  #269 (line in Coconut source)

                return _coconut_tail_call_of(free(ReleaseEarly()).__fmap__)(const(()))  #269 (line in Coconut source)

        if not _coconut_match_check_2:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #270 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_2 = True  #270 (line in Coconut source)
            if _coconut_match_check_2:  #270 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #270 (line in Coconut source)



        if _coconut_match_check_2 is False:  #267 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _free_now:', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)




@_coconut_tco  #273 (line in Coconut source)
def unprotect(key: ReleaseKey) -> T.Any:  #273 (line in Coconut source)
    """
    unprotect :: MonadIO m => ReleaseKey -> m (Maybe (IO ()))
    -- how to free something, which is now up to you
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_unregister(key).__fmap__(_coconut_lambda_partial(fmap, lambda free: free(ReleaseEarly()))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unprotect)  #273 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def resourceMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #281 (line in Coconut source)
    """
    resourceMask :: MonadResource m => ((forall a. ResourceT IO a -> ResourceT IO a) -> ResourceT IO b) -> m b
    -- mask, for something that allocates
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(  #286 (line in Coconut source)
        withInternalState(  #287 (line in Coconut source)
            lambda state: mask(  #288 (line in Coconut source)
                lambda restore: runInternalState(body(_coconut_partial(transResourceT, restore)), state))))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceMask)  #281 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def resourceForkWith(fork: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]], m: T.Any) -> ResourceT:  #295 (line in Coconut source)
    """
    resourceForkWith :: MonadUnliftIO m => (IO () -> IO a) -> ResourceT m () -> ResourceT m a
    -- resourceForkIO, with something other than forkIO
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: control(lambda run: mask(lambda restore:  #300 (line in Coconut source)
        ((seqM)(_enter(state), fork(  #301 (line in Coconut source)
            try_(restore(run(runInternalState(m, state))), BaseException).__bind__(lambda result:  #302 (line in Coconut source)
                ((seqM)(_release_all(_why(result), state), _reraise(result))))  #303 (line in Coconut source)
        ).__bind__(lambda x: run(pure(x))))))))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkWith)  #295 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def resourceForkIO(m: T.Any) -> ResourceT:  #309 (line in Coconut source)
    """
    resourceForkIO :: MonadUnliftIO m => ResourceT m () -> ResourceT m ThreadId
    -- runs m in another thread, which shares this one's resources: they're
    --  freed once all of the threads that use them have ended
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(resourceForkWith)(forkIO, m)  #315 (line in Coconut source)


# How they work, in IO:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkIO)  #309 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _register(state: InternalState, free: _coconut.typing.Callable[[ReleaseType], IO[T.Any]]) -> IO[ReleaseKey]:  #321 (line in Coconut source)
    if TYPE_CHECKING:  #323 (line in Coconut source)
        def _coconut_where_registered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, ReleaseKey]):  #323 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #323 (line in Coconut source)
                if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #323 (line in Coconut source)
                    pass  #323 (line in Coconut source)
                else:  #323 (line in Coconut source)
                    _coconut.match_must_be_total(releases)  #323 (line in Coconut source)
            if _coconut.isinstance(releases, _Open):  #325 (line in Coconut source)
                key = releases.next_key  #325 (line in Coconut source)
                threads = releases.threads  #325 (line in Coconut source)
                _coconut_case_releases_0 = releases.releases  #325 (line in Coconut source)
                return (  #326 (line in Coconut source)
                    _Open(key + 1, threads, {**_coconut_case_releases_0, key: free}),  #327 (line in Coconut source)
                    ReleaseKey(state, key))  #328 (line in Coconut source)
            if _coconut.isinstance(releases, _Closed):  #330 (line in Coconut source)
                raise InvalidAccess("register'")  #331 (line in Coconut source)


            raise _coconut.NotImplementedError  #323 (line in Coconut source)
    else:  #323 (line in Coconut source)
        @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, ReleaseKey])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "ReleaseKey": lambda: ReleaseKey})  #323 (line in Coconut source)
        def _coconut_where_registered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #323 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
            if not _coconut_match_check_3:  #325 (line in Coconut source)
                if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #325 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Open):  #325 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Open and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, _Open, '_Open', 3)  #325 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #325 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_11[0]  #325 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_11[1]  #325 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_11[2]  #325 (line in Coconut source)
                            if not _coconut_match_kwargs:  #325 (line in Coconut source)
                                _coconut_match_check_3 = True  #325 (line in Coconut source)
                if _coconut_match_check_3:  #325 (line in Coconut source)
                    key = _coconut_match_set_name_key  #325 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #325 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #325 (line in Coconut source)

                    return (_Open(key + 1, threads, {**releases, key: free}),  #327 (line in Coconut source)
                        ReleaseKey(state, key))  #328 (line in Coconut source)

            if not _coconut_match_check_3:  #330 (line in Coconut source)
                if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #330 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, _Closed):  #330 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Closed and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _Closed, '_Closed', 0)  #330 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #330 (line in Coconut source)
                            if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                _coconut_match_check_3 = True  #330 (line in Coconut source)
                if _coconut_match_check_3:  #330 (line in Coconut source)

                    raise InvalidAccess("register'")  #331 (line in Coconut source)



            if _coconut_match_check_3 is False:  #323 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def registered:', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(state, _coconut_where_registered_0)  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #321 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def _unregister(key: ReleaseKey) -> IO[Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]:  #334 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        def _coconut_where_unregistered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #336 (line in Coconut source)

            if _coconut.isinstance(releases, _Open):  #338 (line in Coconut source)
                next_key = releases.next_key  #338 (line in Coconut source)
                threads = releases.threads  #338 (line in Coconut source)
                _coconut_case_releases_1 = releases.releases  #338 (line in Coconut source)
                if key.key in _coconut_case_releases_1:  #338 (line in Coconut source)
                    return (  #339 (line in Coconut source)
                        _Open(  #340 (line in Coconut source)
                            next_key,  #341 (line in Coconut source)
                            threads,  #342 (line in Coconut source)
                            frozendict(  #343 (line in Coconut source)
                                {k: free for k, free in _coconut_case_releases_1.items() if k != key.key})),  #344 (line in Coconut source)
                        Just(_coconut_case_releases_1[key.key]))  #347 (line in Coconut source)
            return (releases, nothing)  #349 (line in Coconut source)


    else:  #336 (line in Coconut source)
        @_coconut_match_params('0 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "ReleaseType": lambda: ReleaseType, "IO": lambda: IO, "T": lambda: T})  #336 (line in Coconut source)
        def _coconut_where_unregistered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #336 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
            if not _coconut_match_check_4:  #338 (line in Coconut source)
                if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #338 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _Open):  #338 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Open and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Open, '_Open', 3)  #338 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #338 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_15[0]  #338 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_15[1]  #338 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_15[2]  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_4 = True  #338 (line in Coconut source)
                if _coconut_match_check_4:  #338 (line in Coconut source)
                    next_key = _coconut_match_set_name_next_key  #338 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #338 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #338 (line in Coconut source)
                    if key.key in releases:  #338 (line in Coconut source)

                        return (_Open(  #340 (line in Coconut source)
                                next_key,  #341 (line in Coconut source)
                                threads,  #342 (line in Coconut source)
                                frozendict(  #343 (line in Coconut source)
                                    {k: free for k, free in releases.items() if k != key.key})),  #344 (line in Coconut source)
                            Just(releases[key.key]))  #347 (line in Coconut source)
                    else:  #338 (line in Coconut source)
                        _coconut_match_check_4 = False  #338 (line in Coconut source)

            if not _coconut_match_check_4:  #349 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("releases" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("releases")  #349 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_match_temp_16  #349 (line in Coconut source)
                    if not _coconut_match_kwargs:  #349 (line in Coconut source)
                        _coconut_match_check_4 = True  #349 (line in Coconut source)
                if _coconut_match_check_4:  #349 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #349 (line in Coconut source)

                    return (releases, nothing)  #349 (line in Coconut source)



            if _coconut_match_check_4 is False:  #336 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unregistered:', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(key.state, _coconut_where_unregistered_0)  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregister)  #334 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _enter(state: InternalState) -> IO[Unit]:  #352 (line in Coconut source)
    """Counts another thread as using the resources."""  #353 (line in Coconut source)
    if TYPE_CHECKING:  #355 (line in Coconut source)
        def _coconut_where_entered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Unit]):  #355 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #355 (line in Coconut source)
                if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #355 (line in Coconut source)
                    pass  #355 (line in Coconut source)
                else:  #355 (line in Coconut source)
                    _coconut.match_must_be_total(releases)  #355 (line in Coconut source)
            if _coconut.isinstance(releases, _Open):  #357 (line in Coconut source)
                next_key = releases.next_key  #357 (line in Coconut source)
                threads = releases.threads  #357 (line in Coconut source)
                _coconut_case_releases_2 = releases.releases  #357 (line in Coconut source)
                return (_Open(next_key, threads + 1, _coconut_case_releases_2), ())  #358 (line in Coconut source)
            if _coconut.isinstance(releases, _Closed):  #360 (line in Coconut source)
                raise InvalidAccess("stateAlloc")  #361 (line in Coconut source)


            raise _coconut.NotImplementedError  #355 (line in Coconut source)
    else:  #355 (line in Coconut source)
        @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Unit])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Unit": lambda: Unit})  #355 (line in Coconut source)
        def _coconut_where_entered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #355 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
            if not _coconut_match_check_5:  #357 (line in Coconut source)
                if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #357 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Open):  #357 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Open and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Open, '_Open', 3)  #357 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #357 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_18[0]  #357 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_18[1]  #357 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_18[2]  #357 (line in Coconut source)
                            if not _coconut_match_kwargs:  #357 (line in Coconut source)
                                _coconut_match_check_5 = True  #357 (line in Coconut source)
                if _coconut_match_check_5:  #357 (line in Coconut source)
                    next_key = _coconut_match_set_name_next_key  #357 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #357 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #357 (line in Coconut source)

                    return (_Open(next_key, threads + 1, releases), ())  #358 (line in Coconut source)

            if not _coconut_match_check_5:  #360 (line in Coconut source)
                if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #360 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Closed):  #360 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Closed and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _Closed, '_Closed', 0)  #360 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #360 (line in Coconut source)
                            if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                _coconut_match_check_5 = True  #360 (line in Coconut source)
                if _coconut_match_check_5:  #360 (line in Coconut source)

                    raise InvalidAccess("stateAlloc")  #361 (line in Coconut source)



            if _coconut_match_check_5 is False:  #355 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def entered:', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(state, _coconut_where_entered_0)  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enter)  #352 (line in Coconut source)


if TYPE_CHECKING:  #364 (line in Coconut source)
    def _left(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #364 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #364 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #364 (line in Coconut source)
            if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #364 (line in Coconut source)
                pass  #364 (line in Coconut source)
            else:  #364 (line in Coconut source)
                _coconut.match_must_be_total(releases)  #364 (line in Coconut source)
        if _coconut.isinstance(releases, _Open) and releases.threads == 1:  #367 (line in Coconut source)
            _coconut_case_releases_3 = releases.releases  #368 (line in Coconut source)
            return (_Closed(), [_coconut_case_releases_3[key] for key in sorted(_coconut_case_releases_3, reverse=True)])  #368 (line in Coconut source)
        if _coconut.isinstance(releases, _Open):  #370 (line in Coconut source)
            next_key = releases.next_key  #370 (line in Coconut source)
            threads = releases.threads  #370 (line in Coconut source)
            _coconut_case_releases_4 = releases.releases  #370 (line in Coconut source)
            return (_Open(next_key, threads - 1, _coconut_case_releases_4), [])  #371 (line in Coconut source)
        if _coconut.isinstance(releases, _Closed):  #373 (line in Coconut source)
            raise InvalidAccess("stateCleanup")  #374 (line in Coconut source)


        raise _coconut.NotImplementedError  #364 (line in Coconut source)
else:  #364 (line in Coconut source)
    @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'})  #364 (line in Coconut source)
    def _left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #364 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #364 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #364 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #364 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #364 (line in Coconut source)
        if not _coconut_match_check_6:  #367 (line in Coconut source)
            if _coconut_match_args_len == 1:  #367 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #367 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _Open):  #367 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Open and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, _Open, '_Open', 3)  #367 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[1] == 1):  #367 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_22[2]  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_6 = True  #367 (line in Coconut source)
            if _coconut_match_check_6:  #367 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #367 (line in Coconut source)

                return (_Closed(), [releases[key] for key in sorted(releases, reverse=True)])  #368 (line in Coconut source)

        if not _coconut_match_check_6:  #370 (line in Coconut source)
            if _coconut_match_args_len == 1:  #370 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Open):  #370 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Open and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, _Open, '_Open', 3)  #370 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #370 (line in Coconut source)
                        _coconut_match_set_name_next_key = _coconut_match_temp_24[0]  #370 (line in Coconut source)
                        _coconut_match_set_name_threads = _coconut_match_temp_24[1]  #370 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_24[2]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_6 = True  #370 (line in Coconut source)
            if _coconut_match_check_6:  #370 (line in Coconut source)
                next_key = _coconut_match_set_name_next_key  #370 (line in Coconut source)
                threads = _coconut_match_set_name_threads  #370 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #370 (line in Coconut source)

                return (_Open(next_key, threads - 1, releases), [])  #371 (line in Coconut source)

        if not _coconut_match_check_6:  #373 (line in Coconut source)
            if _coconut_match_args_len == 1:  #373 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #373 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Closed):  #373 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Closed and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, _Closed, '_Closed', 0)  #373 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #373 (line in Coconut source)
                        if not _coconut_match_kwargs:  #373 (line in Coconut source)
                            _coconut_match_check_6 = True  #373 (line in Coconut source)
            if _coconut_match_check_6:  #373 (line in Coconut source)

                raise InvalidAccess("stateCleanup")  #374 (line in Coconut source)



        if _coconut_match_check_6 is False:  #364 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _left:', _coconut_match_args, _coconut_match_kwargs)  #364 (line in Coconut source)




@_coconut_tco  #377 (line in Coconut source)
def _release_all(why: ReleaseType, state: InternalState) -> IO[T.List[BaseException]]:  #377 (line in Coconut source)
    """Frees everything, if no other thread is using it, and gives the exceptions that that raised."""  #378 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(atomicModifyIORef(state, _left).__bind__(lambda frees: (  #379 (line in Coconut source)
        IO(lambda: [e for free in frees for e in _failures(free(why))]))))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_all)  #377 (line in Coconut source)


def _failures(free: IO[T.Any]) -> T.List[BaseException]:  #384 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(try_(free, BaseException))  #385 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #386 (line in Coconut source)
    if TYPE_CHECKING:  #386 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #386 (line in Coconut source)
        e = _coconut_sentinel  #386 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #386 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #386 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #386 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_27[0]  #386 (line in Coconut source)
            _coconut_case_match_check_0 = True  #386 (line in Coconut source)
    if _coconut_case_match_check_0:  #386 (line in Coconut source)
        e = _coconut_match_set_name_e  #386 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #386 (line in Coconut source)
        return [e,]  #386 (line in Coconut source)
    return []  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failures)  #384 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _release_checked(original: Maybe[BaseException], state: InternalState) -> IO[Unit]:  #390 (line in Coconut source)
    """_release_all, but raises a ResourceCleanupException if something couldn't be freed."""  #391 (line in Coconut source)
    return _coconut_tail_call_of(_release_all(maybe(ReleaseNormal(), ReleaseExceptionWith, original), state).__bind__)(_coconut_partial(  #392 (line in Coconut source)
        _raise_failures, original))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_checked)  #390 (line in Coconut source)


if TYPE_CHECKING:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    def _raise_failures(original: Maybe[BaseException], failures: T.List[BaseException]) -> IO[Unit]:  #397 (line in Coconut source)

        if _coconut.isinstance(failures, _coconut.abc.Sequence) and _coconut.len(failures) == 0:  #399 (line in Coconut source)
            return IO.__pure__(())  #399 (line in Coconut source)
        if _coconut.isinstance(failures, _coconut.abc.Sequence) and _coconut.len(failures) >= 1:  #400 (line in Coconut source)
            e = failures[0]  # pyright: ignore[reportGeneralTypeIssues]  #400 (line in Coconut source)
            es = _coconut.list(failures)[1:]  #400 (line in Coconut source)
            return throwIO(ResourceCleanupException(original, e, es))  #400 (line in Coconut source)


# For the result of a thread's action:


        raise _coconut.NotImplementedError  #397 (line in Coconut source)
else:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    @_coconut_match_params('2 original, failures', {"original": 'Maybe[BaseException]', "failures": 'T.List[BaseException]', "return": 'IO[Unit]'})  #398 (line in Coconut source)
    def _raise_failures(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #397 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #397 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #397 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #397 (line in Coconut source)
        if not _coconut_match_check_7:  #399 (line in Coconut source)
            if _coconut_match_args_len == 2:  #399 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #399 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #399 (line in Coconut source)
                    if not _coconut_match_kwargs:  #399 (line in Coconut source)
                        _coconut_match_check_7 = True  #399 (line in Coconut source)
            if _coconut_match_check_7:  #399 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #399 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _raise_failures:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #399 (line in Coconut source)

        if not _coconut_match_check_7:  #400 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("original" not in _coconut_match_kwargs):  #400 (line in Coconut source)
                _coconut_match_set_name_original = _coconut_match_args[0]  #400 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #400 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #400 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_29[0]  #400 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_29)[1:]  #400 (line in Coconut source)
                    _coconut_match_set_name_es = _coconut_match_temp_30  #400 (line in Coconut source)
                    if not _coconut_match_kwargs:  #400 (line in Coconut source)
                        _coconut_match_check_7 = True  #400 (line in Coconut source)
            if _coconut_match_check_7:  #400 (line in Coconut source)
                original = _coconut_match_set_name_original  #400 (line in Coconut source)
                e = _coconut_match_set_name_e  #400 (line in Coconut source)
                es = _coconut_match_set_name_es  #400 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #400 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _raise_failures:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #400 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ResourceCleanupException(original, e, es))  #400 (line in Coconut source)






        if _coconut_match_check_7 is False:  #397 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _raise_failures:', _coconut_match_args, _coconut_match_kwargs)  #397 (line in Coconut source)




if TYPE_CHECKING:  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def _why(result: Either[BaseException, T.Any]) -> ReleaseType:  #406 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #408 (line in Coconut source)
            e = _coconut.fields_of(Left)(result)[0]  #408 (line in Coconut source)
            return ReleaseExceptionWith(e)  #408 (line in Coconut source)
        return ReleaseNormal()  #409 (line in Coconut source)


else:  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'ReleaseType'})  #407 (line in Coconut source)
    def _why(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #406 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #406 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #406 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #406 (line in Coconut source)
        if not _coconut_match_check_8:  #408 (line in Coconut source)
            if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Left):  #408 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Left, 'Left', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #408 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_32[0]  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_8 = True  #408 (line in Coconut source)
            if _coconut_match_check_8:  #408 (line in Coconut source)
                e = _coconut_match_set_name_e  #408 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseExceptionWith)(e)  #408 (line in Coconut source)

        if not _coconut_match_check_8:  #409 (line in Coconut source)
            if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_8 = True  #409 (line in Coconut source)
            if _coconut_match_check_8:  #409 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseNormal)()  #409 (line in Coconut source)



        if _coconut_match_check_8 is False:  #406 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _why:', _coconut_match_args, _coconut_match_kwargs)  #406 (line in Coconut source)




if TYPE_CHECKING:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def _reraise(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #412 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #414 (line in Coconut source)
            e = _coconut.fields_of(Left)(result)[0]  #414 (line in Coconut source)
            return throwIO(e)  #414 (line in Coconut source)
        return IO.__pure__(())  #415 (line in Coconut source)


else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'})  #413 (line in Coconut source)
    def _reraise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        if not _coconut_match_check_9:  #414 (line in Coconut source)
            if _coconut_match_args_len == 1:  #414 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #414 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left):  #414 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #414 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_34[0]  #414 (line in Coconut source)
                        if not _coconut_match_kwargs:  #414 (line in Coconut source)
                            _coconut_match_check_9 = True  #414 (line in Coconut source)
            if _coconut_match_check_9:  #414 (line in Coconut source)
                e = _coconut_match_set_name_e  #414 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(e)  #414 (line in Coconut source)

        if not _coconut_match_check_9:  #415 (line in Coconut source)
            if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                if not _coconut_match_kwargs:  #415 (line in Coconut source)
                    _coconut_match_check_9 = True  #415 (line in Coconut source)
            if _coconut_match_check_9:  #415 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #415 (line in Coconut source)



        if _coconut_match_check_9 is False:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reraise:', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)




__all__ = [  #418 (line in Coconut source)
    "InternalState",  #419 (line in Coconut source)
    "ReleaseMap",  #420 (line in Coconut source)
    "ReleaseKey",  #421 (line in Coconut source)
    "InvalidAccess",  #422 (line in Coconut source)
    "ResourceCleanupException",  #423 (line in Coconut source)
    "ResourceT",  #424 (line in Coconut source)
    "ResIO",  #425 (line in Coconut source)
    "asResourceT",  #426 (line in Coconut source)
    "withInternalState",  #427 (line in Coconut source)
    "getInternalState",  #428 (line in Coconut source)
    "runInternalState",  #429 (line in Coconut source)
    "createInternalState",  #430 (line in Coconut source)
    "closeInternalState",  #431 (line in Coconut source)
    "runResourceT",  #432 (line in Coconut source)
    "runResourceTChecked",  #433 (line in Coconut source)
    "transResourceT",  #434 (line in Coconut source)
    "joinResourceT",  #435 (line in Coconut source)
    "mapResourceT",  #436 (line in Coconut source)
    "liftResourceT",  #437 (line in Coconut source)
    "allocate",  #438 (line in Coconut source)
    "allocate_",  #439 (line in Coconut source)
    "register",  #440 (line in Coconut source)
    "release",  #441 (line in Coconut source)
    "unprotect",  #442 (line in Coconut source)
    "resourceMask",  #443 (line in Coconut source)
    "resourceForkWith",  #444 (line in Coconut source)
    "resourceForkIO"]  #445 (line in Coconut source)
