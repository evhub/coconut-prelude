#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c3a90f

# Compiled with Coconut version 3.4.0-post_dev27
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev27', '39', True)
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
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import unIO  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #23 (line in Coconut source)
from prelude.Control.Exception import catch  #24 (line in Coconut source)
from prelude.Control.Exception import mask  #24 (line in Coconut source)
from prelude.Control.Exception import mask_  #24 (line in Coconut source)
from prelude.Control.Exception import throwIO  #24 (line in Coconut source)
from prelude.Control.Exception import try_  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #26 (line in Coconut source)
from prelude.Data.Acquire import Acquire  #27 (line in Coconut source)
from prelude.Data.Acquire import ReleaseType  #27 (line in Coconut source)
from prelude.Data.Acquire import ReleaseEarly  #27 (line in Coconut source)
from prelude.Data.Acquire import ReleaseNormal  #27 (line in Coconut source)
from prelude.Data.Acquire import ReleaseExceptionWith  #27 (line in Coconut source)
from prelude.Data.IORef import IORef  #28 (line in Coconut source)
from prelude.Data.IORef import newIORef  #28 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #28 (line in Coconut source)


# What there is to free, with the newest first:


class _coconut_union_ReleaseMap(_coconut.union_base):  #34 (line in Coconut source)
    """What a ResourceT has to free, how many threads are using it, and the key for the next thing."""  #35 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Open], _coconut.typing.Type[_Closed]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ReleaseMap]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('_Open', '_Closed')  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ReleaseMap'))(_coconut_union_ReleaseMap)  #34 (line in Coconut source)
