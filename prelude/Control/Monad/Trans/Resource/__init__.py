#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2981288

# Compiled with Coconut version 3.4.0-post_dev14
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
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
        super().__init__("Control.Monad.Trans.Resource.{_coconut_format_0}: The mutable state is being accessed after cleanup.".format(_coconut_format_0=(functionName)))  #58 (line in Coconut source)
        self.functionName = functionName  # NOQA (an exception's own fields)  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's own fields)  #61 (line in Coconut source)

class ResourceCleanupException(Exception):  #64 (line in Coconut source)
    """
    data ResourceCleanupException
    -- something failed while it was being freed: the exception that ended the
    --  ResourceT, if there was one, the first failure, and any others
    """  #69 (line in Coconut source)

    def __init__(self, rceOriginalException: Maybe[BaseException], rceFirstCleanupException: BaseException, rceOtherCleanupExceptions: T.List[BaseException],) -> None:  #71 (line in Coconut source)
        super().__init__(rceOriginalException, rceFirstCleanupException, rceOtherCleanupExceptions)  #77 (line in Coconut source)
        self.rceOriginalException = rceOriginalException  # NOQA (an exception's own fields)  #78 (line in Coconut source)
        self.rceFirstCleanupException = rceFirstCleanupException  # NOQA  #79 (line in Coconut source)
        self.rceOtherCleanupExceptions = rceOtherCleanupExceptions  # NOQA  #80 (line in Coconut source)


# ResourceT:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA  #80 (line in Coconut source)

class ResourceT(_coconut.typing.NamedTuple("ResourceT", [("reader", 'ReaderT')]), Monadic[T.Any]):  #86 (line in Coconut source)
    """
    newtype ResourceT m a
    -- a Monad, MonadTrans, MonadIO, and Alternative; get, ask, catch, etc.
    --  work in it if they do in m
    """  #91 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('reader',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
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
    def __pure__(x: T.Any) -> ResourceT:  #93 (line in Coconut source)
        return ResourceT(ReaderT.__pure__(x))  #93 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> ResourceT:  #95 (line in Coconut source)
        return ResourceT(self.reader.__fmap__(func))  #95 (line in Coconut source)


    def __bind__(self, func: T.Any) -> ResourceT:  #97 (line in Coconut source)
        return ResourceT(self.reader.__bind__(lambda x: asResourceT(func(x)).reader))  #97 (line in Coconut source)


    @staticmethod  #99 (line in Coconut source)
    def __fail__(msg: str) -> ResourceT:  #100 (line in Coconut source)
        return ResourceT(ReaderT.__fail__(msg))  #100 (line in Coconut source)


    @staticmethod  #102 (line in Coconut source)
    def __empty__() -> ResourceT:  #103 (line in Coconut source)
        return ResourceT(ReaderT.__empty__())  #103 (line in Coconut source)


    def __alt__(self, other: ResourceT) -> ResourceT:  #105 (line in Coconut source)
        return ResourceT(self.reader.__alt__(other.reader))  #105 (line in Coconut source)


    @staticmethod  #107 (line in Coconut source)
    def __lift__(m: T.Any) -> ResourceT:  #108 (line in Coconut source)
        return ResourceT(ReaderT.__lift__(m))  #108 (line in Coconut source)


    @staticmethod  #110 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ResourceT:  #111 (line in Coconut source)
        return ResourceT(ReaderT.__liftIO__(io))  #111 (line in Coconut source)


    @staticmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __liftResourceT__(m: T.Any) -> ResourceT:  #114 (line in Coconut source)
        return _coconut_tail_call_of(transResourceT)(liftIO, m)  #114 (line in Coconut source)


    @staticmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __controlT__(func: T.Any) -> ResourceT:  #117 (line in Coconut source)
        return _coconut_tail_call_of(withInternalState)(lambda state: func(_coconut_complex_partial(runInternalState, {1: state}, 2, ())))  #117 (line in Coconut source)


    @staticmethod  #119 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #120 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #120 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ResourceT:  #122 (line in Coconut source)
        return _coconut_tail_call_of(transResourceT)(nat, self)  #122 (line in Coconut source)


    def __repr__(self) -> str:  #124 (line in Coconut source)
        return "<ResourceT>"  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #124 (line in Coconut source)

