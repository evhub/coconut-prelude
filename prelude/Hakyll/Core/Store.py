#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa626aff9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Hakyll/Core/Store.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Store (the hakyll package): values that are kept in files, in the
directory of the cache, from one run of a program to the next. Import it
qualified:

    import prelude.Hakyll.Core.Store as Store

Values are pickled, so they can be of any type at all, but a cache should only
be read if you trust whoever could have written to it. One that can't be read
(for example, since a type in it was renamed) isn't found.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import hashlib as _hashlib  #13 (line in Coconut source)
import os as _os  #14 (line in Coconut source)
import pickle as _pickle  #15 (line in Coconut source)
import tempfile as _tempfile  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import seqM  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Control.Exception import catch  #23 (line in Coconut source)
from prelude.Control.Monad import void  #24 (line in Coconut source)
from prelude.Data.Cache.LRU.IO import AtomicLRU  #25 (line in Coconut source)
from prelude.Data.Cache.LRU.IO import newAtomicLRU  #25 (line in Coconut source)
from prelude.Data.Cache.LRU.IO import delete as _forget  #26 (line in Coconut source)
from prelude.Data.Cache.LRU.IO import insert as _remember  #26 (line in Coconut source)
from prelude.Data.Cache.LRU.IO import lookup as _recall  #26 (line in Coconut source)
from prelude.System.Directory import createDirectoryIfMissing  #31 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #31 (line in Coconut source)
from prelude.System.Directory import removeFile  #31 (line in Coconut source)
from prelude.typevars import TypeForm  #32 (line in Coconut source)
from prelude.util import type_parts  #33 (line in Coconut source)
from prelude.util import unalias  #33 (line in Coconut source)


class Store(_coconut.NamedTuple("Store", [("storeDirectory", 'str'), ("storeMap", 'Maybe[AtomicLRU[str, T.Any]]')])):  #36 (line in Coconut source)
    """
    data Store
    """  #39 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('storeDirectory', 'storeMap')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        storeDirectory: str  #36 (line in Coconut source)
        storeMap: Maybe[AtomicLRU[str, T.Any]]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (storeDirectory, storeMap,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    def __repr__(self) -> str:  #41 (line in Coconut source)
        return "<Store>"  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('storeDirectory', 'storeMap'))  #41 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #44 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #44 (line in Coconut source)
    """
    data Result a = Found a | NotFound | WrongType TypeRep TypeRep
    -- WrongType has the type that was expected, and what it is
    """  #48 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('Found', 'NotFound', 'WrongType')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #44 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_Found(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('value',)  #49 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_Found(_coconut.NamedTuple("Found", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class Found(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Found[_coconut_typevar_A_0], _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('value',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        value: _coconut_typevar_A_0  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #49 (line in Coconut source)