class _Open(_coconut_union_ReleaseMap, _coconut.typing.NamedTuple("_Open", [("next_key", 'int'), ("threads", 'int'), ("releases", 'T.Mapping[int, _coconut.typing.Callable[[ReleaseType], IO[T.Any]]]')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('next_key', 'threads', 'releases')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        next_key: int  #36 (line in Coconut source)
        threads: int  #36 (line in Coconut source)
        releases: T.Mapping[int, _coconut.typing.Callable[[ReleaseType], IO[T.Any]]]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (next_key, threads, releases,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('next_key', 'threads', 'releases'))  #36 (line in Coconut source)
class _Closed(_coconut_union_ReleaseMap, _coconut.collections.namedtuple("_Closed", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)



if TYPE_CHECKING:  #34 (line in Coconut source)
    ReleaseMap = _Open | _Closed  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_ReleaseMap.__union_variants__ = (_Open, _Closed)  #34 (line in Coconut source)
    _coconut_union_ReleaseMap.__union__ = _coconut_union_ReleaseMap  #34 (line in Coconut source)
    ReleaseMap = _coconut_union_ReleaseMap  #34 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    InternalState: _coconut.typing.TypeAlias = 'IORef[ReleaseMap]'  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    InternalState = _coconut_type_alias('InternalState', 'IORef[ReleaseMap]', _coconut.globals())  #40 (line in Coconut source)



class ReleaseKey(_coconut.typing.NamedTuple("ReleaseKey", [("state", 'InternalState'), ("key", 'int')])):  #43 (line in Coconut source)
    """
    data ReleaseKey
    -- what release frees
    """  #47 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('state', 'key')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        state: InternalState  #43 (line in Coconut source)
        key: int  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, key,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __repr__(self) -> str:  #48 (line in Coconut source)
        return "<ReleaseKey>"  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'key'))  #48 (line in Coconut source)

class InvalidAccess(Exception):  #51 (line in Coconut source)
    """
    newtype InvalidAccess = InvalidAccess {functionName :: String}
    -- a resource was allocated after its ResourceT ended
    """  #55 (line in Coconut source)

    def __init__(self, functionName: str) -> None:  #57 (line in Coconut source)
        super().__init__(  #58 (line in Coconut source)
            f"Control.Monad.Trans.Resource.{functionName}: The mutable state is being accessed after cleanup.")  #59 (line in Coconut source)
        self.functionName = functionName  # NOQA (an exception's own fields)  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's own fields)  #61 (line in Coconut source)

class ResourceCleanupException(Exception):  #64 (line in Coconut source)
    """
    data ResourceCleanupException
    -- something failed while it was being freed: the exception that ended the
    --  ResourceT, if there was one, the first failure, and any others
    """  #69 (line in Coconut source)

    def __init__(  #71 (line in Coconut source)
        self,  #72 (line in Coconut source)
        rceOriginalException: Maybe[BaseException],  #73 (line in Coconut source)
        rceFirstCleanupException: BaseException,  #74 (line in Coconut source)
        rceOtherCleanupExceptions: T.List[BaseException],  #75 (line in Coconut source)
        ) -> None:  #76 (line in Coconut source)
        super().__init__(rceOriginalException, rceFirstCleanupException, rceOtherCleanupExceptions)  #77 (line in Coconut source)
        self.rceOriginalException = rceOriginalException  # NOQA (an exception's own fields)  #78 (line in Coconut source)
        self.rceFirstCleanupException = rceFirstCleanupException  # NOQA  #79 (line in Coconut source)
        self.rceOtherCleanupExceptions = rceOtherCleanupExceptions  # NOQA  #80 (line in Coconut source)


# ResourceT:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA  #80 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #107 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    class _coconut_data_fields_ResourceT(_coconut.typing.Tuple['ReaderT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #86 (line in Coconut source)
        __match_args__ = ('reader',)  #86 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT') -> 'ResourceT[_coconut.typing.Any, _coconut.typing.Any]':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def reader(self) -> 'ReaderT':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    class _coconut_data_fields_ResourceT(_coconut.typing.NamedTuple("ResourceT", [("reader", 'ReaderT')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #86 (line in Coconut source)
        __slots__ = ()  #86 (line in Coconut source)
class ResourceT(_coconut_data_fields_ResourceT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #86 (line in Coconut source)
    """
    newtype ResourceT m a
    -- a Monad, MonadTrans, MonadIO, and Alternative; get, ask, catch, etc.
    --  work in it if they do in m
    """  #91 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('reader',)  #86 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        reader: ReaderT  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

    @staticmethod  #92 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ResourceT[T.Any, _coconut_typevar_B_0]:  #93 (line in Coconut source)
        return ResourceT(ReaderT.__pure__(x))  #93 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ResourceT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #95 (line in Coconut source)
        return ResourceT(self.reader.__fmap__(func))  #95 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ResourceT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ResourceT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #97 (line in Coconut source)
        return ResourceT(  #97 (line in Coconut source)
            self.reader.__bind__(lambda x: asResourceT(func(x)).reader))  #98 (line in Coconut source)


    @staticmethod  #101 (line in Coconut source)
    def __fail__(msg: str) -> ResourceT:  #102 (line in Coconut source)
        return ResourceT(ReaderT.__fail__(msg))  #102 (line in Coconut source)


    @staticmethod  #104 (line in Coconut source)
    def __empty__() -> ResourceT:  #105 (line in Coconut source)
        return ResourceT(ReaderT.__empty__())  #105 (line in Coconut source)


    def __alt__(self, other: ResourceT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> ResourceT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #107 (line in Coconut source)
        return ResourceT(self.reader.__alt__(other.reader))  #107 (line in Coconut source)


    @staticmethod  #109 (line in Coconut source)
    def __lift__(m: T.Any) -> ResourceT:  #110 (line in Coconut source)
        return ResourceT(ReaderT.__lift__(m))  #110 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ResourceT:  #113 (line in Coconut source)
        return ResourceT(ReaderT.__liftIO__(io))  #113 (line in Coconut source)


    @staticmethod  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def __liftResourceT__(m: T.Any) -> ResourceT:  #116 (line in Coconut source)
        return _coconut_tail_call_of(transResourceT)(liftIO, m)  #116 (line in Coconut source)


    @staticmethod  #118 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def __controlT__(func: T.Any) -> ResourceT:  #119 (line in Coconut source)
        return _coconut_tail_call_of(withInternalState)(lambda state: func(_coconut_complex_partial(runInternalState, {1: state}, 2, ())))  #119 (line in Coconut source)


    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #122 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ResourceT:  #124 (line in Coconut source)
        return _coconut_tail_call_of(transResourceT)(nat, self)  #124 (line in Coconut source)


    def __repr__(self) -> str:  #126 (line in Coconut source)
        return "<ResourceT>"  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #126 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #129 (line in Coconut source)
if TYPE_CHECKING:  #129 (line in Coconut source)
    ResIO: _coconut.typing.TypeAlias = 'ResourceT[IO, _coconut_typevar_A_1]'  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    ResIO = _coconut_type_alias('ResIO', 'ResourceT[IO, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #129 (line in Coconut source)



@_coconut_tco  #132 (line in Coconut source)
def asResourceT(m: T.Any) -> ResourceT:  #132 (line in Coconut source)
    """
    asResourceT :: ResourceT m a -> ResourceT m a
    -- resolves placeholders like pure(x), lift(m), and allocate(...) to ResourceT
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullResourceT)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asResourceT)  #132 (line in Coconut source)


_nullResourceT: ResourceT = ResourceT.__pure__(None)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


def withInternalState(func: _coconut.typing.Callable[[InternalState], T.Any]) -> ResourceT:  #143 (line in Coconut source)
    """
    withInternalState :: (InternalState -> m a) -> ResourceT m a
    """  #146 (line in Coconut source)
    return ResourceT(ReaderT(func))  #147 (line in Coconut source)


#: getInternalState :: Monad m => ResourceT m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withInternalState)  #143 (line in Coconut source)


getInternalState: ResourceT = withInternalState(pure)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def runInternalState(m: T.Any, state: InternalState) -> T.Any:  #154 (line in Coconut source)
    """
    runInternalState :: ResourceT m a -> InternalState -> m a
    -- runs m with resources that something else frees (closeInternalState)
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asResourceT(m).reader, state)  #159 (line in Coconut source)


#: createInternalState :: MonadIO m => m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInternalState)  #154 (line in Coconut source)


createInternalState: T.Any = liftIO(newIORef(_Open(0, 1, frozendict())))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def closeInternalState(state: InternalState) -> T.Any:  #166 (line in Coconut source)
    """
    closeInternalState :: MonadIO m => InternalState -> m ()
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_release_all(ReleaseNormal(), state).__fmap__(const(())))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeInternalState)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def runResourceT(m: T.Any) -> T.Any:  #173 (line in Coconut source)
    """
    runResourceT :: MonadUnliftIO m => ResourceT m a -> m a
    -- runs m, and then frees everything that it allocated, newest first (or,
    --  if m forked threads with resourceForkIO, once they've all ended). m can
    --  be in any stack of transformers over IO.
    """  #179 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            restore = run = state = _coconut.typing.cast(_coconut.typing.Any, None)  #180 (line in Coconut source)
        else:  #180 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #180 (line in Coconut source)
            except _coconut.NameError: pass  #180 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #180 (line in Coconut source)
            except _coconut.NameError: pass  #180 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #180 (line in Coconut source)
            except _coconut.NameError: pass  #180 (line in Coconut source)
        @_coconut_tco  #180 (line in Coconut source)
        def _coconut_lambda_0(e: BaseException):  #181 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(_release_checked(Just(e), state), throwIO(e))  #182 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #180 (line in Coconut source)
            lambda: {"BaseException": lambda: BaseException})  #181 (line in Coconut source)



        return _coconut_lambda_0  #185 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: (bind)(createInternalState, (lambda state: mask(lambda restore: (  #180 (line in Coconut source)
        catch(restore(run(runInternalState(m, state))), _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: run  #181 (line in Coconut source)
            , lambda: state, ))  #182 (line in Coconut source)
        )).__bind__(lambda result: (seqM)(_release_checked(nothing, state), pure(result))))))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResourceT)  #173 (line in Coconut source)


runResourceTChecked = runResourceT  #187 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def transResourceT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ResourceT:  #190 (line in Coconut source)
    """
    transResourceT :: (m a -> n b) -> ResourceT m a -> ResourceT n b
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: func(runInternalState(m, state)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transResourceT)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def joinResourceT(m: T.Any) -> ResourceT:  #197 (line in Coconut source)
    """
    joinResourceT :: ResourceT (ResourceT m) a -> ResourceT m a
    -- the resources of both layers are freed together
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: runInternalState(runInternalState(m, state), state))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinResourceT)  #197 (line in Coconut source)


mapResourceT = transResourceT  #205 (line in Coconut source)


# Allocating and releasing, which any monad over a ResourceT can do:


if TYPE_CHECKING:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def _liftResourceT_at(m: T.Any, example: T.Any) -> T.Any:  #211 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('0 m, example', {"m": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #212 (line in Coconut source)
    def _liftResourceT_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #211 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #211 (line in Coconut source)
        if not _coconut_match_check_0:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #213 (line in Coconut source)
                m = _coconut_sentinel  #213 (line in Coconut source)
                example = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #213 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #213 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0  #213 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                m = _coconut_match_set_name_m  #213 (line in Coconut source)
                example = _coconut_match_set_name_example  #213 (line in Coconut source)
                if (defines)(example, "__liftResourceT__"):  #213 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__liftResourceT__"))(m)  #213 (line in Coconut source)
                else:  #213 (line in Coconut source)
                    _coconut_match_check_0 = False  #213 (line in Coconut source)

        if not _coconut_match_check_0:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #214 (line in Coconut source)
                m = _coconut_sentinel  #214 (line in Coconut source)
                example = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #214 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #214 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #214 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                m = _coconut_match_set_name_m  #214 (line in Coconut source)
                example = _coconut_match_set_name_example  #214 (line in Coconut source)
                if (defines)(example, "__lift__"):  #214 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(liftResourceT(m))  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_0 = False  #214 (line in Coconut source)

        if not _coconut_match_check_0:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #215 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #215 (line in Coconut source)
                example = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #215 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_0 = True  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                example = _coconut_match_set_name_example  #215 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadResource", example)  #215 (line in Coconut source)



        if _coconut_match_check_0 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _liftResourceT_at:', _coconut_match_args)  #211 (line in Coconut source)




@_coconut_tco  #218 (line in Coconut source)
def liftResourceT(m: T.Any) -> T.Any:  #218 (line in Coconut source)
    """
    liftResourceT :: MonadResource m => ResourceT IO a -> m a
    -- in any transformer over a ResourceT over IO, or a monad with a static
    --  __liftResourceT__ method
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("liftResourceT", _coconut_partial(_liftResourceT_at, m))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftResourceT)  #218 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def allocate(acquire: IO[T.Any], free: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> T.Any:  #227 (line in Coconut source)
    """
    allocate :: MonadResource m => IO a -> (a -> IO ()) -> m (ReleaseKey, a)
    -- runs acquire, and free at the end of the ResourceT, or once it's
    --  released with the key
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: (  #233 (line in Coconut source)
        mask_(acquire.__bind__(lambda x: _register(state, lambda _: free(x)).__fmap__(lambda key: (key, x)))))))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate)  #227 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def allocate_(acquire: IO[T.Any], free: IO[T.Any]) -> T.Any:  #238 (line in Coconut source)
    """
    allocate_ :: MonadResource m => IO a -> IO () -> m ReleaseKey
    -- allocate, for something whose value isn't needed
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), allocate(acquire, const(free)))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate_)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _allocate_type(resource: Acquire[T.Any]) -> T.Any:  #246 (line in Coconut source)
    """allocateAcquire, which is in Data.Acquire."""  #247 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            restore = state = _coconut.typing.cast(_coconut.typing.Any, None)  #248 (line in Coconut source)
        else:  #248 (line in Coconut source)
            try: restore = _coconut_lambda_locals_1['restore'] if 'restore' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #248 (line in Coconut source)
            except _coconut.NameError: pass  #248 (line in Coconut source)
            try: state = _coconut_lambda_locals_1['state'] if 'state' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #248 (line in Coconut source)
            except _coconut.NameError: pass  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #249 (line in Coconut source)
        else:  #248 (line in Coconut source)
            @_coconut_tco  #248 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #248 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)
                _coconut_match_check_1 = False  #248 (line in Coconut source)
                if TYPE_CHECKING:  #248 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #248 (line in Coconut source)
                    _coconut_match_set_name_free = _coconut_sentinel  #248 (line in Coconut source)
                    x = _coconut_sentinel  #248 (line in Coconut source)
                    free = _coconut_sentinel  #248 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
                if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #248 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #248 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #248 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut_match_temp_5[1]  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_1 = True  #248 (line in Coconut source)
                if _coconut_match_check_1:  #248 (line in Coconut source)
                    x = _coconut_match_set_name_x  #248 (line in Coconut source)
                    free = _coconut_match_set_name_free  #248 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #248 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'resource.run(restore).__bind__(def ((x, free)) => _register(state, free).__fmap__(key => (key, x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)
                if _coconut_match_check_1 is False:  #248 (line in Coconut source)
                    raise _coconut_FunctionMatchError('resource.run(restore).__bind__(def ((x, free)) => _register(state, free).__fmap__(key => (key, x)))', _coconut_match_args)  #248 (line in Coconut source)
                return _coconut_tail_call_of(_register(state, free).__fmap__)(lambda key: (key, x))  #249 (line in Coconut source)

        return _coconut_lambda_1  #248 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: mask(lambda restore: (  #248 (line in Coconut source)
        resource.run(restore).__bind__(((lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: state, )))))))))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allocate_type)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def register(action: IO[T.Any]) -> T.Any:  #253 (line in Coconut source)
    """
    register :: MonadResource m => IO () -> m ReleaseKey
    -- something to do at the end
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: _register(state, const(action))))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(register)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def release(key: ReleaseKey) -> T.Any:  #261 (line in Coconut source)
    """
    release :: MonadIO m => ReleaseKey -> m ()
    -- frees something now, which does nothing if it's been freed already
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(mask_(_unregister(key).__bind__(_free_now)))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #261 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _free_now(releasing: Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]) -> IO[Unit]:  #269 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #269 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(releasing: Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]) -> None:  #269 (line in Coconut source)
        if _coconut.isinstance(releasing, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(releasing, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #269 (line in Coconut source)
            pass  #269 (line in Coconut source)
        else:  #269 (line in Coconut source)
            _coconut.match_must_be_total(releasing)  #269 (line in Coconut source)

else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('1 releasing', {"releasing": 'Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]', "return": 'IO[Unit]'})  #270 (line in Coconut source)
    def _free_now(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #269 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        if not _coconut_match_check_2:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_set_name_free = _coconut_sentinel  #271 (line in Coconut source)
                free = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #271 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut.matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut_match_temp_7[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_2 = True  #271 (line in Coconut source)
            if _coconut_match_check_2:  #271 (line in Coconut source)
                free = _coconut_match_set_name_free  #271 (line in Coconut source)

                return _coconut_tail_call_of(free(ReleaseEarly()).__fmap__)(const(()))  #271 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #272 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #272 (line in Coconut source)



        if _coconut_match_check_2 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _free_now:', _coconut_match_args)  #269 (line in Coconut source)




@_coconut_tco  #275 (line in Coconut source)
def unprotect(key: ReleaseKey) -> T.Any:  #275 (line in Coconut source)
    """
    unprotect :: MonadIO m => ReleaseKey -> m (Maybe (IO ()))
    -- how to free something, which is now up to you
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_unregister(key).__fmap__(_coconut_lambda_partial(fmap, lambda free: free(ReleaseEarly()))))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unprotect)  #275 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def resourceMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #283 (line in Coconut source)
    """
    resourceMask :: MonadResource m => ((forall a. ResourceT IO a -> ResourceT IO a) -> ResourceT IO b) -> m b
    -- mask, for something that allocates
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: mask(lambda restore: runInternalState(body(_coconut_partial(transResourceT, restore)), state))))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceMask)  #283 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def resourceForkWith(fork: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]], m: T.Any) -> ResourceT:  #291 (line in Coconut source)
    """
    resourceForkWith :: MonadUnliftIO m => (IO () -> IO a) -> ResourceT m () -> ResourceT m a
    -- resourceForkIO, with something other than forkIO
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: control(lambda run: mask(lambda restore:  #296 (line in Coconut source)
        ((seqM)(_enter(state), fork(  #297 (line in Coconut source)
            try_(restore(run(runInternalState(m, state))), BaseException).__bind__(lambda result:  #298 (line in Coconut source)
                ((seqM)(_release_all(_why(result), state), _reraise(result))))  #299 (line in Coconut source)
        ).__bind__(lambda x: run(pure(x))))))))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkWith)  #291 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def resourceForkIO(m: T.Any) -> ResourceT:  #305 (line in Coconut source)
    """
    resourceForkIO :: MonadUnliftIO m => ResourceT m () -> ResourceT m ThreadId
    -- runs m in another thread, which shares this one's resources: they're
    --  freed once all of the threads that use them have ended
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(resourceForkWith)(forkIO, m)  #311 (line in Coconut source)