ResIO = ResourceT  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def asResourceT(m: T.Any) -> ResourceT:  #130 (line in Coconut source)
    """
    asResourceT :: ResourceT m a -> ResourceT m a
    -- resolves placeholders like pure(x), lift(m), and allocate(...) to ResourceT
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullResourceT)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asResourceT)  #130 (line in Coconut source)


_nullResourceT: ResourceT = ResourceT.__pure__(None)  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


def withInternalState(func: _coconut.typing.Callable[[InternalState], T.Any]) -> ResourceT:  #141 (line in Coconut source)
    """
    withInternalState :: (InternalState -> m a) -> ResourceT m a
    """  #144 (line in Coconut source)
    return ResourceT(ReaderT(func))  #145 (line in Coconut source)


#: getInternalState :: Monad m => ResourceT m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withInternalState)  #141 (line in Coconut source)


getInternalState: ResourceT = withInternalState(pure)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def runInternalState(m: T.Any, state: InternalState) -> T.Any:  #152 (line in Coconut source)
    """
    runInternalState :: ResourceT m a -> InternalState -> m a
    -- runs m with resources that something else frees (closeInternalState)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asResourceT(m).reader, state)  #157 (line in Coconut source)


#: createInternalState :: MonadIO m => m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInternalState)  #152 (line in Coconut source)


createInternalState: T.Any = liftIO(newIORef(_Open(0, 1, frozendict())))  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def closeInternalState(state: InternalState) -> T.Any:  #164 (line in Coconut source)
    """
    closeInternalState :: MonadIO m => InternalState -> m ()
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_release_all(ReleaseNormal(), state).__fmap__(const(())))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeInternalState)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def runResourceT(m: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    runResourceT :: MonadUnliftIO m => ResourceT m a -> m a
    -- runs m, and then frees everything that it allocated, newest first (or,
    --  if m forked threads with resourceForkIO, once they've all ended). m can
    --  be in any stack of transformers over IO.
    """  #177 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            restore = run = state = _coconut.typing.cast(_coconut.typing.Any, None)  #178 (line in Coconut source)
        else:  #178 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #178 (line in Coconut source)
            except _coconut.NameError: pass  #178 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #178 (line in Coconut source)
            except _coconut.NameError: pass  #178 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #178 (line in Coconut source)
            except _coconut.NameError: pass  #178 (line in Coconut source)
        @_coconut_tco  #178 (line in Coconut source)
        def _coconut_lambda_0(e: BaseException):  #178 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(_release_checked(Just(e), state), throwIO(e))  #178 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"BaseException": lambda: BaseException})  #178 (line in Coconut source)



        return _coconut_lambda_0  #183 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: (bind)(createInternalState, (lambda state: mask(lambda restore: (catch(restore(run(runInternalState(m, state))), _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: run, lambda: state, )))).__bind__(lambda result: (seqM)(_release_checked(nothing, state), pure(result))))))))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResourceT)  #171 (line in Coconut source)


runResourceTChecked = runResourceT  #185 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def transResourceT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ResourceT:  #188 (line in Coconut source)
    """
    transResourceT :: (m a -> n b) -> ResourceT m a -> ResourceT n b
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: func(runInternalState(m, state)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transResourceT)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def joinResourceT(m: T.Any) -> ResourceT:  #195 (line in Coconut source)
    """
    joinResourceT :: ResourceT (ResourceT m) a -> ResourceT m a
    -- the resources of both layers are freed together
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: runInternalState(runInternalState(m, state), state))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinResourceT)  #195 (line in Coconut source)


mapResourceT = transResourceT  #203 (line in Coconut source)


# Allocating and releasing, which any monad over a ResourceT can do:


