#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2f0d65e

# Compiled with Coconut version 3.4.0-post_dev113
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
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_ReleaseMap = _coconut.class_named(_coconut_py_str('ReleaseMap'))(_coconut_union_ReleaseMap)  #50 (line in Coconut source)
class _Open(_coconut_union_ReleaseMap, _coconut.NamedTuple("_Open", [("next_key", 'int'), ("threads", 'int'), ("releases", 'T.Mapping[int, _coconut.typing.Callable[[ReleaseType], IO[T.Any]]]')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('next_key', 'threads', 'releases')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        next_key: int  #53 (line in Coconut source)
        threads: int  #53 (line in Coconut source)
        releases: T.Mapping[int, _coconut.typing.Callable[[ReleaseType], IO[T.Any]]]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (next_key, threads, releases,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('next_key', 'threads', 'releases'))  #53 (line in Coconut source)

class _Closed(_coconut_union_ReleaseMap, _coconut.collections.namedtuple("_Closed", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    ReleaseMap: _coconut.typing.TypeAlias = _Open | _Closed  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_ReleaseMap.__union_variants__ = (_Open, _Closed)  #50 (line in Coconut source)
    _coconut_union_ReleaseMap.__union__ = _coconut_union_ReleaseMap  #50 (line in Coconut source)
    ReleaseMap = _coconut_union_ReleaseMap  #50 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    InternalState = _coconut.TypeAliasType("InternalState", 'IORef[ReleaseMap]')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    InternalState = _coconut_type_alias('InternalState', 'IORef[ReleaseMap]', _coconut.globals())  #62 (line in Coconut source)



class ReleaseKey(_coconut.NamedTuple("ReleaseKey", [("state", 'InternalState'), ("key", 'int')])):  #65 (line in Coconut source)
    """
    data ReleaseKey
    -- what release frees
    """  #69 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('state', 'key')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        state: InternalState  #65 (line in Coconut source)
        key: int  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, key,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

    def __repr__(self) -> str:  #70 (line in Coconut source)
        return "<ReleaseKey>"  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'key'))  #70 (line in Coconut source)

class InvalidAccess(Exception):  #73 (line in Coconut source)
    """
    newtype InvalidAccess = InvalidAccess {functionName :: String}
    -- a resource was allocated after its ResourceT ended
    """  #77 (line in Coconut source)

    def __init__(self, functionName: str) -> None:  #79 (line in Coconut source)
        super().__init__(  #80 (line in Coconut source)
            f"Control.Monad.Trans.Resource.{functionName}: The mutable state is being accessed after cleanup.")  #81 (line in Coconut source)
        self.functionName = functionName  # NOQA (an exception's own fields)  #83 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's own fields)  #83 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's own fields)  #83 (line in Coconut source)

class ResourceCleanupException(Exception):  #86 (line in Coconut source)
    """
    data ResourceCleanupException
    -- something failed while it was being freed: the exception that ended the
    --  ResourceT, if there was one, the first failure, and any others
    """  #91 (line in Coconut source)

    def __init__(  #93 (line in Coconut source)
        self,  #94 (line in Coconut source)
        rceOriginalException: Maybe[BaseException],  #95 (line in Coconut source)
        rceFirstCleanupException: BaseException,  #96 (line in Coconut source)
        rceOtherCleanupExceptions: T.List[BaseException]  #97 (line in Coconut source)
        ) -> None:  #98 (line in Coconut source)
        super().__init__(  #99 (line in Coconut source)
            rceOriginalException, rceFirstCleanupException, rceOtherCleanupExceptions)  #100 (line in Coconut source)
        self.rceOriginalException = rceOriginalException  # NOQA (an exception's own fields)  #102 (line in Coconut source)
        self.rceFirstCleanupException = rceFirstCleanupException  # NOQA  #103 (line in Coconut source)
        self.rceOtherCleanupExceptions = rceOtherCleanupExceptions  # NOQA  #104 (line in Coconut source)


    # ResourceT:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA  #104 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA  #104 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #110 (line in Coconut source)
if TYPE_CHECKING:  #110 (line in Coconut source)
    class _coconut_data_fields_ResourceT(_coconut.typing.Tuple['ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #110 (line in Coconut source)
        __match_args__ = ('reader',)  #110 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #110 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #110 (line in Coconut source)
        @_coconut.property  #110 (line in Coconut source)
        def reader(self) -> 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    class _coconut_data_fields_ResourceT(_coconut.NamedTuple("ResourceT", [("reader", 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #110 (line in Coconut source)
        __slots__ = ()  #110 (line in Coconut source)
class ResourceT(_coconut_data_fields_ResourceT[_coconut_typevar_M_0, _coconut_typevar_A_0], TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #110 (line in Coconut source)
    """
    newtype ResourceT m a
    -- a Monad, MonadTrans, MonadIO, and Alternative; get, ask, catch, etc.
    --  work in it if they do in m
    """  #115 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('reader',)  #110 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #110 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #110 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        reader: ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)

    @staticmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __liftResourceT__(m: T.Any) -> ResourceT:  #117 (line in Coconut source)
        return _coconut_tail_call_of(transResourceT)(liftIO, m)  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #117 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #120 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    ResIO = _coconut.TypeAliasType("ResIO", 'ResourceT[IO, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    ResIO = _coconut_type_alias('ResIO', 'ResourceT[IO, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #120 (line in Coconut source)



@_coconut_tco  #123 (line in Coconut source)
def asResourceT(m: T.Any) -> ResourceT:  #123 (line in Coconut source)
    """
    asResourceT :: ResourceT m a -> ResourceT m a
    -- resolves placeholders like pure(x), lift(m), and allocate(...) to ResourceT
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullResourceT)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asResourceT)  #123 (line in Coconut source)


_nullResourceT: ResourceT = ResourceT.__pure__(None)  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


def withInternalState(func: _coconut.typing.Callable[[InternalState], T.Any]) -> ResourceT:  #134 (line in Coconut source)
    """
    withInternalState :: (InternalState -> m a) -> ResourceT m a
    """  #137 (line in Coconut source)
    return ResourceT(ReaderT(func))  #138 (line in Coconut source)


#: getInternalState :: Monad m => ResourceT m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withInternalState)  #134 (line in Coconut source)


getInternalState: ResourceT = withInternalState(pure)  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def runInternalState(m: T.Any, state: InternalState) -> T.Any:  #145 (line in Coconut source)
    """
    runInternalState :: ResourceT m a -> InternalState -> m a
    -- runs m with resources that something else frees (closeInternalState)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asResourceT(m).reader, state)  #150 (line in Coconut source)


#: createInternalState :: MonadIO m => m InternalState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInternalState)  #145 (line in Coconut source)


createInternalState: T.Any = liftIO(newIORef(_Open(0, 1, frozendict())))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def closeInternalState(state: InternalState) -> T.Any:  #157 (line in Coconut source)
    """
    closeInternalState :: MonadIO m => InternalState -> m ()
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_release_all(ReleaseNormal(), state).__fmap__(const(())))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeInternalState)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def runResourceT(m: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    runResourceT :: MonadUnliftIO m => ResourceT m a -> m a
    -- runs m, and then frees everything that it allocated, newest first (or,
    --  if m forked threads with resourceForkIO, once they've all ended). m can
    --  be in any stack of transformers over IO.
    """  #170 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            restore = run = state = _coconut.typing.cast(_coconut.typing.Any, None)  #171 (line in Coconut source)
        else:  #171 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
        @_coconut_tco  #171 (line in Coconut source)
        def _coconut_lambda_0(e: BaseException):  #172 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(_release_checked(Just(e), state), throwIO(e))  #173 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #171 (line in Coconut source)
            lambda: {"BaseException": lambda: BaseException})  #172 (line in Coconut source)




        return _coconut_lambda_0  #171 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: (bind)(createInternalState, (lambda state: mask(lambda restore: (  #171 (line in Coconut source)
        catch(restore(run(runInternalState(m, state))), _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: run  #172 (line in Coconut source)
            , lambda: state, ))  #173 (line in Coconut source)
        )).__bind__(lambda result: (seqM)(_release_checked(nothing, state), pure(result))))))))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResourceT)  #164 (line in Coconut source)