class NotFound(_coconut_union_Result[_coconut_typevar_A_0], _coconut.collections.namedtuple("NotFound", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_WrongType(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
        __match_args__ = ('expected', 'actual')  #51 (line in Coconut source)
        def __new__(cls, expected: 'T.Any', actual: 'T.Any') -> 'WrongType[_coconut.typing.Any]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def expected(self) -> 'T.Any':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def actual(self) -> 'T.Any':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_WrongType(_coconut.NamedTuple("WrongType", [("expected", 'T.Any'), ("actual", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class WrongType(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_WrongType[_coconut_typevar_A_0], _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('expected', 'actual')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        expected: T.Any  #51 (line in Coconut source)
        actual: T.Any  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expected, actual,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expected', 'actual'))  #51 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Found[_coconut_typevar_A_0], NotFound[_coconut_typevar_A_0], WrongType[_coconut_typevar_A_0]]  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Found, NotFound, WrongType)  #44 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #44 (line in Coconut source)
    Result = _coconut_union_Result  #44 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def toMaybe(result: Result[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #54 (line in Coconut source)
    """
    toMaybe :: Result a -> Maybe a
    """  #57 (line in Coconut source)
    if (_coconut.isinstance)(result, Found):  #58 (line in Coconut source)
        return _coconut_tail_call_of(Just)(result.value)  #58 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMaybe)  #54 (line in Coconut source)


@do  #61 (line in Coconut source)
@_coconut_lazy_annotated  #62 (line in Coconut source)
async def new(inMemory: bool, directory: str) -> IO[Store]:  #62 (line in Coconut source)
    """
    new :: Bool -> FilePath -> IO Store
    -- in a directory, and in memory too if it says to
    """  #66 (line in Coconut source)
    await createDirectoryIfMissing(True, directory)  #67 (line in Coconut source)
    if inMemory:  #68 (line in Coconut source)
        cache = await newAtomicLRU(500)  #69 (line in Coconut source)
        return pure(Store(directory, Just(cache)))  #70 (line in Coconut source)
    return pure(Store(directory, Nothing()))  #71 (line in Coconut source)



@_coconut_tco  #74 (line in Coconut source)
def _path(store: Store, key: _coconut.typing.Sequence[str]) -> str:  #74 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(  #74 (line in Coconut source)
        store.storeDirectory, hash_(key))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #74 (line in Coconut source)


def _written(path: str, value: T.Any) -> Unit:  #79 (line in Coconut source)
    # (into another file first, so that nobody finds half of it)
    handle, temporary = _tempfile.mkstemp(dir=_os.path.dirname(path))  #81 (line in Coconut source)
    try:  #82 (line in Coconut source)
        with _os.fdopen(handle, "wb") as file:  #83 (line in Coconut source)
            _pickle.dump(value, file, protocol=_pickle.HIGHEST_PROTOCOL)  #84 (line in Coconut source)
        _os.replace(temporary, path)  #85 (line in Coconut source)
    except BaseException:  #86 (line in Coconut source)
        _os.unlink(temporary)  #87 (line in Coconut source)
        raise  #88 (line in Coconut source)
    return ()  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #79 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def set_(store: Store, key: _coconut.typing.Sequence[str], value: T.Any) -> IO[Unit]:  #92 (line in Coconut source)
    """
    set :: Binary a => Store -> [String] -> a -> IO ()
    """  #95 (line in Coconut source)
    _coconut_where_path_0 = _path(store, key)  #97 (line in Coconut source)
    _coconut_where_remembered_0 = _in_memory(store, pure(()), lambda cache: _remember(_coconut_where_path_0, value, cache))  #98 (line in Coconut source)


    return _coconut_tail_call_of((seqM))(IO(lambda: _written(_coconut_where_path_0, value)), _coconut_where_remembered_0)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_)  #92 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def _in_memory(  #101 (line in Coconut source)
    store: Store,  #102 (line in Coconut source)
    default: IO[_coconut_typevar_A_2],  #103 (line in Coconut source)
    func: _coconut.typing.Callable[[AtomicLRU[str, T.Any]], IO[_coconut_typevar_A_2]]  #104 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #105 (line in Coconut source)
    if (isinstance)(store.storeMap, Just):  #106 (line in Coconut source)
        return _coconut_tail_call_of(func)(store.storeMap.x)  #106 (line in Coconut source)
    return default  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_memory)  #101 (line in Coconut source)


def _unpickled(path: str) -> Result[T.Any]:  #109 (line in Coconut source)
    try:  #110 (line in Coconut source)
        with open(path, "rb") as file:  #111 (line in Coconut source)
            return Found(_pickle.load(file))  #112 (line in Coconut source)
    except (FileNotFoundError, _pickle.PickleError, EOFError, AttributeError, ImportError, IndexError, TypeError):  #113 (line in Coconut source)
        return NotFound()  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpickled)  #109 (line in Coconut source)