if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _liftResourceT_at(m: T.Any, example: T.Any) -> T.Any:  #209 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('0 m, example', {"m": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #210 (line in Coconut source)
    def _liftResourceT_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #209 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #209 (line in Coconut source)
        if not _coconut_match_check_0:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #211 (line in Coconut source)
                m = _coconut_sentinel  #211 (line in Coconut source)
                example = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #211 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #211 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0  #211 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                m = _coconut_match_set_name_m  #211 (line in Coconut source)
                example = _coconut_match_set_name_example  #211 (line in Coconut source)
                if (defines)(example, "__liftResourceT__"):  #211 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__liftResourceT__"))(m)  #211 (line in Coconut source)
                else:  #211 (line in Coconut source)
                    _coconut_match_check_0 = False  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #212 (line in Coconut source)
                m = _coconut_sentinel  #212 (line in Coconut source)
                example = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #212 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #212 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #212 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                m = _coconut_match_set_name_m  #212 (line in Coconut source)
                example = _coconut_match_set_name_example  #212 (line in Coconut source)
                if (defines)(example, "__lift__"):  #212 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(liftResourceT(m))  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut_match_check_0 = False  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #213 (line in Coconut source)
                example = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #213 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                example = _coconut_match_set_name_example  #213 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadResource", example)  #213 (line in Coconut source)



        if _coconut_match_check_0 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _liftResourceT_at:', _coconut_match_args)  #209 (line in Coconut source)




@_coconut_tco  #216 (line in Coconut source)
def liftResourceT(m: T.Any) -> T.Any:  #216 (line in Coconut source)
    """
    liftResourceT :: MonadResource m => ResourceT IO a -> m a
    -- in any transformer over a ResourceT over IO, or a monad with a static
    --  __liftResourceT__ method
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("liftResourceT", _coconut_partial(_liftResourceT_at, m))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftResourceT)  #216 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def allocate(acquire: IO[T.Any], free: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> T.Any:  #225 (line in Coconut source)
    """
    allocate :: MonadResource m => IO a -> (a -> IO ()) -> m (ReleaseKey, a)
    -- runs acquire, and free at the end of the ResourceT, or once it's
    --  released with the key
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: (mask_(acquire.__bind__(lambda x: _register(state, lambda _: free(x)).__fmap__(lambda key: (key, x)))))))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate)  #225 (line in Coconut source)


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
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #246 (line in Coconut source)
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
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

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
                    raise _coconut_FunctionMatchError('resource.run(restore).__bind__(def ((x, free)) => _register(state, free).__fmap__(key => (key, x)))', _coconut_match_args)  #246 (line in Coconut source)
                return _coconut_tail_call_of(_register(state, free).__fmap__)(lambda key: (key, x))  #246 (line in Coconut source)

        return _coconut_lambda_1  #246 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: mask(lambda restore: (resource.run(restore).__bind__(((lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: state, )))))))))  #246 (line in Coconut source)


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

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #267 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(releasing: Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]) -> None:  #267 (line in Coconut source)
        if _coconut.isinstance(releasing, Just) or _coconut.isinstance(releasing, Nothing):  #267 (line in Coconut source)
            pass  #267 (line in Coconut source)
        else:  #267 (line in Coconut source)
            _coconut.match_must_be_total(releasing)  #267 (line in Coconut source)

else:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    @_coconut_match_params('1 releasing', {"releasing": 'Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]', "return": 'IO[Unit]'})  #268 (line in Coconut source)
    def _free_now(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #267 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
        if not _coconut_match_check_2:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_set_name_free = _coconut_sentinel  #269 (line in Coconut source)
                free = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #269 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  #269 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut_match_temp_7[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_2 = True  #269 (line in Coconut source)
            if _coconut_match_check_2:  #269 (line in Coconut source)
                free = _coconut_match_set_name_free  #269 (line in Coconut source)

                return _coconut_tail_call_of(free(ReleaseEarly()).__fmap__)(const(()))  #269 (line in Coconut source)

        if not _coconut_match_check_2:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #270 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  #270 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_2 = True  #270 (line in Coconut source)
            if _coconut_match_check_2:  #270 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #270 (line in Coconut source)



        if _coconut_match_check_2 is False:  #267 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _free_now:', _coconut_match_args)  #267 (line in Coconut source)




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
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: mask(lambda restore: runInternalState(body(_coconut_partial(transResourceT, restore)), state))))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceMask)  #281 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def resourceForkWith(fork: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]], m: T.Any) -> ResourceT:  #289 (line in Coconut source)
    """
    resourceForkWith :: MonadUnliftIO m => (IO () -> IO a) -> ResourceT m () -> ResourceT m a
    -- resourceForkIO, with something other than forkIO
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: control(lambda run: mask(lambda restore: ((seqM)(_enter(state), fork(try_(restore(run(runInternalState(m, state))), BaseException).__bind__(lambda result: ((seqM)(_release_all(_why(result), state), _reraise(result))))).__bind__(lambda x: run(pure(x))))))))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkWith)  #289 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def resourceForkIO(m: T.Any) -> ResourceT:  #303 (line in Coconut source)
    """
    resourceForkIO :: MonadUnliftIO m => ResourceT m () -> ResourceT m ThreadId
    -- runs m in another thread, which shares this one's resources: they're
    --  freed once all of the threads that use them have ended
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(resourceForkWith)(forkIO, m)  #309 (line in Coconut source)