runResourceTChecked = runResourceT  #178 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def transResourceT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ResourceT:  #181 (line in Coconut source)
    """
    transResourceT :: (m a -> n b) -> ResourceT m a -> ResourceT n b
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: func(runInternalState(m, state)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transResourceT)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def joinResourceT(m: T.Any) -> ResourceT:  #188 (line in Coconut source)
    """
    joinResourceT :: ResourceT (ResourceT m) a -> ResourceT m a
    -- the resources of both layers are freed together
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: runInternalState(runInternalState(m, state), state))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinResourceT)  #188 (line in Coconut source)


mapResourceT = transResourceT  #196 (line in Coconut source)


# Allocating and releasing, which any monad over a ResourceT can do:


if TYPE_CHECKING:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _liftResourceT_at(m: T.Any, example: T.Any) -> T.Any:  #202 (line in Coconut source)

        _coconut_case_m_0 = m  #204 (line in Coconut source)
        _coconut_case_example_0 = example  #204 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__liftResourceT__"):  #206 (line in Coconut source)
            return method(_coconut_case_example_0, "__liftResourceT__")(_coconut_case_m_0)  #207 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #208 (line in Coconut source)
        _coconut_case_m_1 = m  #208 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #208 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(  #208 (line in Coconut source)
                liftResourceT(_coconut_case_m_1))  #209 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #211 (line in Coconut source)
        return noInstance("MonadResource", _coconut_case_example_2)  #211 (line in Coconut source)


