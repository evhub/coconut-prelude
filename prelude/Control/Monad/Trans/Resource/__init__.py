#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba7199e9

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
from prelude.base.classes import Monadic  #20 (line in Coconut source)
from prelude.base.classes import asActionOf  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import noInstance  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import liftIO  #20 (line in Coconut source)
from prelude.base.classes import seqM  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.io import unIO  #31 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Nothing  #32 (line in Coconut source)
from prelude.base.types import maybe  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.base.types import Either  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Unit  #32 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #33 (line in Coconut source)
from prelude.Control.Exception import catch  #34 (line in Coconut source)
from prelude.Control.Exception import mask  #34 (line in Coconut source)
from prelude.Control.Exception import mask_  #34 (line in Coconut source)
from prelude.Control.Exception import throwIO  #34 (line in Coconut source)
from prelude.Control.Exception import try_  #34 (line in Coconut source)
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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #131 (line in Coconut source)
if TYPE_CHECKING:  #108 (line in Coconut source)
    class _coconut_data_fields_ResourceT(_coconut.typing.Tuple['ReaderT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #108 (line in Coconut source)
        __match_args__ = ('reader',)  #108 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT') -> 'ResourceT[_coconut.typing.Any, _coconut.typing.Any]':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def reader(self) -> 'ReaderT':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    class _coconut_data_fields_ResourceT(_coconut.typing.NamedTuple("ResourceT", [("reader", 'ReaderT')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #108 (line in Coconut source)
        __slots__ = ()  #108 (line in Coconut source)
class ResourceT(_coconut_data_fields_ResourceT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #108 (line in Coconut source)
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
        reader: ReaderT  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

    @staticmethod  #114 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ResourceT[T.Any, _coconut_typevar_B_0]:  #115 (line in Coconut source)
        return ResourceT(ReaderT.__pure__(x))  #115 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ResourceT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #117 (line in Coconut source)
        return ResourceT(  #117 (line in Coconut source)
            self.reader.__fmap__(func))  #118 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ResourceT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ResourceT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #121 (line in Coconut source)
        return ResourceT(  #121 (line in Coconut source)
            self.reader.__bind__(lambda x: asResourceT(func(x)).reader))  #122 (line in Coconut source)


    @staticmethod  #125 (line in Coconut source)
    def __fail__(msg: str) -> ResourceT:  #126 (line in Coconut source)
        return ResourceT(ReaderT.__fail__(msg))  #126 (line in Coconut source)


    @staticmethod  #128 (line in Coconut source)
    def __empty__() -> ResourceT:  #129 (line in Coconut source)
        return ResourceT(ReaderT.__empty__())  #129 (line in Coconut source)


    def __alt__(self, other: ResourceT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> ResourceT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #131 (line in Coconut source)
        return ResourceT(  #131 (line in Coconut source)
            self.reader.__alt__(other.reader))  #132 (line in Coconut source)


    @staticmethod  #135 (line in Coconut source)
    def __lift__(m: T.Any) -> ResourceT:  #136 (line in Coconut source)
        return ResourceT(ReaderT.__lift__(m))  #136 (line in Coconut source)


    @staticmethod  #138 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ResourceT:  #139 (line in Coconut source)
        return ResourceT(ReaderT.__liftIO__(io))  #139 (line in Coconut source)


    @staticmethod  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def __liftResourceT__(m: T.Any) -> ResourceT:  #142 (line in Coconut source)
        return _coconut_tail_call_of(transResourceT)(liftIO, m)  #142 (line in Coconut source)


    @staticmethod  #144 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def __controlT__(func: T.Any) -> ResourceT:  #145 (line in Coconut source)
        return _coconut_tail_call_of(withInternalState)(  #145 (line in Coconut source)
            lambda state: func(_coconut_complex_partial(runInternalState, {1: state}, 2, ())))  #146 (line in Coconut source)


    @staticmethod  #149 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #150 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ResourceT:  #152 (line in Coconut source)
        return _coconut_tail_call_of(transResourceT)(nat, self)  #152 (line in Coconut source)


    def __repr__(self) -> str:  #154 (line in Coconut source)
        return "<ResourceT>"  #154 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #154 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #157 (line in Coconut source)
if TYPE_CHECKING:  #157 (line in Coconut source)
    ResIO = _coconut.TypeAliasType("ResIO", 'ResourceT[IO, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    ResIO = _coconut_type_alias('ResIO', 'ResourceT[IO, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #157 (line in Coconut source)



@_coconut_tco  #160 (line in Coconut source)
def asResourceT(m: T.Any) -> ResourceT:  #160 (line in Coconut source)
    """
    asResourceT :: ResourceT m a -> ResourceT m a
    -- resolves placeholders like pure(x), lift(m), and allocate(...) to ResourceT
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullResourceT)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asResourceT)  #160 (line in Coconut source)


_nullResourceT: ResourceT = ResourceT.__pure__(None)  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)


def withInternalState(func: _coconut.typing.Callable[[InternalState], T.Any]) -> ResourceT:  #171 (line in Coconut source)
    """
    withInternalState :: (InternalState -> m a) -> ResourceT m a
    """  #174 (line in Coconut source)
    return ResourceT(ReaderT(func))  #175 (line in Coconut source)


#: getInternalState :: Monad m => ResourceT m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withInternalState)  #171 (line in Coconut source)


getInternalState: ResourceT = withInternalState(pure)  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def runInternalState(m: T.Any, state: InternalState) -> T.Any:  #182 (line in Coconut source)
    """
    runInternalState :: ResourceT m a -> InternalState -> m a
    -- runs m with resources that something else frees (closeInternalState)
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asResourceT(m).reader, state)  #187 (line in Coconut source)


#: createInternalState :: MonadIO m => m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInternalState)  #182 (line in Coconut source)


createInternalState: T.Any = liftIO(newIORef(_Open(0, 1, frozendict())))  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def closeInternalState(state: InternalState) -> T.Any:  #194 (line in Coconut source)
    """
    closeInternalState :: MonadIO m => InternalState -> m ()
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_release_all(ReleaseNormal(), state).__fmap__(const(())))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeInternalState)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def runResourceT(m: T.Any) -> T.Any:  #201 (line in Coconut source)
    """
    runResourceT :: MonadUnliftIO m => ResourceT m a -> m a
    -- runs m, and then frees everything that it allocated, newest first (or,
    --  if m forked threads with resourceForkIO, once they've all ended). m can
    --  be in any stack of transformers over IO.
    """  #207 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            restore = run = state = _coconut.typing.cast(_coconut.typing.Any, None)  #208 (line in Coconut source)
        else:  #208 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #208 (line in Coconut source)
            except _coconut.NameError: pass  #208 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #208 (line in Coconut source)
            except _coconut.NameError: pass  #208 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #208 (line in Coconut source)
            except _coconut.NameError: pass  #208 (line in Coconut source)
        @_coconut_tco  #208 (line in Coconut source)
        def _coconut_lambda_0(e: BaseException):  #209 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(_release_checked(Just(e), state), throwIO(e))  #210 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #208 (line in Coconut source)
            lambda: {"BaseException": lambda: BaseException})  #209 (line in Coconut source)



        return _coconut_lambda_0  #213 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: (bind)(createInternalState, (lambda state: mask(lambda restore: (  #208 (line in Coconut source)
        catch(restore(run(runInternalState(m, state))), _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: run  #209 (line in Coconut source)
            , lambda: state, ))  #210 (line in Coconut source)
        )).__bind__(lambda result: (seqM)(_release_checked(nothing, state), pure(result))))))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResourceT)  #201 (line in Coconut source)


runResourceTChecked = runResourceT  #215 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def transResourceT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ResourceT:  #218 (line in Coconut source)
    """
    transResourceT :: (m a -> n b) -> ResourceT m a -> ResourceT n b
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: func(runInternalState(m, state)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transResourceT)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def joinResourceT(m: T.Any) -> ResourceT:  #225 (line in Coconut source)
    """
    joinResourceT :: ResourceT (ResourceT m) a -> ResourceT m a
    -- the resources of both layers are freed together
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: runInternalState(runInternalState(m, state), state))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinResourceT)  #225 (line in Coconut source)


mapResourceT = transResourceT  #233 (line in Coconut source)


# Allocating and releasing, which any monad over a ResourceT can do:


if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def _liftResourceT_at(m: T.Any, example: T.Any) -> T.Any:  #239 (line in Coconut source)

        _coconut_case_m_0 = m  #241 (line in Coconut source)
        _coconut_case_example_0 = example  #241 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__liftResourceT__"):  #243 (line in Coconut source)
            return method(_coconut_case_example_0, "__liftResourceT__")(_coconut_case_m_0)  #244 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #245 (line in Coconut source)
        _coconut_case_m_1 = m  #245 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #245 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(  #245 (line in Coconut source)
                liftResourceT(_coconut_case_m_1))  #246 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #248 (line in Coconut source)
        return noInstance("MonadResource", _coconut_case_example_2)  #248 (line in Coconut source)


else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('0 m, example', {"m": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #240 (line in Coconut source)
    def _liftResourceT_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #239 (line in Coconut source)
        if not _coconut_match_check_0:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #241 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #241 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0  #241 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #241 (line in Coconut source)
                if not _coconut_match_kwargs:  #241 (line in Coconut source)
                    _coconut_match_check_0 = True  #241 (line in Coconut source)
            if _coconut_match_check_0:  #241 (line in Coconut source)
                m = _coconut_match_set_name_m  #241 (line in Coconut source)
                example = _coconut_match_set_name_example  #241 (line in Coconut source)
                if (defines)(example, "__liftResourceT__"):  #243 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__liftResourceT__"))(m)  #244 (line in Coconut source)
                else:  #243 (line in Coconut source)
                    _coconut_match_check_0 = False  #241 (line in Coconut source)

        if not _coconut_match_check_0:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #245 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #245 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #245 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_0 = True  #245 (line in Coconut source)
            if _coconut_match_check_0:  #245 (line in Coconut source)
                m = _coconut_match_set_name_m  #245 (line in Coconut source)
                example = _coconut_match_set_name_example  #245 (line in Coconut source)
                if (defines)(example, "__lift__"):  #245 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #245 (line in Coconut source)
                        liftResourceT(m))  #246 (line in Coconut source)
                else:  #245 (line in Coconut source)
                    _coconut_match_check_0 = False  #245 (line in Coconut source)

        if not _coconut_match_check_0:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #248 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_0 = True  #248 (line in Coconut source)
            if _coconut_match_check_0:  #248 (line in Coconut source)
                example = _coconut_match_set_name_example  #248 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadResource", example)  #248 (line in Coconut source)



        if _coconut_match_check_0 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _liftResourceT_at:', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




@_coconut_tco  #251 (line in Coconut source)
def liftResourceT(m: T.Any) -> T.Any:  #251 (line in Coconut source)
    """
    liftResourceT :: MonadResource m => ResourceT IO a -> m a
    -- in any transformer over a ResourceT over IO, or a monad with a static
    --  __liftResourceT__ method
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("liftResourceT", _coconut_partial(_liftResourceT_at, m))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftResourceT)  #251 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def allocate(acquire: IO[T.Any], free: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> T.Any:  #260 (line in Coconut source)
    """
    allocate :: MonadResource m => IO a -> (a -> IO ()) -> m (ReleaseKey, a)
    -- runs acquire, and free at the end of the ResourceT, or once it's
    --  released with the key
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: (  #266 (line in Coconut source)
        mask_(  #267 (line in Coconut source)
            acquire.__bind__(  #268 (line in Coconut source)
                lambda x: _register(state, lambda _: free(x)).__fmap__(lambda key: (key, x)))))))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate)  #260 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def allocate_(acquire: IO[T.Any], free: IO[T.Any]) -> T.Any:  #275 (line in Coconut source)
    """
    allocate_ :: MonadResource m => IO a -> IO () -> m ReleaseKey
    -- allocate, for something whose value isn't needed
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), allocate(acquire, const(free)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate_)  #275 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _allocate_type(resource: Acquire[T.Any]) -> T.Any:  #283 (line in Coconut source)
    """allocateAcquire, which is in Data.Acquire."""  #284 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #285 (line in Coconut source)
        if TYPE_CHECKING:  #285 (line in Coconut source)
            restore = state = _coconut.typing.cast(_coconut.typing.Any, None)  #285 (line in Coconut source)
        else:  #285 (line in Coconut source)
            try: restore = _coconut_lambda_locals_1['restore'] if 'restore' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #285 (line in Coconut source)
            except _coconut.NameError: pass  #285 (line in Coconut source)
            try: state = _coconut_lambda_locals_1['state'] if 'state' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #285 (line in Coconut source)
            except _coconut.NameError: pass  #285 (line in Coconut source)
        if TYPE_CHECKING:  #285 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #286 (line in Coconut source)
        else:  #285 (line in Coconut source)
            @_coconut_tco  #285 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #285 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)
                _coconut_match_check_1 = False  #285 (line in Coconut source)
                if TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #285 (line in Coconut source)
                    _coconut_match_set_name_free = _coconut_sentinel  #285 (line in Coconut source)
                    x = _coconut_sentinel  #285 (line in Coconut source)
                    free = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
                if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #285 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #285 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #285 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut_match_temp_5[1]  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_1 = True  #285 (line in Coconut source)
                if _coconut_match_check_1:  #285 (line in Coconut source)
                    x = _coconut_match_set_name_x  #285 (line in Coconut source)
                    free = _coconut_match_set_name_free  #285 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #285 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'resource.run(restore).__bind__(def ((x, free)) => _register(state, free).__fmap__(key => (key, x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #285 (line in Coconut source)
                if _coconut_match_check_1 is False:  #285 (line in Coconut source)
                    raise _coconut_FunctionMatchError('resource.run(restore).__bind__(def ((x, free)) => _register(state, free).__fmap__(key => (key, x)))', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)
                return _coconut_tail_call_of(_register(state, free).__fmap__)(lambda key: (key, x))  #286 (line in Coconut source)

        return _coconut_lambda_1  #285 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: mask(lambda restore: (  #285 (line in Coconut source)
        resource.run(restore).__bind__(((lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: state, )))))))))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allocate_type)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def register(action: IO[T.Any]) -> T.Any:  #290 (line in Coconut source)
    """
    register :: MonadResource m => IO () -> m ReleaseKey
    -- something to do at the end
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: _register(state, const(action))))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(register)  #290 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def release(key: ReleaseKey) -> T.Any:  #298 (line in Coconut source)
    """
    release :: MonadIO m => ReleaseKey -> m ()
    -- frees something now, which does nothing if it's been freed already
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(mask_(_unregister(key).__bind__(_free_now)))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #298 (line in Coconut source)