# How they work, in IO:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkIO)  #305 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _register(state: InternalState, free: _coconut.typing.Callable[[ReleaseType], IO[T.Any]]) -> IO[ReleaseKey]:  #317 (line in Coconut source)
    if TYPE_CHECKING:  #319 (line in Coconut source)
        def _coconut_where_registered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, ReleaseKey]):  #319 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #319 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(releases: ReleaseMap) -> None:  #319 (line in Coconut source)
            if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #319 (line in Coconut source)
                pass  #319 (line in Coconut source)
            else:  #319 (line in Coconut source)
                _coconut.match_must_be_total(releases)  #319 (line in Coconut source)

    else:  #319 (line in Coconut source)
        @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, ReleaseKey])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "ReleaseKey": lambda: ReleaseKey})  #319 (line in Coconut source)
        def _coconut_where_registered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #319 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #319 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #319 (line in Coconut source)

            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #319 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #319 (line in Coconut source)
            if not _coconut_match_check_3:  #321 (line in Coconut source)
                if TYPE_CHECKING:  #321 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_sentinel  #321 (line in Coconut source)
                    _coconut_match_set_name_threads = _coconut_sentinel  #321 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_sentinel  #321 (line in Coconut source)
                    key = _coconut_sentinel  #321 (line in Coconut source)
                    threads = _coconut_sentinel  #321 (line in Coconut source)
                    releases = _coconut_sentinel  #321 (line in Coconut source)
                if _coconut_match_args_len == 1:  #321 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #321 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Open):  #321 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Open and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Open and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, _Open, '_Open', 3)  #321 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #321 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_11[0]  #321 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_11[1]  #321 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_11[2]  #321 (line in Coconut source)
                            if not _coconut_match_kwargs:  #321 (line in Coconut source)
                                _coconut_match_check_3 = True  #321 (line in Coconut source)
                if _coconut_match_check_3:  #321 (line in Coconut source)
                    key = _coconut_match_set_name_key  #321 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #321 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #321 (line in Coconut source)

                    return (_Open(key + 1, threads, releases | {key: free}), ReleaseKey(state, key))  #322 (line in Coconut source)

            if not _coconut_match_check_3:  #323 (line in Coconut source)
                if TYPE_CHECKING:  #323 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #323 (line in Coconut source)
                if _coconut_match_args_len == 1:  #323 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #323 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, _Closed):  #323 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Closed and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Closed and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _Closed, '_Closed', 0)  #323 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #323 (line in Coconut source)
                            if not _coconut_match_kwargs:  #323 (line in Coconut source)
                                _coconut_match_check_3 = True  #323 (line in Coconut source)
                if _coconut_match_check_3:  #323 (line in Coconut source)

                    raise InvalidAccess("register'")  #324 (line in Coconut source)



            if _coconut_match_check_3 is False:  #319 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def registered:', _coconut_match_args)  #319 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(state, _coconut_where_registered_0)  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #317 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _unregister(key: ReleaseKey) -> IO[Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]:  #327 (line in Coconut source)
    if TYPE_CHECKING:  #329 (line in Coconut source)
        def _coconut_where_unregistered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #329 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #329 (line in Coconut source)
    else:  #329 (line in Coconut source)
        @_coconut_match_params('0 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "ReleaseType": lambda: ReleaseType, "IO": lambda: IO, "T": lambda: T})  #329 (line in Coconut source)
        def _coconut_where_unregistered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #329 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

            if TYPE_CHECKING:  #329 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #329 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
            if not _coconut_match_check_4:  #331 (line in Coconut source)
                if TYPE_CHECKING:  #331 (line in Coconut source)
                    _coconut_match_set_name_next_key = _coconut_sentinel  #331 (line in Coconut source)
                    _coconut_match_set_name_threads = _coconut_sentinel  #331 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_sentinel  #331 (line in Coconut source)
                    next_key = _coconut_sentinel  #331 (line in Coconut source)
                    threads = _coconut_sentinel  #331 (line in Coconut source)
                    releases = _coconut_sentinel  #331 (line in Coconut source)
                if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #331 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _Open):  #331 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Open and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Open and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Open, '_Open', 3)  #331 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #331 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_15[0]  #331 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_15[1]  #331 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_15[2]  #331 (line in Coconut source)
                            if not _coconut_match_kwargs:  #331 (line in Coconut source)
                                _coconut_match_check_4 = True  #331 (line in Coconut source)
                if _coconut_match_check_4:  #331 (line in Coconut source)
                    next_key = _coconut_match_set_name_next_key  #331 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #331 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #331 (line in Coconut source)
                    if key.key in releases:  #331 (line in Coconut source)

                        return (  #332 (line in Coconut source)
                            _Open(next_key, threads, frozendict({k: free for k, free in releases.items() if k != key.key})),  #333 (line in Coconut source)
                            Just(releases[key.key]))  #334 (line in Coconut source)
                    else:  #331 (line in Coconut source)
                        _coconut_match_check_4 = False  #331 (line in Coconut source)

            if not _coconut_match_check_4:  #336 (line in Coconut source)
                if TYPE_CHECKING:  #336 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #336 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_sentinel  #336 (line in Coconut source)
                    releases = _coconut_sentinel  #336 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("releases" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("releases")  #336 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_match_temp_16  #336 (line in Coconut source)
                    if not _coconut_match_kwargs:  #336 (line in Coconut source)
                        _coconut_match_check_4 = True  #336 (line in Coconut source)
                if _coconut_match_check_4:  #336 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #336 (line in Coconut source)

                    return (releases, nothing)  #336 (line in Coconut source)



            if _coconut_match_check_4 is False:  #329 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unregistered:', _coconut_match_args)  #329 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(key.state, _coconut_where_unregistered_0)  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregister)  #327 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _enter(state: InternalState) -> IO[Unit]:  #339 (line in Coconut source)
    """Counts another thread as using the resources."""  #340 (line in Coconut source)
    if TYPE_CHECKING:  #342 (line in Coconut source)
        def _coconut_where_entered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Unit]):  #342 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #342 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(releases: ReleaseMap) -> None:  #342 (line in Coconut source)
            if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #342 (line in Coconut source)
                pass  #342 (line in Coconut source)
            else:  #342 (line in Coconut source)
                _coconut.match_must_be_total(releases)  #342 (line in Coconut source)

    else:  #342 (line in Coconut source)
        @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Unit])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Unit": lambda: Unit})  #342 (line in Coconut source)
        def _coconut_where_entered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #342 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

            if TYPE_CHECKING:  #342 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #342 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
            if not _coconut_match_check_5:  #344 (line in Coconut source)
                if TYPE_CHECKING:  #344 (line in Coconut source)
                    _coconut_match_set_name_next_key = _coconut_sentinel  #344 (line in Coconut source)
                    _coconut_match_set_name_threads = _coconut_sentinel  #344 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_sentinel  #344 (line in Coconut source)
                    next_key = _coconut_sentinel  #344 (line in Coconut source)
                    threads = _coconut_sentinel  #344 (line in Coconut source)
                    releases = _coconut_sentinel  #344 (line in Coconut source)
                if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #344 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Open):  #344 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Open and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Open and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Open, '_Open', 3)  #344 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #344 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_18[0]  #344 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_18[1]  #344 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_18[2]  #344 (line in Coconut source)
                            if not _coconut_match_kwargs:  #344 (line in Coconut source)
                                _coconut_match_check_5 = True  #344 (line in Coconut source)
                if _coconut_match_check_5:  #344 (line in Coconut source)
                    next_key = _coconut_match_set_name_next_key  #344 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #344 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #344 (line in Coconut source)

                    return (_Open(next_key, threads + 1, releases), ())  #344 (line in Coconut source)

            if not _coconut_match_check_5:  #345 (line in Coconut source)
                if TYPE_CHECKING:  #345 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #345 (line in Coconut source)
                if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #345 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Closed):  #345 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Closed and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Closed and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _Closed, '_Closed', 0)  #345 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #345 (line in Coconut source)
                            if not _coconut_match_kwargs:  #345 (line in Coconut source)
                                _coconut_match_check_5 = True  #345 (line in Coconut source)
                if _coconut_match_check_5:  #345 (line in Coconut source)

                    raise InvalidAccess("stateAlloc")  #346 (line in Coconut source)



            if _coconut_match_check_5 is False:  #342 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def entered:', _coconut_match_args)  #342 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(state, _coconut_where_entered_0)  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enter)  #339 (line in Coconut source)