# How they work, in IO:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkIO)  #303 (line in Coconut source)


def _register(state: InternalState, free: _coconut.typing.Callable[[ReleaseType], IO[T.Any]]) -> IO[ReleaseKey]:  #315 (line in Coconut source)
    if TYPE_CHECKING:  #317 (line in Coconut source)
        def _coconut_where_registered_0(_coconut_where_releases_0: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, ReleaseKey]):  #317 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #317 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(_coconut_where_releases_0: ReleaseMap) -> None:  #317 (line in Coconut source)
            if _coconut.isinstance(_coconut_where_releases_0, _Open) or _coconut.isinstance(_coconut_where_releases_0, _Closed):  #317 (line in Coconut source)
                pass  #317 (line in Coconut source)
            else:  #317 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_where_releases_0)  #317 (line in Coconut source)

    else:  #317 (line in Coconut source)
        @_coconut_match_params('1 releases', {"_coconut_where_releases_0": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, ReleaseKey])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "ReleaseKey": lambda: ReleaseKey})  #317 (line in Coconut source)
        def _coconut_where_registered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #317 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #317 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
            if not _coconut_match_check_3:  #319 (line in Coconut source)
                if TYPE_CHECKING:  #319 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_sentinel  #319 (line in Coconut source)
                    _coconut_match_set_name_threads = _coconut_sentinel  #319 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_sentinel  #319 (line in Coconut source)
                    _coconut_where_key_0 = _coconut_sentinel  #319 (line in Coconut source)
                    _coconut_where_threads_0 = _coconut_sentinel  #319 (line in Coconut source)
                    _coconut_where_releases_0 = _coconut_sentinel  #319 (line in Coconut source)
                if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #319 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Open):  #319 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Open and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, _Open, '_Open', 3)  #319 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #319 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_11[0]  #319 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_11[1]  #319 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_11[2]  #319 (line in Coconut source)
                            if not _coconut_match_kwargs:  #319 (line in Coconut source)
                                _coconut_match_check_3 = True  #319 (line in Coconut source)
                if _coconut_match_check_3:  #319 (line in Coconut source)
                    _coconut_where_key_0 = _coconut_match_set_name_key  #319 (line in Coconut source)
                    _coconut_where_threads_0 = _coconut_match_set_name_threads  #319 (line in Coconut source)
                    _coconut_where_releases_0 = _coconut_match_set_name_releases  #319 (line in Coconut source)

                    return (_Open(_coconut_where_key_0 + 1, _coconut_where_threads_0, _coconut_where_releases_0 | {_coconut_where_key_0: free}), ReleaseKey(state, _coconut_where_key_0))  #320 (line in Coconut source)

            if not _coconut_match_check_3:  #321 (line in Coconut source)
                if TYPE_CHECKING:  #321 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #321 (line in Coconut source)
                if _coconut_match_args_len == 1:  #321 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #321 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, _Closed):  #321 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Closed and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _Closed, '_Closed', 0)  #321 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #321 (line in Coconut source)
                            if not _coconut_match_kwargs:  #321 (line in Coconut source)
                                _coconut_match_check_3 = True  #321 (line in Coconut source)
                if _coconut_match_check_3:  #321 (line in Coconut source)

                    raise InvalidAccess("register'")  #322 (line in Coconut source)



            if _coconut_match_check_3 is False:  #317 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def registered:', _coconut_match_args)  #317 (line in Coconut source)




    return atomicModifyIORef(state, _coconut_where_registered_0)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #315 (line in Coconut source)