else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('0 m, example', {"m": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #202 (line in Coconut source)
    def _liftResourceT_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #202 (line in Coconut source)
        if not _coconut_match_check_0:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #204 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #204 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0  #204 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                m = _coconut_match_set_name_m  #204 (line in Coconut source)
                example = _coconut_match_set_name_example  #204 (line in Coconut source)
                if (defines)(example, "__liftResourceT__"):  #206 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__liftResourceT__"))(m)  #207 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_check_0 = False  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #208 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #208 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #208 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_0 = True  #208 (line in Coconut source)
            if _coconut_match_check_0:  #208 (line in Coconut source)
                m = _coconut_match_set_name_m  #208 (line in Coconut source)
                example = _coconut_match_set_name_example  #208 (line in Coconut source)
                if (defines)(example, "__lift__"):  #208 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #208 (line in Coconut source)
                        liftResourceT(m))  #209 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_0 = False  #208 (line in Coconut source)

        if not _coconut_match_check_0:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #211 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                example = _coconut_match_set_name_example  #211 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadResource", example)  #211 (line in Coconut source)



        if _coconut_match_check_0 is False:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _liftResourceT_at', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)




@_coconut_tco  #214 (line in Coconut source)
def liftResourceT(m: T.Any) -> T.Any:  #214 (line in Coconut source)
    """
    liftResourceT :: MonadResource m => ResourceT IO a -> m a
    -- in any transformer over a ResourceT over IO, or a monad with a static
    --  __liftResourceT__ method
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("liftResourceT", _coconut_partial(_liftResourceT_at, m))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftResourceT)  #214 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def allocate(acquire: IO[T.Any], free: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> T.Any:  #223 (line in Coconut source)
    """
    allocate :: MonadResource m => IO a -> (a -> IO ()) -> m (ReleaseKey, a)
    -- runs acquire, and free at the end of the ResourceT, or once it's
    --  released with the key
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: (  #229 (line in Coconut source)
        mask_(  #230 (line in Coconut source)
            acquire.__bind__(  #231 (line in Coconut source)
                lambda x: _register(state, lambda _: free(x)).__fmap__(lambda key: (key, x)))))))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate)  #223 (line in Coconut source)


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
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #250 (line in Coconut source)
        else:  #248 (line in Coconut source)
            @_coconut_tco  #248 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #248 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)
                if TYPE_CHECKING:  #248 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #248 (line in Coconut source)
                    _coconut_match_set_name_free = _coconut_sentinel  #248 (line in Coconut source)
                    x = _coconut_sentinel  #248 (line in Coconut source)
                    free = _coconut_sentinel  #248 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #248 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #248 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #248 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5[0]  #248 (line in Coconut source)
                _coconut_match_set_name_free = _coconut_match_temp_5[1]  #248 (line in Coconut source)
                if _coconut_match_kwargs:  #248 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)
                x = _coconut_match_set_name_x  #248 (line in Coconut source)
                free = _coconut_match_set_name_free  #248 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #248 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, free))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)
                return _coconut_tail_call_of(_register(state, free).__fmap__)(lambda key: (key, x))  #250 (line in Coconut source)

        return _coconut_lambda_1  #248 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: mask(lambda restore: (  #248 (line in Coconut source)
        resource.run(restore).__bind__(  #249 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(_register(state, free).__fmap__(lambda key: (key, x))) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: state, )))))))))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allocate_type)  #246 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def register(action: IO[T.Any]) -> T.Any:  #255 (line in Coconut source)
    """
    register :: MonadResource m => IO () -> m ReleaseKey
    -- something to do at the end
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(withInternalState(lambda state: _register(state, const(action))))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(register)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def release(key: ReleaseKey) -> T.Any:  #263 (line in Coconut source)
    """
    release :: MonadIO m => ReleaseKey -> m ()
    -- frees something now, which does nothing if it's been freed already
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(mask_(_unregister(key).__bind__(_free_now)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #263 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def _free_now(releasing: Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]) -> IO[Unit]:  #271 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #271 (line in Coconut source)
            if _coconut.isinstance(releasing, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(releasing, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #271 (line in Coconut source)
                pass  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                _coconut.match_must_be_total(releasing)  #271 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        if _coconut.isinstance(releasing, Just):  #273 (line in Coconut source)
            free = _coconut.data_fields_tuple(_coconut.fields_of(Just)(releasing))[0]  #273 (line in Coconut source)
            return free(ReleaseEarly()).__fmap__(const(()))  #273 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #274 (line in Coconut source)
        if _coconut.is_instance(releasing, _coconut_case_instance_0):  #274 (line in Coconut source)
            return IO.__pure__(())  #274 (line in Coconut source)


        raise _coconut.NotImplementedError  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('1 releasing', {"releasing": 'Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]', "return": 'IO[Unit]'})  #271 (line in Coconut source)
    def _free_now(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        if not _coconut_match_check_1:  #273 (line in Coconut source)
            if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #273 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut_match_temp_7[0]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_1 = True  #273 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #273 (line in Coconut source)
                        _coconut_match_check_1 = None  #273 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)
                free = _coconut_match_set_name_free  #273 (line in Coconut source)

                return _coconut_tail_call_of(free(ReleaseEarly()).__fmap__)(const(()))  #273 (line in Coconut source)

        if not _coconut_match_check_1:  #274 (line in Coconut source)
            if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #274 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_1 = True  #274 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #274 (line in Coconut source)
                        _coconut_match_check_1 = None  #274 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #274 (line in Coconut source)
            if _coconut_match_check_1:  #274 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #274 (line in Coconut source)



        if not _coconut_match_check_1:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _free_now', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #271 (line in Coconut source)




@_coconut_tco  #277 (line in Coconut source)
def unprotect(key: ReleaseKey) -> T.Any:  #277 (line in Coconut source)
    """
    unprotect :: MonadIO m => ReleaseKey -> m (Maybe (IO ()))
    -- how to free something, which is now up to you
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_unregister(key).__fmap__(_coconut_lambda_partial(fmap, lambda free: free(ReleaseEarly()))))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unprotect)  #277 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def resourceMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #285 (line in Coconut source)
    """
    resourceMask :: MonadResource m => ((forall a. ResourceT IO a -> ResourceT IO a) -> ResourceT IO b) -> m b
    -- mask, for something that allocates
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(liftResourceT)(  #290 (line in Coconut source)
        withInternalState(  #291 (line in Coconut source)
            lambda state: mask(  #292 (line in Coconut source)
                lambda restore: runInternalState(body(_coconut_partial(transResourceT, restore)), state))))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceMask)  #285 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def resourceForkWith(fork: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]], m: T.Any) -> ResourceT:  #299 (line in Coconut source)
    """
    resourceForkWith :: MonadUnliftIO m => (IO () -> IO a) -> ResourceT m () -> ResourceT m a
    -- resourceForkIO, with something other than forkIO
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(withInternalState)(lambda state: control(lambda run: mask(lambda restore:  #304 (line in Coconut source)
        ((seqM)(_enter(state), fork(  #305 (line in Coconut source)
            try_(restore(run(runInternalState(m, state))), BaseException).__bind__(lambda result:  #306 (line in Coconut source)
                ((seqM)(_release_all(_why(result), state), _reraise(result))))  #307 (line in Coconut source)
        ).__bind__(lambda x: run(pure(x))))))))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkWith)  #299 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def resourceForkIO(m: T.Any) -> ResourceT:  #313 (line in Coconut source)
    """
    resourceForkIO :: MonadUnliftIO m => ResourceT m () -> ResourceT m ThreadId
    -- runs m in another thread, which shares this one's resources: they're
    --  freed once all of the threads that use them have ended
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(resourceForkWith)(forkIO, m)  #319 (line in Coconut source)


# How they work, in IO:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceForkIO)  #313 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def _register(state: InternalState, free: _coconut.typing.Callable[[ReleaseType], IO[T.Any]]) -> IO[ReleaseKey]:  #325 (line in Coconut source)
    if TYPE_CHECKING:  #327 (line in Coconut source)
        def _coconut_where_registered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, ReleaseKey]):  #327 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #327 (line in Coconut source)
                if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #327 (line in Coconut source)
                    pass  #327 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut.match_must_be_total(releases)  #327 (line in Coconut source)
            if _coconut.isinstance(releases, _Open):  #329 (line in Coconut source)
                key = releases.next_key  #329 (line in Coconut source)
                threads = releases.threads  #329 (line in Coconut source)
                _coconut_case_releases_0 = releases.releases  #329 (line in Coconut source)
                return (_Open(key + 1, threads, {**_coconut_case_releases_0, key: free}),  #330 (line in Coconut source)
                    ReleaseKey(state, key))  #331 (line in Coconut source)
            if _coconut.isinstance(releases, _Closed):  #333 (line in Coconut source)
                raise InvalidAccess("register'")  #334 (line in Coconut source)


            raise _coconut.NotImplementedError  #327 (line in Coconut source)
    else:  #327 (line in Coconut source)
        @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, ReleaseKey])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "ReleaseKey": lambda: ReleaseKey})  #327 (line in Coconut source)
        def _coconut_where_registered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #327 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
            if not _coconut_match_check_2:  #329 (line in Coconut source)
                if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Open):  #329 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Open and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, _Open, '_Open', 3)  #329 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #329 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_11[0]  #329 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_11[1]  #329 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_11[2]  #329 (line in Coconut source)
                            if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                _coconut_match_check_2 = True  #329 (line in Coconut source)
                if _coconut_match_check_2:  #329 (line in Coconut source)
                    key = _coconut_match_set_name_key  #329 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #329 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #329 (line in Coconut source)

                    return (_Open(key + 1, threads, {**releases, key: free}),  #330 (line in Coconut source)
                        ReleaseKey(state, key))  #331 (line in Coconut source)

            if not _coconut_match_check_2:  #333 (line in Coconut source)
                if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #333 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, _Closed):  #333 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Closed and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _Closed, '_Closed', 0)  #333 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #333 (line in Coconut source)
                            if not _coconut_match_kwargs:  #333 (line in Coconut source)
                                _coconut_match_check_2 = True  #333 (line in Coconut source)
                if _coconut_match_check_2:  #333 (line in Coconut source)

                    raise InvalidAccess("register'")  #334 (line in Coconut source)



            if _coconut_match_check_2 is False:  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def registered', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(state, _coconut_where_registered_0)  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #325 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _unregister(key: ReleaseKey) -> IO[Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]:  #337 (line in Coconut source)
    if TYPE_CHECKING:  #339 (line in Coconut source)
        def _coconut_where_unregistered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #339 (line in Coconut source)

            if _coconut.isinstance(releases, _Open):  #341 (line in Coconut source)
                next_key = releases.next_key  #341 (line in Coconut source)
                threads = releases.threads  #341 (line in Coconut source)
                _coconut_case_releases_1 = releases.releases  #341 (line in Coconut source)
                if key.key in _coconut_case_releases_1:  #341 (line in Coconut source)
                    return (_Open(  #342 (line in Coconut source)
                            next_key,  #343 (line in Coconut source)
                            threads,  #344 (line in Coconut source)
                            frozendict(  #345 (line in Coconut source)
                                {k: free for k, free in _coconut_case_releases_1.items() if k != key.key})),  #346 (line in Coconut source)
                        Just(_coconut_case_releases_1[key.key]))  #349 (line in Coconut source)
            return (releases, nothing)  #351 (line in Coconut source)


    else:  #339 (line in Coconut source)
        @_coconut_match_params('0 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Maybe[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "ReleaseType": lambda: ReleaseType, "IO": lambda: IO, "T": lambda: T})  #339 (line in Coconut source)
        def _coconut_where_unregistered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #339 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
            if not _coconut_match_check_3:  #341 (line in Coconut source)
                if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #341 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _Open):  #341 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Open and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Open, '_Open', 3)  #341 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #341 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_15[0]  #341 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_15[1]  #341 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_15[2]  #341 (line in Coconut source)
                            if not _coconut_match_kwargs:  #341 (line in Coconut source)
                                _coconut_match_check_3 = True  #341 (line in Coconut source)
                if _coconut_match_check_3:  #341 (line in Coconut source)
                    next_key = _coconut_match_set_name_next_key  #341 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #341 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #341 (line in Coconut source)
                    if key.key in releases:  #341 (line in Coconut source)

                        return (_Open(  #342 (line in Coconut source)
                                next_key,  #343 (line in Coconut source)
                                threads,  #344 (line in Coconut source)
                                frozendict(  #345 (line in Coconut source)
                                    {k: free for k, free in releases.items() if k != key.key})),  #346 (line in Coconut source)
                            Just(releases[key.key]))  #349 (line in Coconut source)
                    else:  #341 (line in Coconut source)
                        _coconut_match_check_3 = False  #341 (line in Coconut source)

            if not _coconut_match_check_3:  #351 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("releases" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("releases")  #351 (line in Coconut source)
                    _coconut_match_set_name_releases = _coconut_match_temp_16  #351 (line in Coconut source)
                    if not _coconut_match_kwargs:  #351 (line in Coconut source)
                        _coconut_match_check_3 = True  #351 (line in Coconut source)
                if _coconut_match_check_3:  #351 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #351 (line in Coconut source)

                    return (releases, nothing)  #351 (line in Coconut source)



            if _coconut_match_check_3 is False:  #339 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unregistered', _coconut_match_args, _coconut_match_kwargs)  #339 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(key.state, _coconut_where_unregistered_0)  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregister)  #337 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _enter(state: InternalState) -> IO[Unit]:  #354 (line in Coconut source)
    """Counts another thread as using the resources."""  #355 (line in Coconut source)
    if TYPE_CHECKING:  #357 (line in Coconut source)
        def _coconut_where_entered_0(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, Unit]):  #357 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #357 (line in Coconut source)
                if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #357 (line in Coconut source)
                    pass  #357 (line in Coconut source)
                else:  #357 (line in Coconut source)
                    _coconut.match_must_be_total(releases)  #357 (line in Coconut source)
            if _coconut.isinstance(releases, _Open):  #359 (line in Coconut source)
                next_key = releases.next_key  #359 (line in Coconut source)
                threads = releases.threads  #359 (line in Coconut source)
                _coconut_case_releases_2 = releases.releases  #359 (line in Coconut source)
                return (_Open(next_key, threads + 1, _coconut_case_releases_2), ())  #360 (line in Coconut source)
            if _coconut.isinstance(releases, _Closed):  #362 (line in Coconut source)
                raise InvalidAccess("stateAlloc")  #363 (line in Coconut source)


            raise _coconut.NotImplementedError  #357 (line in Coconut source)
    else:  #357 (line in Coconut source)
        @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, Unit])'}, closure={"ReleaseMap": lambda: ReleaseMap, "_coconut": lambda: _coconut, "Unit": lambda: Unit})  #357 (line in Coconut source)
        def _coconut_where_entered_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #357 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
            if not _coconut_match_check_4:  #359 (line in Coconut source)
                if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Open):  #359 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Open and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Open, '_Open', 3)  #359 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #359 (line in Coconut source)
                            _coconut_match_set_name_next_key = _coconut_match_temp_18[0]  #359 (line in Coconut source)
                            _coconut_match_set_name_threads = _coconut_match_temp_18[1]  #359 (line in Coconut source)
                            _coconut_match_set_name_releases = _coconut_match_temp_18[2]  #359 (line in Coconut source)
                            if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                _coconut_match_check_4 = True  #359 (line in Coconut source)
                if _coconut_match_check_4:  #359 (line in Coconut source)
                    next_key = _coconut_match_set_name_next_key  #359 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #359 (line in Coconut source)
                    releases = _coconut_match_set_name_releases  #359 (line in Coconut source)

                    return (_Open(next_key, threads + 1, releases), ())  #360 (line in Coconut source)

            if not _coconut_match_check_4:  #362 (line in Coconut source)
                if _coconut_match_args_len == 1:  #362 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #362 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Closed):  #362 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Closed and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _Closed, '_Closed', 0)  #362 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #362 (line in Coconut source)
                            if not _coconut_match_kwargs:  #362 (line in Coconut source)
                                _coconut_match_check_4 = True  #362 (line in Coconut source)
                if _coconut_match_check_4:  #362 (line in Coconut source)

                    raise InvalidAccess("stateAlloc")  #363 (line in Coconut source)



            if _coconut_match_check_4 is False:  #357 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def entered', _coconut_match_args, _coconut_match_kwargs)  #357 (line in Coconut source)




    return _coconut_tail_call_of(atomicModifyIORef)(state, _coconut_where_entered_0)  #356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enter)  #354 (line in Coconut source)