if TYPE_CHECKING:  #349 (line in Coconut source)
    def _left(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #349 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #349 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #349 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(releases: ReleaseMap) -> None:  #349 (line in Coconut source)
        if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #349 (line in Coconut source)
            pass  #349 (line in Coconut source)
        else:  #349 (line in Coconut source)
            _coconut.match_must_be_total(releases)  #349 (line in Coconut source)

else:  #349 (line in Coconut source)
    @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'})  #349 (line in Coconut source)
    def _left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #349 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #349 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #349 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #349 (line in Coconut source)

        if TYPE_CHECKING:  #349 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #349 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #349 (line in Coconut source)
        if not _coconut_match_check_6:  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_match_set_name_releases = _coconut_sentinel  #352 (line in Coconut source)
                releases = _coconut_sentinel  #352 (line in Coconut source)
            if _coconut_match_args_len == 1:  #352 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #352 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _Open):  #352 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Open and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, _Open, '_Open', 3)  #352 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[1] == 1):  #352 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_22[2]  #352 (line in Coconut source)
                        if not _coconut_match_kwargs:  #352 (line in Coconut source)
                            _coconut_match_check_6 = True  #352 (line in Coconut source)
            if _coconut_match_check_6:  #352 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #352 (line in Coconut source)

                return (_Closed(), [releases[key] for key in sorted(releases, reverse=True)])  #352 (line in Coconut source)

        if not _coconut_match_check_6:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #353 (line in Coconut source)
                _coconut_match_set_name_next_key = _coconut_sentinel  #353 (line in Coconut source)
                _coconut_match_set_name_threads = _coconut_sentinel  #353 (line in Coconut source)
                _coconut_match_set_name_releases = _coconut_sentinel  #353 (line in Coconut source)
                next_key = _coconut_sentinel  #353 (line in Coconut source)
                threads = _coconut_sentinel  #353 (line in Coconut source)
                releases = _coconut_sentinel  #353 (line in Coconut source)
            if _coconut_match_args_len == 1:  #353 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #353 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Open):  #353 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Open and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, _Open, '_Open', 3)  #353 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #353 (line in Coconut source)
                        _coconut_match_set_name_next_key = _coconut_match_temp_24[0]  #353 (line in Coconut source)
                        _coconut_match_set_name_threads = _coconut_match_temp_24[1]  #353 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_24[2]  #353 (line in Coconut source)
                        if not _coconut_match_kwargs:  #353 (line in Coconut source)
                            _coconut_match_check_6 = True  #353 (line in Coconut source)
            if _coconut_match_check_6:  #353 (line in Coconut source)
                next_key = _coconut_match_set_name_next_key  #353 (line in Coconut source)
                threads = _coconut_match_set_name_threads  #353 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #353 (line in Coconut source)

                return (_Open(next_key, threads - 1, releases), [])  #353 (line in Coconut source)

        if not _coconut_match_check_6:  #354 (line in Coconut source)
            if TYPE_CHECKING:  #354 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #354 (line in Coconut source)
            if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Closed):  #354 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Closed and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, _Closed, '_Closed', 0)  #354 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_6 = True  #354 (line in Coconut source)
            if _coconut_match_check_6:  #354 (line in Coconut source)

                raise InvalidAccess("stateCleanup")  #355 (line in Coconut source)



        if _coconut_match_check_6 is False:  #349 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _left:', _coconut_match_args)  #349 (line in Coconut source)