def _unregister(key: ReleaseKey) -> IO[Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]:  #325 (line in Coconut source)
    if TYPE_CHECKING:  #327 (line in Coconut source)
        def _coconut_where_unregistered_0(_coconut_where_releases_1: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #327 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #327 (line in Coconut source)
    else:  #327 (line in Coconut source)
        @_coconut_match_params('0 releases', {"_coconut_where_releases_1": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "ReleaseType": lambda: ReleaseType, "IO": lambda: IO, "T": lambda: T})  #327 (line in Coconut source)
        def _coconut_where_unregistered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #327 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #327 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
            if not _coconut_match_check_4:  #329 (line in Coconut source)
                if TYPE_CHECKING:  #329 (line in Coconut source)
                    _coconut_match_set_name_next_key = _coconut_sentinel  #329 (line in Coconut source)
                    _coconut_match_set_name_threads = _coconut_sentinel  #329 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_sentinel  #329 (line in Coconut source)
                    _coconut_where_next_key_0 = _coconut_sentinel  #329 (line in Coconut source)
                    _coconut_where_threads_1 = _coconut_sentinel  #329 (line in Coconut source)
                    _coconut_where_releases_1 = _coconut_sentinel  #329 (line in Coconut source)
                if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _Open):  #329 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Open and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Open, '_Open', 3)  #329 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #329 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_15[0]  #329 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_15[1]  #329 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_15[2]  #329 (line in Coconut source)
                            if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                _coconut_match_check_4 = True  #329 (line in Coconut source)
                if _coconut_match_check_4:  #329 (line in Coconut source)
                    _coconut_where_next_key_0 = _coconut_match_set_name_next_key  #329 (line in Coconut source)
                    _coconut_where_threads_1 = _coconut_match_set_name_threads  #329 (line in Coconut source)
                    _coconut_where_releases_1 = _coconut_match_set_name_releases  #329 (line in Coconut source)
                    if key.key in _coconut_where_releases_1:  #329 (line in Coconut source)

                        return (_Open(_coconut_where_next_key_0, _coconut_where_threads_1, frozendict({k: free for k, free in _coconut_where_releases_1.items() if k != key.key})), Just(_coconut_where_releases_1[key.key]))  #330 (line in Coconut source)
                    else:  #329 (line in Coconut source)
                        _coconut_match_check_4 = False  #329 (line in Coconut source)

            if not _coconut_match_check_4:  #334 (line in Coconut source)
                if TYPE_CHECKING:  #334 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #334 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_sentinel  #334 (line in Coconut source)
                    _coconut_where_releases_1 = _coconut_sentinel  #334 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("_coconut_where_releases_1" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("_coconut_where_releases_1")  #334 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_match_temp_16  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_4 = True  #334 (line in Coconut source)
                if _coconut_match_check_4:  #334 (line in Coconut source)
                    _coconut_where_releases_1 = _coconut_match_set_name_releases  #334 (line in Coconut source)

                    return (_coconut_where_releases_1, nothing)  #334 (line in Coconut source)



            if _coconut_match_check_4 is False:  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unregistered:', _coconut_match_args)  #327 (line in Coconut source)




    return atomicModifyIORef(key.state, _coconut_where_unregistered_0)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregister)  #325 (line in Coconut source)