if TYPE_CHECKING:  #366 (line in Coconut source)
    def _left(releases: ReleaseMap) -> (_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]]):  #366 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #366 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #366 (line in Coconut source)
            if _coconut.isinstance(releases, _Open) or _coconut.isinstance(releases, _Closed):  #366 (line in Coconut source)
                pass  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(releases)  #366 (line in Coconut source)
        if _coconut.isinstance(releases, _Open) and releases.threads == 1:  #369 (line in Coconut source)
            _coconut_case_releases_3 = releases.releases  #370 (line in Coconut source)
            return (_Closed(), [_coconut_case_releases_3[key] for key in sorted(_coconut_case_releases_3, reverse=True)])  #370 (line in Coconut source)
        if _coconut.isinstance(releases, _Open):  #372 (line in Coconut source)
            next_key = releases.next_key  #372 (line in Coconut source)
            threads = releases.threads  #372 (line in Coconut source)
            _coconut_case_releases_4 = releases.releases  #372 (line in Coconut source)
            return (_Open(next_key, threads - 1, _coconut_case_releases_4), [])  #373 (line in Coconut source)
        if _coconut.isinstance(releases, _Closed):  #375 (line in Coconut source)
            raise InvalidAccess("stateCleanup")  #376 (line in Coconut source)


        raise _coconut.NotImplementedError  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    @_coconut_match_params('1 releases', {"releases": 'ReleaseMap', "return": '(_coconut.typing.Tuple[ReleaseMap, T.List[_coconut.typing.Callable[[ReleaseType], IO[T.Any]]]])'})  #366 (line in Coconut source)
    def _left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)
        """What to free when a thread stops using the resources, newest first, which is everything if it's the last one."""  #366 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #366 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
        if not _coconut_match_check_5:  #369 (line in Coconut source)
            if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _Open):  #369 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Open and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, _Open, '_Open', 3)  #369 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[1] == 1):  #369 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_22[2]  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_5 = True  #369 (line in Coconut source)
            if _coconut_match_check_5:  #369 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #369 (line in Coconut source)

                return (_Closed(), [releases[key] for key in sorted(releases, reverse=True)])  #370 (line in Coconut source)

        if not _coconut_match_check_5:  #372 (line in Coconut source)
            if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Open):  #372 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Open and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, _Open, '_Open', 3)  #372 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_next_key = _coconut_match_temp_24[0]  #372 (line in Coconut source)
                        _coconut_match_set_name_threads = _coconut_match_temp_24[1]  #372 (line in Coconut source)
                        _coconut_match_set_name_releases = _coconut_match_temp_24[2]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_5 = True  #372 (line in Coconut source)
            if _coconut_match_check_5:  #372 (line in Coconut source)
                next_key = _coconut_match_set_name_next_key  #372 (line in Coconut source)
                threads = _coconut_match_set_name_threads  #372 (line in Coconut source)
                releases = _coconut_match_set_name_releases  #372 (line in Coconut source)

                return (_Open(next_key, threads - 1, releases), [])  #373 (line in Coconut source)

        if not _coconut_match_check_5:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Closed):  #375 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Closed and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, _Closed, '_Closed', 0)  #375 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_5 = True  #375 (line in Coconut source)
            if _coconut_match_check_5:  #375 (line in Coconut source)

                raise InvalidAccess("stateCleanup")  #376 (line in Coconut source)



        if _coconut_match_check_5 is False:  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _left', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)