if TYPE_CHECKING:  #306 (line in Coconut source)
    @_coconut_tco  #306 (line in Coconut source)
    def _free_now(releasing: Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]) -> IO[Unit]:  #306 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #306 (line in Coconut source)
            if _coconut.isinstance(releasing, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(releasing, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #306 (line in Coconut source)
                pass  #306 (line in Coconut source)
            else:  #306 (line in Coconut source)
                _coconut.match_must_be_total(releasing)  #306 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #309 (line in Coconut source)
        if _coconut.isinstance(releasing, Just):  #308 (line in Coconut source)
            free = _coconut.fields_of(Just)(releasing)[0]  #308 (line in Coconut source)
            return free(ReleaseEarly()).__fmap__(const(()))  #308 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #309 (line in Coconut source)
        if _coconut.is_instance(releasing, _coconut_case_instance_0):  #309 (line in Coconut source)
            return IO.__pure__(())  #309 (line in Coconut source)


        raise _coconut.NotImplementedError  #306 (line in Coconut source)
else:  #306 (line in Coconut source)
    @_coconut_tco  #306 (line in Coconut source)
    @_coconut_match_params('1 releasing', {"releasing": 'Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]', "return": 'IO[Unit]'})  #307 (line in Coconut source)
    def _free_now(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #306 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #306 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #306 (line in Coconut source)
        if not _coconut_match_check_2:  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #308 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #308 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut_match_temp_7[0]  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_2 = True  #308 (line in Coconut source)
            if _coconut_match_check_2:  #308 (line in Coconut source)
                free = _coconut_match_set_name_free  #308 (line in Coconut source)

                return _coconut_tail_call_of(free(ReleaseEarly()).__fmap__)(const(()))  #308 (line in Coconut source)

        if not _coconut_match_check_2:  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #309 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #309 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_2 = True  #309 (line in Coconut source)
            if _coconut_match_check_2:  #309 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #309 (line in Coconut source)



        if _coconut_match_check_2 is False:  #306 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _free_now:', _coconut_match_args, _coconut_match_kwargs)  #306 (line in Coconut source)




@_coconut_tco  #312 (line in Coconut source)
def unprotect(key: ReleaseKey) -> T.Any:  #312 (line in Coconut source)
    """
    unprotect :: MonadIO m => ReleaseKey -> m (Maybe (IO ()))
    -- how to free something, which is now up to you
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_unregister(key).__fmap__(_coconut_lambda_partial(fmap, lambda free: free(ReleaseEarly()))))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unprotect)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def resourceMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #320 (line in Coconut source)
    """
    resourceMask :: MonadResource m => ((forall a. ResourceT IO a -> ResourceT IO a) -> ResourceT IO b) -> m b
    -- mask, for something that allocates
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(  #325 (line in Coconut source)
        withInternalState(  #326 (line in Coconut source)
            lambda state: mask(  #327 (line in Coconut source)
                lambda restore: runInternalState(body(_coconut_partial(transResourceT, restore)), state))))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceMask)  #320 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def resourceForkWith(fork: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]], m: T.Any) -> ResourceT:  #334 (line in Coconut source)
    """
    resourceForkWith :: MonadUnliftIO m => (IO () -> IO a) -> ResourceT m () -> ResourceT m a
    -- resourceForkIO, with something other than forkIO
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: control(lambda run: mask(lambda restore:  #339 (line in Coconut source)
        ((seqM)(_enter(state), fork(  #340 (line in Coconut source)
            try_(restore(run(runInternalState(m, state))), BaseException).__bind__(lambda result:  #341 (line in Coconut source)
                ((seqM)(_release_all(_why(result), state), _reraise(result))))  #342 (line in Coconut source)
        ).__bind__(lambda x: run(pure(x))))))))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkWith)  #334 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def resourceForkIO(m: T.Any) -> ResourceT:  #348 (line in Coconut source)
    """
    resourceForkIO :: MonadUnliftIO m => ResourceT m () -> ResourceT m ThreadId
    -- runs m in another thread, which shares this one's resources: they're
    --  freed once all of the threads that use them have ended
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(resourceForkWith)(forkIO, m)  #354 (line in Coconut source)


# How they work, in IO:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkIO)  #348 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _register(state: InternalState, free: _coconut.typing.Callable[[ReleaseType], IO[T.Any]]) -> IO[ReleaseKey]:  #360 (line in Coconut source)
    if TYPE_CHECKING:  #362 (line in Coconut source)
        def _coconut_where_registered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, ReleaseKey]):  #362 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #362 (line in Coconut source)
                if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #362 (line in Coconut source)
                    pass  #362 (line in Coconut source)
                else:  #362 (line in Coconut source)
                    _coconut.match_must_be_total(releases)  #362 (line in Coconut source)
            if _coconut.isinstance(releases, _Open):  #364 (line in Coconut source)
                key = releases.next_key  #364 (line in Coconut source)
                threads = releases.threads  #364 (line in Coconut source)
                _coconut_case_releases_0 = releases.releases  #364 (line in Coconut source)
                return (  #365 (line in Coconut source)
                    _Open(key + 1, threads, {**_coconut_case_releases_0, key: free}),  #366 (line in Coconut source)
                    ReleaseKey(state, key))  #367 (line in Coconut source)
            if _coconut.isinstance(releases, _Closed):  #369 (line in Coconut source)
                raise InvalidAccess("register'")  #370 (line in Coconut source)


            raise _coconut.NotImplementedError  #362 (line in Coconut source)
    else:  #362 (line in Coconut source)
        @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, ReleaseKey])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "ReleaseKey": lambda: ReleaseKey})  #362 (line in Coconut source)
        def _coconut_where_registered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #362 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #362 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #362 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #362 (line in Coconut source)
            if not _coconut_match_check_3:  #364 (line in Coconut source)
                if _coconut_match_args_len == 1:  #364 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #364 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Open):  #364 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Open and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, _Open, '_Open', 3)  #364 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #364 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_11[0]  #364 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_11[1]  #364 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_11[2]  #364 (line in Coconut source)
                            if not _coconut_match_kwargs:  #364 (line in Coconut source)
                                _coconut_match_check_3 = True  #364 (line in Coconut source)
                if _coconut_match_check_3:  #364 (line in Coconut source)
                    key = _coconut_match_set_name_key  #364 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #364 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #364 (line in Coconut source)

                    return (_Open(key + 1, threads, {**releases, key: free}),  #366 (line in Coconut source)
                        ReleaseKey(state, key))  #367 (line in Coconut source)

            if not _coconut_match_check_3:  #369 (line in Coconut source)
                if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #369 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, _Closed):  #369 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Closed and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _Closed, '_Closed', 0)  #369 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #369 (line in Coconut source)
                            if not _coconut_match_kwargs:  #369 (line in Coconut source)
                                _coconut_match_check_3 = True  #369 (line in Coconut source)
                if _coconut_match_check_3:  #369 (line in Coconut source)

                    raise InvalidAccess("register'")  #370 (line in Coconut source)



            if _coconut_match_check_3 is False:  #362 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def registered:', _coconut_match_args, _coconut_match_kwargs)  #362 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(state, _coconut_where_registered_0)  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #360 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _unregister(key: ReleaseKey) -> IO[Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]:  #373 (line in Coconut source)
    if TYPE_CHECKING:  #375 (line in Coconut source)
        def _coconut_where_unregistered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #375 (line in Coconut source)

            if _coconut.isinstance(releases, _Open):  #377 (line in Coconut source)
                next_key = releases.next_key  #377 (line in Coconut source)
                threads = releases.threads  #377 (line in Coconut source)
                _coconut_case_releases_1 = releases.releases  #377 (line in Coconut source)
                if key.key in _coconut_case_releases_1:  #377 (line in Coconut source)
                    return (  #378 (line in Coconut source)
                        _Open(  #379 (line in Coconut source)
                            next_key,  #380 (line in Coconut source)
                            threads,  #381 (line in Coconut source)
                            frozendict(  #382 (line in Coconut source)
                                {k: free for k, free in _coconut_case_releases_1.items() if k != key.key})),  #383 (line in Coconut source)
                        Just(_coconut_case_releases_1[key.key]))  #386 (line in Coconut source)
            return (releases, nothing)  #388 (line in Coconut source)


    else:  #375 (line in Coconut source)
        @_coconut_match_params('0 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "ReleaseType": lambda: ReleaseType, "IO": lambda: IO, "T": lambda: T})  #375 (line in Coconut source)
        def _coconut_where_unregistered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #375 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
            if not _coconut_match_check_4:  #377 (line in Coconut source)
                if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #377 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _Open):  #377 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Open and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Open, '_Open', 3)  #377 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #377 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_15[0]  #377 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_15[1]  #377 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_15[2]  #377 (line in Coconut source)
                            if not _coconut_match_kwargs:  #377 (line in Coconut source)
                                _coconut_match_check_4 = True  #377 (line in Coconut source)
                if _coconut_match_check_4:  #377 (line in Coconut source)
                    next_key = _coconut_match_set_name_next_key  #377 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #377 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #377 (line in Coconut source)
                    if key.key in releases:  #377 (line in Coconut source)

                        return (_Open(  #379 (line in Coconut source)
                                next_key,  #380 (line in Coconut source)
                                threads,  #381 (line in Coconut source)
                                frozendict(  #382 (line in Coconut source)
                                    {k: free for k, free in releases.items() if k != key.key})),  #383 (line in Coconut source)
                            Just(releases[key.key]))  #386 (line in Coconut source)
                    else:  #377 (line in Coconut source)
                        _coconut_match_check_4 = False  #377 (line in Coconut source)

            if not _coconut_match_check_4:  #388 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("releases" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("releases")  #388 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_match_temp_16  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_4 = True  #388 (line in Coconut source)
                if _coconut_match_check_4:  #388 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #388 (line in Coconut source)

                    return (releases, nothing)  #388 (line in Coconut source)



            if _coconut_match_check_4 is False:  #375 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unregistered:', _coconut_match_args, _coconut_match_kwargs)  #375 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(key.state, _coconut_where_unregistered_0)  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregister)  #373 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _enter(state: InternalState) -> IO[Unit]:  #391 (line in Coconut source)
    """Counts another thread as using the resources."""  #392 (line in Coconut source)
    if TYPE_CHECKING:  #394 (line in Coconut source)
        def _coconut_where_entered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Unit]):  #394 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #394 (line in Coconut source)
                if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #394 (line in Coconut source)
                    pass  #394 (line in Coconut source)
                else:  #394 (line in Coconut source)
                    _coconut.match_must_be_total(releases)  #394 (line in Coconut source)
            if _coconut.isinstance(releases, _Open):  #396 (line in Coconut source)
                next_key = releases.next_key  #396 (line in Coconut source)
                threads = releases.threads  #396 (line in Coconut source)
                _coconut_case_releases_2 = releases.releases  #396 (line in Coconut source)
                return (_Open(next_key, threads + 1, _coconut_case_releases_2), ())  #397 (line in Coconut source)
            if _coconut.isinstance(releases, _Closed):  #399 (line in Coconut source)
                raise InvalidAccess("stateAlloc")  #400 (line in Coconut source)


            raise _coconut.NotImplementedError  #394 (line in Coconut source)
    else:  #394 (line in Coconut source)
        @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Unit])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Unit": lambda: Unit})  #394 (line in Coconut source)
        def _coconut_where_entered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #394 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #394 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #394 (line in Coconut source)
            if not _coconut_match_check_5:  #396 (line in Coconut source)
                if _coconut_match_args_len == 1:  #396 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #396 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Open):  #396 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Open and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Open, '_Open', 3)  #396 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #396 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_18[0]  #396 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_18[1]  #396 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_18[2]  #396 (line in Coconut source)
                            if not _coconut_match_kwargs:  #396 (line in Coconut source)
                                _coconut_match_check_5 = True  #396 (line in Coconut source)
                if _coconut_match_check_5:  #396 (line in Coconut source)
                    next_key = _coconut_match_set_name_next_key  #396 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #396 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #396 (line in Coconut source)

                    return (_Open(next_key, threads + 1, releases), ())  #397 (line in Coconut source)

            if not _coconut_match_check_5:  #399 (line in Coconut source)
                if _coconut_match_args_len == 1:  #399 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #399 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Closed):  #399 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Closed and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _Closed, '_Closed', 0)  #399 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #399 (line in Coconut source)
                            if not _coconut_match_kwargs:  #399 (line in Coconut source)
                                _coconut_match_check_5 = True  #399 (line in Coconut source)
                if _coconut_match_check_5:  #399 (line in Coconut source)

                    raise InvalidAccess("stateAlloc")  #400 (line in Coconut source)



            if _coconut_match_check_5 is False:  #394 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def entered:', _coconut_match_args, _coconut_match_kwargs)  #394 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(state, _coconut_where_entered_0)  #393 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enter)  #391 (line in Coconut source)