def _enter(state: InternalState) -> IO[Unit]:  #337 (line in Coconut source)
    """Counts another thread as using the resources."""  #338 (line in Coconut source)
    if TYPE_CHECKING:  #340 (line in Coconut source)
        def _coconut_where_entered_0(_coconut_where_releases_2: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Unit]):  #340 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #340 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(_coconut_where_releases_2: ReleaseMap) -> None:  #340 (line in Coconut source)
            if _coconut.isinstance(_coconut_where_releases_2, _Open) or _coconut.isinstance(_coconut_where_releases_2, _Closed):  #340 (line in Coconut source)
                pass  #340 (line in Coconut source)
            else:  #340 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_where_releases_2)  #340 (line in Coconut source)

    else:  #340 (line in Coconut source)
        @_coconut_match_params('1 releases', {"_coconut_where_releases_2": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Unit])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Unit": lambda: Unit})  #340 (line in Coconut source)
        def _coconut_where_entered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #340 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #340 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
            if not _coconut_match_check_5:  #342 (line in Coconut source)
                if TYPE_CHECKING:  #342 (line in Coconut source)
                    _coconut_match_set_name_next_key = _coconut_sentinel  #342 (line in Coconut source)
                    _coconut_match_set_name_threads = _coconut_sentinel  #342 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_sentinel  #342 (line in Coconut source)
                    _coconut_where_next_key_1 = _coconut_sentinel  #342 (line in Coconut source)
                    _coconut_where_threads_2 = _coconut_sentinel  #342 (line in Coconut source)
                    _coconut_where_releases_2 = _coconut_sentinel  #342 (line in Coconut source)
                if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #342 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Open):  #342 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Open and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Open, '_Open', 3)  #342 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #342 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_18[0]  #342 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_18[1]  #342 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_18[2]  #342 (line in Coconut source)
                            if not _coconut_match_kwargs:  #342 (line in Coconut source)
                                _coconut_match_check_5 = True  #342 (line in Coconut source)
                if _coconut_match_check_5:  #342 (line in Coconut source)
                    _coconut_where_next_key_1 = _coconut_match_set_name_next_key  #342 (line in Coconut source)
                    _coconut_where_threads_2 = _coconut_match_set_name_threads  #342 (line in Coconut source)
                    _coconut_where_releases_2 = _coconut_match_set_name_releases  #342 (line in Coconut source)

                    return (_Open(_coconut_where_next_key_1, _coconut_where_threads_2 + 1, _coconut_where_releases_2), ())  #342 (line in Coconut source)

            if not _coconut_match_check_5:  #343 (line in Coconut source)
                if TYPE_CHECKING:  #343 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #343 (line in Coconut source)
                if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #343 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Closed):  #343 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Closed and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _Closed, '_Closed', 0)  #343 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #343 (line in Coconut source)
                            if not _coconut_match_kwargs:  #343 (line in Coconut source)
                                _coconut_match_check_5 = True  #343 (line in Coconut source)
                if _coconut_match_check_5:  #343 (line in Coconut source)

                    raise InvalidAccess("stateAlloc")  #344 (line in Coconut source)



            if _coconut_match_check_5 is False:  #340 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def entered:', _coconut_match_args)  #340 (line in Coconut source)




    return atomicModifyIORef(state, _coconut_where_entered_0)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enter)  #337 (line in Coconut source)