@_coconut_tco  #358 (line in Coconut source)
def _release_all(why: ReleaseType, state: InternalState) -> IO[T.List[BaseException]]:  #358 (line in Coconut source)
    """Frees everything, if no other thread is using it, and gives the exceptions that that raised."""  #359 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(atomicModifyIORef(state, _left).__bind__(lambda frees: (  #360 (line in Coconut source)
        IO(lambda: [e for free in frees for e in _failures(free(why))]))))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_all)  #358 (line in Coconut source)


def _failures(free: IO[T.Any]) -> T.List[BaseException]:  #365 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(try_(free, BaseException))  #366 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #367 (line in Coconut source)
    if TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #367 (line in Coconut source)
        e = _coconut_sentinel  #367 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #367 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut.matched_fields  #367 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #367 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_27[0]  #367 (line in Coconut source)
            _coconut_case_match_check_0 = True  #367 (line in Coconut source)
    if _coconut_case_match_check_0:  #367 (line in Coconut source)
        e = _coconut_match_set_name_e  #367 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #367 (line in Coconut source)
        return [e,]  #367 (line in Coconut source)
    return []  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failures)  #365 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _release_checked(original: Maybe[BaseException], state: InternalState) -> IO[Unit]:  #371 (line in Coconut source)
    """_release_all, but raises a ResourceCleanupException if something couldn't be freed."""  #372 (line in Coconut source)
    return _coconut_tail_call_of(_release_all(maybe(ReleaseNormal(), ReleaseExceptionWith, original), state).__bind__)(_coconut_partial(_raise_failures, original))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_checked)  #371 (line in Coconut source)