@_coconut_tco  #379 (line in Coconut source)
def _release_all(why: ReleaseType, state: InternalState) -> IO[T.List[BaseException]]:  #379 (line in Coconut source)
    """Frees everything, if no other thread is using it, and gives the exceptions that that raised."""  #380 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(atomicModifyIORef(state, _left).__bind__(lambda frees: (  #381 (line in Coconut source)
        IO(lambda: [e for free in frees for e in _failures(free(why))]))))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_all)  #379 (line in Coconut source)


def _failures(free: IO[T.Any]) -> T.List[BaseException]:  #386 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(try_(free, BaseException))  #387 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #388 (line in Coconut source)
    if TYPE_CHECKING:  #388 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #388 (line in Coconut source)
        e = _coconut_sentinel  #388 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #388 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #388 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #388 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_27[0]  #388 (line in Coconut source)
            _coconut_case_match_check_0 = True  #388 (line in Coconut source)
    if _coconut_case_match_check_0:  #388 (line in Coconut source)
        e = _coconut_match_set_name_e  #388 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #388 (line in Coconut source)
        return [e,]  #388 (line in Coconut source)
    return []  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failures)  #386 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _release_checked(original: Maybe[BaseException], state: InternalState) -> IO[Unit]:  #392 (line in Coconut source)
    """_release_all, but raises a ResourceCleanupException if something couldn't be freed."""  #393 (line in Coconut source)
    return _coconut_tail_call_of(_release_all(maybe(ReleaseNormal(), ReleaseExceptionWith, original), state).__bind__)(_coconut_partial(  #394 (line in Coconut source)
        _raise_failures, original))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_checked)  #392 (line in Coconut source)