if TYPE_CHECKING:  #347 (line in Coconut source)
    def _left(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #347 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #347 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #347 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(releases: ReleaseMap) -> None:  #347 (line in Coconut source)
        if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #347 (line in Coconut source)
            pass  #347 (line in Coconut source)
        else:  #347 (line in Coconut source)
            _coconut.match_must_be_total(releases)  #347 (line in Coconut source)

else:  #347 (line in Coconut source)
    @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'})  #347 (line in Coconut source)
    def _left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #347 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #347 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        if not _coconut_match_check_6:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_match_set_name_releases = _coconut_sentinel  #350 (line in Coconut source)
                releases = _coconut_sentinel  #350 (line in Coconut source)
            if _coconut_match_args_len == 1:  #350 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _Open):  #350 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Open and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, _Open, '_Open', 3)  #350 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[1] == 1):  #350 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_22[2]  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_6 = True  #350 (line in Coconut source)
            if _coconut_match_check_6:  #350 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #350 (line in Coconut source)

                return (_Closed(), [releases[key] for key in sorted(releases, reverse=True)])  #350 (line in Coconut source)

        if not _coconut_match_check_6:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #351 (line in Coconut source)
                _coconut_match_set_name_next_key = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_threads = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_releases = _coconut_sentinel  #351 (line in Coconut source)
                next_key = _coconut_sentinel  #351 (line in Coconut source)
                threads = _coconut_sentinel  #351 (line in Coconut source)
                releases = _coconut_sentinel  #351 (line in Coconut source)
            if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Open):  #351 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Open and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, _Open, '_Open', 3)  #351 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #351 (line in Coconut source)
                        _coconut_match_set_name_next_key = _coconut_match_temp_24[0]  #351 (line in Coconut source)
                        _coconut_match_set_name_threads = _coconut_match_temp_24[1]  #351 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_24[2]  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_6 = True  #351 (line in Coconut source)
            if _coconut_match_check_6:  #351 (line in Coconut source)
                next_key = _coconut_match_set_name_next_key  #351 (line in Coconut source)
                threads = _coconut_match_set_name_threads  #351 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #351 (line in Coconut source)

                return (_Open(next_key, threads - 1, releases), [])  #351 (line in Coconut source)

        if not _coconut_match_check_6:  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #352 (line in Coconut source)
            if _coconut_match_args_len == 1:  #352 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #352 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Closed):  #352 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Closed and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, _Closed, '_Closed', 0)  #352 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #352 (line in Coconut source)
                        if not _coconut_match_kwargs:  #352 (line in Coconut source)
                            _coconut_match_check_6 = True  #352 (line in Coconut source)
            if _coconut_match_check_6:  #352 (line in Coconut source)

                raise InvalidAccess("stateCleanup")  #353 (line in Coconut source)



        if _coconut_match_check_6 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _left:', _coconut_match_args)  #347 (line in Coconut source)




@_coconut_tco  #356 (line in Coconut source)
def _release_all(why: ReleaseType, state: InternalState) -> IO[T.List[BaseException]]:  #356 (line in Coconut source)
    """Frees everything, if no other thread is using it, and gives the exceptions that that raised."""  #357 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(atomicModifyIORef(state, _left).__bind__(lambda frees: (IO(lambda: [e for free in frees for e in _failures(free(why))]))))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_all)  #356 (line in Coconut source)


def _failures(free: IO[T.Any]) -> T.List[BaseException]:  #363 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(try_(free, BaseException))  #364 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #365 (line in Coconut source)
    if TYPE_CHECKING:  #365 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #365 (line in Coconut source)
        e = _coconut_sentinel  #365 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #365 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  #365 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #365 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_27[0]  #365 (line in Coconut source)
            _coconut_case_match_check_0 = True  #365 (line in Coconut source)
    if _coconut_case_match_check_0:  #365 (line in Coconut source)
        e = _coconut_match_set_name_e  #365 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #365 (line in Coconut source)
        return [e,]  #365 (line in Coconut source)
    return []  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failures)  #363 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _release_checked(original: Maybe[BaseException], state: InternalState) -> IO[Unit]:  #369 (line in Coconut source)
    """_release_all, but raises a ResourceCleanupException if something couldn't be freed."""  #370 (line in Coconut source)
    return _coconut_tail_call_of(_release_all(maybe(ReleaseNormal(), ReleaseExceptionWith, original), state).__bind__)(_coconut_partial(_raise_failures, original))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_checked)  #369 (line in Coconut source)