def _is_a(value: T.Any, tp: T.Any) -> bool:  #117 (line in Coconut source)
    """Whether a value is of a type, by its class alone: a list[int] is a list."""  #118 (line in Coconut source)
    origin, args = type_parts(unalias(tp))  #119 (line in Coconut source)
    if origin is T.Any or origin is object:  #120 (line in Coconut source)
        return True  #121 (line in Coconut source)
    if (_coconut.isinstance)(origin, type):  #122 (line in Coconut source)
        return (isinstance)(value, origin)  #123 (line in Coconut source)
    return any((_is_a(value, arg) for arg in args)) if args else True  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_a)  #117 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def get(store: Store, key: _coconut.typing.Sequence[str], tp: TypeForm[_coconut_typevar_A_3]=T.Any) -> IO[Result[_coconut_typevar_A_3]]:  #127 (line in Coconut source)
    """
    get :: Binary a => Store -> [String] -> IO (Result a)
    -- given what type it should have, if that should be checked
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_gotten(store, _path(store, key)).__fmap__)(lambda result: (  #132 (line in Coconut source)
        WrongType(tp, type(result.value))  #133 (line in Coconut source)
        if (_coconut.isinstance)(result, Found) and not _is_a(result.value, tp)  #134 (line in Coconut source)
        else result))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #127 (line in Coconut source)


@do  #139 (line in Coconut source)
@_coconut_lazy_annotated  #140 (line in Coconut source)
async def _gotten(store: Store, path: str) -> IO[Result[T.Any]]:  #140 (line in Coconut source)
    remembered = await _in_memory(store, pure(Nothing()), lambda cache: _recall(path, cache))  #141 (line in Coconut source)
    if (isinstance)(remembered, Just):  #142 (line in Coconut source)
        return pure(Found(remembered.x))  #143 (line in Coconut source)
    result = await IO(lambda: _unpickled(path))  #144 (line in Coconut source)
    if (_coconut.isinstance)(result, Found):  #145 (line in Coconut source)
        await _in_memory(store, pure(()), lambda cache: _remember(path, result.value, cache))  #146 (line in Coconut source)
    return pure(result)  #147 (line in Coconut source)



@_coconut_tco  #150 (line in Coconut source)
def isMember(store: Store, key: _coconut.typing.Sequence[str]) -> IO[bool]:  #150 (line in Coconut source)
    """
    isMember :: Store -> [String] -> IO Bool
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(doesFileExist)(_path(store, key))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMember)  #150 (line in Coconut source)


@do  #157 (line in Coconut source)
@_coconut_lazy_annotated  #158 (line in Coconut source)
async def delete(store: Store, key: _coconut.typing.Sequence[str]) -> IO[Unit]:  #158 (line in Coconut source)
    """
    delete :: Store -> [String] -> IO ()
    """  #161 (line in Coconut source)
    path = _path(store, key)  #162 (line in Coconut source)
    await _in_memory(store, pure(()), lambda cache: void(_forget(path, cache)))  #163 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def _coconut_lambda_0(_: FileNotFoundError):  #164 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"FileNotFoundError": lambda: FileNotFoundError})  #164 (line in Coconut source)



    return catch(removeFile(path), _coconut_lambda_0)  #164 (line in Coconut source)



@_coconut_tco  #167 (line in Coconut source)
def hash_(key: _coconut.typing.Sequence[str]) -> str:  #167 (line in Coconut source)
    """
    hash :: [String] -> String
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_hashlib.sha256("/".join(key).encode()).hexdigest)()  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hash_)  #167 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "Store",  #175 (line in Coconut source)
    "Result",  #176 (line in Coconut source)
    "Found",  #177 (line in Coconut source)
    "NotFound",  #178 (line in Coconut source)
    "WrongType",  #179 (line in Coconut source)
    "toMaybe",  #180 (line in Coconut source)
    "new",  #181 (line in Coconut source)
    "set_",  #182 (line in Coconut source)
    "get",  #183 (line in Coconut source)
    "isMember",  #184 (line in Coconut source)
    "delete",  #185 (line in Coconut source)
    "hash_"]  #186 (line in Coconut source)