if TYPE_CHECKING:  #376 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    def _raise_failures(original: Maybe[BaseException], failures: T.List[BaseException]) -> IO[Unit]:  #376 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    @_coconut_match_params('2 original, failures', {"original": 'Maybe[BaseException]', "failures": 'T.List[BaseException]', "return": 'IO[Unit]'})  #377 (line in Coconut source)
    def _raise_failures(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #376 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #376 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #376 (line in Coconut source)

        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #376 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #376 (line in Coconut source)
        if not _coconut_match_check_7:  #378 (line in Coconut source)
            if _coconut_match_args_len == 2:  #378 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #378 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #378 (line in Coconut source)
                    if not _coconut_match_kwargs:  #378 (line in Coconut source)
                        _coconut_match_check_7 = True  #378 (line in Coconut source)
            if _coconut_match_check_7:  #378 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #378 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _raise_failures:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #378 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #378 (line in Coconut source)

        if not _coconut_match_check_7:  #379 (line in Coconut source)
            if TYPE_CHECKING:  #379 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #379 (line in Coconut source)
                _coconut_match_set_name_original = _coconut_sentinel  #379 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #379 (line in Coconut source)
                _coconut_match_set_name_es = _coconut_sentinel  #379 (line in Coconut source)
                original = _coconut_sentinel  #379 (line in Coconut source)
                e = _coconut_sentinel  #379 (line in Coconut source)
                es = _coconut_sentinel  #379 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("original" not in _coconut_match_kwargs):  #379 (line in Coconut source)
                _coconut_match_set_name_original = _coconut_match_args[0]  #379 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #379 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #379 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_29[0]  #379 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_29)[1:]  #379 (line in Coconut source)
                    _coconut_match_set_name_es = _coconut_match_temp_30  #379 (line in Coconut source)
                    if not _coconut_match_kwargs:  #379 (line in Coconut source)
                        _coconut_match_check_7 = True  #379 (line in Coconut source)
            if _coconut_match_check_7:  #379 (line in Coconut source)
                original = _coconut_match_set_name_original  #379 (line in Coconut source)
                e = _coconut_match_set_name_e  #379 (line in Coconut source)
                es = _coconut_match_set_name_es  #379 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #379 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _raise_failures:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #379 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ResourceCleanupException(original, e, es))  #379 (line in Coconut source)


# For the result of a thread's action:



        if _coconut_match_check_7 is False:  #376 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _raise_failures:', _coconut_match_args)  #376 (line in Coconut source)




if TYPE_CHECKING:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def _why(result: Either[BaseException, T.Any]) -> ReleaseType:  #385 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #385 (line in Coconut source)
else:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'ReleaseType'})  #386 (line in Coconut source)
    def _why(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #385 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #385 (line in Coconut source)

        if TYPE_CHECKING:  #385 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #385 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        if not _coconut_match_check_8:  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #387 (line in Coconut source)
                e = _coconut_sentinel  #387 (line in Coconut source)
            if _coconut_match_args_len == 1:  #387 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #387 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Left):  #387 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Left, 'Left', 1)  # type: _coconut.matched_fields  #387 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #387 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_32[0]  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_8 = True  #387 (line in Coconut source)
            if _coconut_match_check_8:  #387 (line in Coconut source)
                e = _coconut_match_set_name_e  #387 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseExceptionWith)(e)  #387 (line in Coconut source)

        if not _coconut_match_check_8:  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #388 (line in Coconut source)
            if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                    _coconut_match_check_8 = True  #388 (line in Coconut source)
            if _coconut_match_check_8:  #388 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseNormal)()  #388 (line in Coconut source)



        if _coconut_match_check_8 is False:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _why:', _coconut_match_args)  #385 (line in Coconut source)




if TYPE_CHECKING:  #391 (line in Coconut source)
    @_coconut_tco  #391 (line in Coconut source)
    def _reraise(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #391 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    @_coconut_tco  #391 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'})  #392 (line in Coconut source)
    def _reraise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #391 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #391 (line in Coconut source)

        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #391 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
        if not _coconut_match_check_9:  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #393 (line in Coconut source)
                e = _coconut_sentinel  #393 (line in Coconut source)
            if _coconut_match_args_len == 1:  #393 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left):  #393 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut.matched_fields  #393 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_34[0]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_9 = True  #393 (line in Coconut source)
            if _coconut_match_check_9:  #393 (line in Coconut source)
                e = _coconut_match_set_name_e  #393 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(e)  #393 (line in Coconut source)

        if not _coconut_match_check_9:  #394 (line in Coconut source)
            if TYPE_CHECKING:  #394 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #394 (line in Coconut source)
            if _coconut_match_args_len == 1:  #394 (line in Coconut source)
                if not _coconut_match_kwargs:  #394 (line in Coconut source)
                    _coconut_match_check_9 = True  #394 (line in Coconut source)
            if _coconut_match_check_9:  #394 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #394 (line in Coconut source)



        if _coconut_match_check_9 is False:  #391 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reraise:', _coconut_match_args)  #391 (line in Coconut source)




__all__ = [  #397 (line in Coconut source)
    "InternalState",  #398 (line in Coconut source)
    "ReleaseMap",  #399 (line in Coconut source)
    "ReleaseKey",  #400 (line in Coconut source)
    "InvalidAccess",  #401 (line in Coconut source)
    "ResourceCleanupException",  #402 (line in Coconut source)
    "ResourceT",  #403 (line in Coconut source)
    "ResIO",  #404 (line in Coconut source)
    "asResourceT",  #405 (line in Coconut source)
    "withInternalState",  #406 (line in Coconut source)
    "getInternalState",  #407 (line in Coconut source)
    "runInternalState",  #408 (line in Coconut source)
    "createInternalState",  #409 (line in Coconut source)
    "closeInternalState",  #410 (line in Coconut source)
    "runResourceT",  #411 (line in Coconut source)
    "runResourceTChecked",  #412 (line in Coconut source)
    "transResourceT",  #413 (line in Coconut source)
    "joinResourceT",  #414 (line in Coconut source)
    "mapResourceT",  #415 (line in Coconut source)
    "liftResourceT",  #416 (line in Coconut source)
    "allocate",  #417 (line in Coconut source)
    "allocate_",  #418 (line in Coconut source)
    "register",  #419 (line in Coconut source)
    "release",  #420 (line in Coconut source)
    "unprotect",  #421 (line in Coconut source)
    "resourceMask",  #422 (line in Coconut source)
    "resourceForkWith",  #423 (line in Coconut source)
    "resourceForkIO"]  #424 (line in Coconut source)