if TYPE_CHECKING:  #403 (line in Coconut source)
    def _left(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #403 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #403 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #403 (line in Coconut source)
            if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #403 (line in Coconut source)
                pass  #403 (line in Coconut source)
            else:  #403 (line in Coconut source)
                _coconut.match_must_be_total(releases)  #403 (line in Coconut source)
        if _coconut.isinstance(releases, _Open) and releases.threads == 1:  #406 (line in Coconut source)
            _coconut_case_releases_3 = releases.releases  #407 (line in Coconut source)
            return (_Closed(), [_coconut_case_releases_3[key] for key in sorted(_coconut_case_releases_3, reverse=True)])  #407 (line in Coconut source)
        if _coconut.isinstance(releases, _Open):  #409 (line in Coconut source)
            next_key = releases.next_key  #409 (line in Coconut source)
            threads = releases.threads  #409 (line in Coconut source)
            _coconut_case_releases_4 = releases.releases  #409 (line in Coconut source)
            return (_Open(next_key, threads - 1, _coconut_case_releases_4), [])  #410 (line in Coconut source)
        if _coconut.isinstance(releases, _Closed):  #412 (line in Coconut source)
            raise InvalidAccess("stateCleanup")  #413 (line in Coconut source)


        raise _coconut.NotImplementedError  #403 (line in Coconut source)
else:  #403 (line in Coconut source)
    @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'})  #403 (line in Coconut source)
    def _left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #403 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        if not _coconut_match_check_6:  #406 (line in Coconut source)
            if _coconut_match_args_len == 1:  #406 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _Open):  #406 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Open and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, _Open, '_Open', 3)  #406 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[1] == 1):  #406 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_22[2]  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_6 = True  #406 (line in Coconut source)
            if _coconut_match_check_6:  #406 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #406 (line in Coconut source)

                return (_Closed(), [releases[key] for key in sorted(releases, reverse=True)])  #407 (line in Coconut source)

        if not _coconut_match_check_6:  #409 (line in Coconut source)
            if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #409 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Open):  #409 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Open and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, _Open, '_Open', 3)  #409 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #409 (line in Coconut source)
                        _coconut_match_set_name_next_key = _coconut_match_temp_24[0]  #409 (line in Coconut source)
                        _coconut_match_set_name_threads = _coconut_match_temp_24[1]  #409 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_24[2]  #409 (line in Coconut source)
                        if not _coconut_match_kwargs:  #409 (line in Coconut source)
                            _coconut_match_check_6 = True  #409 (line in Coconut source)
            if _coconut_match_check_6:  #409 (line in Coconut source)
                next_key = _coconut_match_set_name_next_key  #409 (line in Coconut source)
                threads = _coconut_match_set_name_threads  #409 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #409 (line in Coconut source)

                return (_Open(next_key, threads - 1, releases), [])  #410 (line in Coconut source)

        if not _coconut_match_check_6:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Closed):  #412 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Closed and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, _Closed, '_Closed', 0)  #412 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_6 = True  #412 (line in Coconut source)
            if _coconut_match_check_6:  #412 (line in Coconut source)

                raise InvalidAccess("stateCleanup")  #413 (line in Coconut source)



        if _coconut_match_check_6 is False:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _left:', _coconut_match_args, _coconut_match_kwargs)  #403 (line in Coconut source)