if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def _raise_failures(original: Maybe[BaseException], failures: T.List[BaseException]) -> IO[Unit]:  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('2 original, failures', {"original": 'Maybe[BaseException]', "failures": 'T.List[BaseException]', "return": 'IO[Unit]'})  #375 (line in Coconut source)
    def _raise_failures(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #374 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        if not _coconut_match_check_7:  #376 (line in Coconut source)
            if _coconut_match_args_len == 2:  #376 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #376 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #376 (line in Coconut source)
                    if not _coconut_match_kwargs:  #376 (line in Coconut source)
                        _coconut_match_check_7 = True  #376 (line in Coconut source)
            if _coconut_match_check_7:  #376 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #376 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _raise_failures:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #376 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #376 (line in Coconut source)

        if not _coconut_match_check_7:  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                _coconut_match_set_name_original = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_es = _coconut_sentinel  #377 (line in Coconut source)
                original = _coconut_sentinel  #377 (line in Coconut source)
                e = _coconut_sentinel  #377 (line in Coconut source)
                es = _coconut_sentinel  #377 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("original" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                _coconut_match_set_name_original = _coconut_match_args[0]  #377 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #377 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #377 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_29[0]  #377 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_29[1:])  #377 (line in Coconut source)
                    _coconut_match_set_name_es = _coconut_match_temp_30  #377 (line in Coconut source)
                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                        _coconut_match_check_7 = True  #377 (line in Coconut source)
            if _coconut_match_check_7:  #377 (line in Coconut source)
                original = _coconut_match_set_name_original  #377 (line in Coconut source)
                e = _coconut_match_set_name_e  #377 (line in Coconut source)
                es = _coconut_match_set_name_es  #377 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #377 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _raise_failures:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #377 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ResourceCleanupException(original, e, es))  #377 (line in Coconut source)


# For the result of a thread's action:



        if _coconut_match_check_7 is False:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _raise_failures:', _coconut_match_args)  #374 (line in Coconut source)




if TYPE_CHECKING:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    def _why(result: Either[BaseException, T.Any]) -> ReleaseType:  #383 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #383 (line in Coconut source)
else:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'ReleaseType'})  #384 (line in Coconut source)
    def _why(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #383 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #383 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #383 (line in Coconut source)

        if TYPE_CHECKING:  #383 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #383 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #383 (line in Coconut source)
        if not _coconut_match_check_8:  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #385 (line in Coconut source)
                e = _coconut_sentinel  #385 (line in Coconut source)
            if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Left):  #385 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Left, 'Left', 1)  #385 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_32[0]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_8 = True  #385 (line in Coconut source)
            if _coconut_match_check_8:  #385 (line in Coconut source)
                e = _coconut_match_set_name_e  #385 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseExceptionWith)(e)  #385 (line in Coconut source)

        if not _coconut_match_check_8:  #386 (line in Coconut source)
            if TYPE_CHECKING:  #386 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #386 (line in Coconut source)
            if _coconut_match_args_len == 1:  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_8 = True  #386 (line in Coconut source)
            if _coconut_match_check_8:  #386 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseNormal)()  #386 (line in Coconut source)



        if _coconut_match_check_8 is False:  #383 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _why:', _coconut_match_args)  #383 (line in Coconut source)




if TYPE_CHECKING:  #389 (line in Coconut source)
    @_coconut_tco  #389 (line in Coconut source)
    def _reraise(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #389 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #389 (line in Coconut source)
else:  #389 (line in Coconut source)
    @_coconut_tco  #389 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'})  #390 (line in Coconut source)
    def _reraise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #389 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #389 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #389 (line in Coconut source)

        if TYPE_CHECKING:  #389 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #389 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #389 (line in Coconut source)
        if not _coconut_match_check_9:  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #391 (line in Coconut source)
                e = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut_match_args_len == 1:  #391 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left):  #391 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  #391 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #391 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_34[0]  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_9 = True  #391 (line in Coconut source)
            if _coconut_match_check_9:  #391 (line in Coconut source)
                e = _coconut_match_set_name_e  #391 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(e)  #391 (line in Coconut source)

        if not _coconut_match_check_9:  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #392 (line in Coconut source)
            if _coconut_match_args_len == 1:  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_9 = True  #392 (line in Coconut source)
            if _coconut_match_check_9:  #392 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #392 (line in Coconut source)



        if _coconut_match_check_9 is False:  #389 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reraise:', _coconut_match_args)  #389 (line in Coconut source)




__all__ = ["InternalState", "ReleaseMap", "ReleaseKey", "InvalidAccess", "ResourceCleanupException", "ResourceT", "ResIO", "asResourceT", "withInternalState", "getInternalState", "runInternalState", "createInternalState", "closeInternalState", "runResourceT", "runResourceTChecked", "transResourceT", "joinResourceT", "mapResourceT", "liftResourceT", "allocate", "allocate_", "register", "release", "unprotect", "resourceMask", "resourceForkWith", "resourceForkIO"]  #395 (line in Coconut source)