if TYPE_CHECKING:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def _raise_failures(original: Maybe[BaseException], failures: T.List[BaseException]) -> IO[Unit]:  #399 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((failures,)))  #401 (line in Coconut source)
        if _coconut.isinstance(failures, _coconut.abc.Sequence) and _coconut.len(failures) == 0:  #401 (line in Coconut source)
            return IO.__pure__(())  #401 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((failures,)))  #402 (line in Coconut source)
        if _coconut.isinstance(failures, _coconut.abc.Sequence) and _coconut.len(failures) >= 1:  #402 (line in Coconut source)
            e = failures[0]  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
            es = _coconut.list(failures)[1:]  #402 (line in Coconut source)
            return throwIO(ResourceCleanupException(original, e, es))  #402 (line in Coconut source)


        # For the result of a thread's action:


        raise _coconut.NotImplementedError  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    @_coconut_match_params('2 original, failures', {"original": 'Maybe[BaseException]', "failures": 'T.List[BaseException]', "return": 'IO[Unit]'})  #399 (line in Coconut source)
    def _raise_failures(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #399 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
        if not _coconut_match_check_6:  #401 (line in Coconut source)
            if _coconut_match_args_len == 2:  #401 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #401 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #401 (line in Coconut source)
                    if not _coconut_match_kwargs:  #401 (line in Coconut source)
                        _coconut_match_check_6 = True  #401 (line in Coconut source)
            if _coconut_match_check_6:  #401 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #401 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #401 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #401 (line in Coconut source)

        if not _coconut_match_check_6:  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("original" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_set_name_original = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #402 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #402 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_29[0]  #402 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_29)[1:]  #402 (line in Coconut source)
                    _coconut_match_set_name_es = _coconut_match_temp_30  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_6 = True  #402 (line in Coconut source)
            if _coconut_match_check_6:  #402 (line in Coconut source)
                original = _coconut_match_set_name_original  #402 (line in Coconut source)
                e = _coconut_match_set_name_e  #402 (line in Coconut source)
                es = _coconut_match_set_name_es  #402 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #402 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(original, [e] + es)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #402 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ResourceCleanupException(original, e, es))  #402 (line in Coconut source)






        if _coconut_match_check_6 is False:  #399 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _raise_failures', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)




if TYPE_CHECKING:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def _why(result: Either[BaseException, T.Any]) -> ReleaseType:  #408 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #410 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #410 (line in Coconut source)
            return ReleaseExceptionWith(e)  #410 (line in Coconut source)
        return ReleaseNormal()  #411 (line in Coconut source)


else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'ReleaseType'})  #408 (line in Coconut source)
    def _why(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        if not _coconut_match_check_7:  #410 (line in Coconut source)
            if _coconut_match_args_len == 1:  #410 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Left):  #410 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Left, 'Left', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #410 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_32[0]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_7 = True  #410 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #410 (line in Coconut source)
                        _coconut_match_check_7 = None  #410 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, Left, 'Left', 1, ())  #410 (line in Coconut source)
            if _coconut_match_check_7:  #410 (line in Coconut source)
                e = _coconut_match_set_name_e  #410 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseExceptionWith)(e)  #410 (line in Coconut source)

        if not _coconut_match_check_7:  #411 (line in Coconut source)
            if _coconut_match_args_len == 1:  #411 (line in Coconut source)
                if not _coconut_match_kwargs:  #411 (line in Coconut source)
                    _coconut_match_check_7 = True  #411 (line in Coconut source)
            if _coconut_match_check_7:  #411 (line in Coconut source)

                return _coconut_tail_call_of(ReleaseNormal)()  #411 (line in Coconut source)



        if not _coconut_match_check_7:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _why', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_1)  #408 (line in Coconut source)




if TYPE_CHECKING:  #414 (line in Coconut source)
    @_coconut_tco  #414 (line in Coconut source)
    def _reraise(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #414 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #416 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #416 (line in Coconut source)
            return throwIO(e)  #416 (line in Coconut source)
        return IO.__pure__(())  #417 (line in Coconut source)


else:  #414 (line in Coconut source)
    @_coconut_tco  #414 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'})  #414 (line in Coconut source)
    def _reraise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #414 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #414 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #414 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #414 (line in Coconut source)
        if not _coconut_match_check_8:  #416 (line in Coconut source)
            if _coconut_match_args_len == 1:  #416 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left):  #416 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #416 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_34[0]  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_8 = True  #416 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #416 (line in Coconut source)
                        _coconut_match_check_8 = None  #416 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_33, Left, 'Left', 1, ())  #416 (line in Coconut source)
            if _coconut_match_check_8:  #416 (line in Coconut source)
                e = _coconut_match_set_name_e  #416 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(e)  #416 (line in Coconut source)

        if not _coconut_match_check_8:  #417 (line in Coconut source)
            if _coconut_match_args_len == 1:  #417 (line in Coconut source)
                if not _coconut_match_kwargs:  #417 (line in Coconut source)
                    _coconut_match_check_8 = True  #417 (line in Coconut source)
            if _coconut_match_check_8:  #417 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #417 (line in Coconut source)



        if not _coconut_match_check_8:  #414 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reraise', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_2)  #414 (line in Coconut source)




__all__ = [  #420 (line in Coconut source)
    "InternalState",  #421 (line in Coconut source)
    "ReleaseMap",  #422 (line in Coconut source)
    "ReleaseKey",  #423 (line in Coconut source)
    "InvalidAccess",  #424 (line in Coconut source)
    "ResourceCleanupException",  #425 (line in Coconut source)
    "ResourceT",  #426 (line in Coconut source)
    "ResIO",  #427 (line in Coconut source)
    "asResourceT",  #428 (line in Coconut source)
    "withInternalState",  #429 (line in Coconut source)
    "getInternalState",  #430 (line in Coconut source)
    "runInternalState",  #431 (line in Coconut source)
    "createInternalState",  #432 (line in Coconut source)
    "closeInternalState",  #433 (line in Coconut source)
    "runResourceT",  #434 (line in Coconut source)
    "runResourceTChecked",  #435 (line in Coconut source)
    "transResourceT",  #436 (line in Coconut source)
    "joinResourceT",  #437 (line in Coconut source)
    "mapResourceT",  #438 (line in Coconut source)
    "liftResourceT",  #439 (line in Coconut source)
    "allocate",  #440 (line in Coconut source)
    "allocate_",  #441 (line in Coconut source)
    "register",  #442 (line in Coconut source)
    "release",  #443 (line in Coconut source)
    "unprotect",  #444 (line in Coconut source)
    "resourceMask",  #445 (line in Coconut source)
    "resourceForkWith",  #446 (line in Coconut source)
    "resourceForkIO"]  #447 (line in Coconut source)