@_coconut_tco  #416 (line in Coconut source)
def _release_all(why: ReleaseType, state: InternalState) -> IO[T.List[BaseException]]:  #416 (line in Coconut source)
    """Frees everything, if no other thread is using it, and gives the exceptions that that raised."""  #417 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(atomicModifyIORef(state, _left).__bind__(lambda frees: (  #418 (line in Coconut source)
        IO(lambda: [e for free in frees for e in _failures(free(why))]))))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_all)  #416 (line in Coconut source)


def _failures(free: IO[T.Any]) -> T.List[BaseException]:  #423 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(try_(free, BaseException))  #424 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #425 (line in Coconut source)
    if TYPE_CHECKING:  #425 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #425 (line in Coconut source)
        e = _coconut_sentinel  #425 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #425 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #425 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_27[0]  #425 (line in Coconut source)
            _coconut_case_match_check_0 = True  #425 (line in Coconut source)
    if _coconut_case_match_check_0:  #425 (line in Coconut source)
        e = _coconut_match_set_name_e  #425 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #425 (line in Coconut source)
        return [e,]  #425 (line in Coconut source)
    return []  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failures)  #423 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _release_checked(original: Maybe[BaseException], state: InternalState) -> IO[Unit]:  #429 (line in Coconut source)
    """_release_all, but raises a ResourceCleanupException if something couldn't be freed."""  #430 (line in Coconut source)
    return _coconut_tail_call_of(_release_all(maybe(ReleaseNormal(), ReleaseExceptionWith, original), state).__bind__)(_coconut_partial(  #431 (line in Coconut source)
        _raise_failures, original))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_checked)  #429 (line in Coconut source)


if TYPE_CHECKING:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def _raise_failures(original: Maybe[BaseException], failures: T.List[BaseException]) -> IO[Unit]:  #436 (line in Coconut source)

        if _coconut.isinstance(failures, _coconut.abc.Sequence) and _coconut.len(failures) == 0:  #438 (line in Coconut source)
            return IO.__pure__(())  #438 (line in Coconut source)
        if _coconut.isinstance(failures, _coconut.abc.Sequence) and _coconut.len(failures) >= 1:  #439 (line in Coconut source)
            e = failures[0]  # pyright: ignore[reportGeneralTypeIssues]  #439 (line in Coconut source)
            es = _coconut.list(failures)[1:]  #439 (line in Coconut source)
            return throwIO(ResourceCleanupException(original, e, es))  #439 (line in Coconut source)


# For the result of a thread's action:


        raise _coconut.NotImplementedError  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    @_coconut_match_params('2 original, failures', {"original": 'Maybe[BaseException]', "failures": 'T.List[BaseException]', "return": 'IO[Unit]'})  #437 (line in Coconut source)
    def _raise_failures(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #436 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #436 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
        if not _coconut_match_check_7:  #438 (line in Coconut source)
            if _coconut_match_args_len == 2:  #438 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #438 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #438 (line in Coconut source)
                    if not _coconut_match_kwargs:  #438 (line in Coconut source)
                        _coconut_match_check_7 = True  #438 (line in Coconut source)
            if _coconut_match_check_7:  #438 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #438 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _raise_failures:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #438 (line in Coconut source)

        if not _coconut_match_check_7:  #439 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("original" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_original = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #439 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #439 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_29[0]  #439 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_29)[1:]  #439 (line in Coconut source)
                    _coconut_match_set_name_es = _coconut_match_temp_30  #439 (line in Coconut source)
                    if not _coconut_match_kwargs:  #439 (line in Coconut source)
                        _coconut_match_check_7 = True  #439 (line in Coconut source)
            if _coconut_match_check_7:  #439 (line in Coconut source)
                original = _coconut_match_set_name_original  #439 (line in Coconut source)
                e = _coconut_match_set_name_e  #439 (line in Coconut source)
                es = _coconut_match_set_name_es  #439 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #439 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _raise_failures:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #439 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ResourceCleanupException(original, e, es))  #439 (line in Coconut source)






        if _coconut_match_check_7 is False:  #436 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _raise_failures:', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)




if TYPE_CHECKING:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def _why(result: Either[BaseException, T.Any]) -> ReleaseType:  #445 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #447 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #447 (line in Coconut source)
            e = _coconut.fields_of(Left)(result)[0]  #447 (line in Coconut source)
            return ReleaseExceptionWith(e)  #447 (line in Coconut source)
        return ReleaseNormal()  #448 (line in Coconut source)


else:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'ReleaseType'})  #446 (line in Coconut source)
    def _why(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #445 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
        if not _coconut_match_check_8:  #447 (line in Coconut source)
            if _coconut_match_args_len == 1:  #447 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #447 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Left):  #447 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Left, 'Left', 1)  # type: _coconut_matched_fields  #447 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #447 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_32[0]  #447 (line in Coconut source)
                        if not _coconut_match_kwargs:  #447 (line in Coconut source)
                            _coconut_match_check_8 = True  #447 (line in Coconut source)
            if _coconut_match_check_8:  #447 (line in Coconut source)
                e = _coconut_match_set_name_e  #447 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseExceptionWith)(e)  #447 (line in Coconut source)

        if not _coconut_match_check_8:  #448 (line in Coconut source)
            if _coconut_match_args_len == 1:  #448 (line in Coconut source)
                if not _coconut_match_kwargs:  #448 (line in Coconut source)
                    _coconut_match_check_8 = True  #448 (line in Coconut source)
            if _coconut_match_check_8:  #448 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseNormal)()  #448 (line in Coconut source)



        if _coconut_match_check_8 is False:  #445 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _why:', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)




if TYPE_CHECKING:  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    def _reraise(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #451 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #453 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #453 (line in Coconut source)
            e = _coconut.fields_of(Left)(result)[0]  #453 (line in Coconut source)
            return throwIO(e)  #453 (line in Coconut source)
        return IO.__pure__(())  #454 (line in Coconut source)


else:  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'})  #452 (line in Coconut source)
    def _reraise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #451 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #451 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #451 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #451 (line in Coconut source)
        if not _coconut_match_check_9:  #453 (line in Coconut source)
            if _coconut_match_args_len == 1:  #453 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #453 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left):  #453 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #453 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #453 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_34[0]  #453 (line in Coconut source)
                        if not _coconut_match_kwargs:  #453 (line in Coconut source)
                            _coconut_match_check_9 = True  #453 (line in Coconut source)
            if _coconut_match_check_9:  #453 (line in Coconut source)
                e = _coconut_match_set_name_e  #453 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(e)  #453 (line in Coconut source)

        if not _coconut_match_check_9:  #454 (line in Coconut source)
            if _coconut_match_args_len == 1:  #454 (line in Coconut source)
                if not _coconut_match_kwargs:  #454 (line in Coconut source)
                    _coconut_match_check_9 = True  #454 (line in Coconut source)
            if _coconut_match_check_9:  #454 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #454 (line in Coconut source)



        if _coconut_match_check_9 is False:  #451 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reraise:', _coconut_match_args, _coconut_match_kwargs)  #451 (line in Coconut source)




__all__ = [  #457 (line in Coconut source)
    "InternalState",  #458 (line in Coconut source)
    "ReleaseMap",  #459 (line in Coconut source)
    "ReleaseKey",  #460 (line in Coconut source)
    "InvalidAccess",  #461 (line in Coconut source)
    "ResourceCleanupException",  #462 (line in Coconut source)
    "ResourceT",  #463 (line in Coconut source)
    "ResIO",  #464 (line in Coconut source)
    "asResourceT",  #465 (line in Coconut source)
    "withInternalState",  #466 (line in Coconut source)
    "getInternalState",  #467 (line in Coconut source)
    "runInternalState",  #468 (line in Coconut source)
    "createInternalState",  #469 (line in Coconut source)
    "closeInternalState",  #470 (line in Coconut source)
    "runResourceT",  #471 (line in Coconut source)
    "runResourceTChecked",  #472 (line in Coconut source)
    "transResourceT",  #473 (line in Coconut source)
    "joinResourceT",  #474 (line in Coconut source)
    "mapResourceT",  #475 (line in Coconut source)
    "liftResourceT",  #476 (line in Coconut source)
    "allocate",  #477 (line in Coconut source)
    "allocate_",  #478 (line in Coconut source)
    "register",  #479 (line in Coconut source)
    "release",  #480 (line in Coconut source)
    "unprotect",  #481 (line in Coconut source)
    "resourceMask",  #482 (line in Coconut source)
    "resourceForkWith",  #483 (line in Coconut source)
    "resourceForkIO"]  #484 (line in Coconut source)
