#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53d2c533

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/System/FilePath/Find.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FilePath.Find: searching directories for files that a clause is true of (the
filemanip package).

    find(always, (extension ==? ".coco") &&? (fileSize >? 1000), "src")

is an IO action whose result is every large enough .coco file in src or a directory inside
it. The first clause says which directories to look into.

A clause is a function of a file's path, depth, and status, and a Monad. The operators that
end in ? make one from a clause and a value (or, for &&? and ||?, from two clauses). They
all have the same precedence, so each needs parentheses.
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



import os as _os  #15 (line in Coconut source)
import stat as _stat  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.deriving import deriving  #20 (line in Coconut source)
from prelude.base.deriving import Ord  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import unIO  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Control.Exception import IOException  #23 (line in Coconut source)
from prelude.System.FilePath.GlobPattern import _coconut_op_U7e_U7e  #24 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #25 (line in Coconut source)
from prelude.System.IO import stderr as _stderr  #25 (line in Coconut source)



class FileInfo(_coconut.NamedTuple("FileInfo", [("infoPath", 'str'), ("infoDepth", 'int'), ("infoStatus", '_os.stat_result')])):  #40 (line in Coconut source)
    """
    data FileInfo = FileInfo {infoPath :: FilePath, infoDepth :: Int, infoStatus :: FileStatus}
    -- a file, how deep it is (the path where the search started is at 0), and its status,
    --  which is Python's os.stat_result
    """  #45 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('infoPath', 'infoDepth', 'infoStatus')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        infoPath: str  #40 (line in Coconut source)
        infoDepth: int  #40 (line in Coconut source)
        infoStatus: _os.stat_result  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (infoPath, infoDepth, infoStatus,) = _coconut.data_field_getters(3)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    __record_syntax__ = True  #46 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('infoPath', 'infoDepth', 'infoStatus'))  #46 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_FindClause(_coconut.typing.Tuple['_coconut.typing.Callable[[FileInfo], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('runFC',)  #49 (line in Coconut source)
        def __new__(cls, runFC: '_coconut.typing.Callable[[FileInfo], _coconut_typevar_A_0]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def runFC(self) -> '_coconut.typing.Callable[[FileInfo], _coconut_typevar_A_0]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_FindClause(_coconut.NamedTuple("FindClause", [("runFC", '_coconut.typing.Callable[[FileInfo], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class FindClause(_coconut_data_fields_FindClause[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
    """
    newtype FindClause a
    -- something to find out about a file
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('runFC',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        runFC: _coconut.typing.Callable[[FileInfo], _coconut_typevar_A_0]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runFC,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)

    def __fmap__(  #55 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> FindClause[_coconut_typevar_B_0]:  #56 (line in Coconut source)
        return FindClause(  #55 (line in Coconut source)
            _coconut_base_compose(self.runFC, (func, 0, False)))  #56 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> FindClause[_coconut_typevar_B_1]:  #60 (line in Coconut source)
        return FindClause(const(x))  #60 (line in Coconut source)


    def __bind__(  #62 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #63 (line in Coconut source)
        FindClause[_coconut_typevar_B_2]]) -> FindClause[_coconut_typevar_B_2]:  #62 (line in Coconut source)
        return FindClause(  #62 (line in Coconut source)
            lambda info: evalClause(T.cast(T.Any, (asTypeOf)(func(self.runFC(info)), self)), info))  #63 (line in Coconut source)


    #: type FilterPredicate = FindClause Bool
    #: type RecursionPredicate = FindClause Bool

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runFC',))  #62 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    FilterPredicate = _coconut.TypeAliasType("FilterPredicate", 'FindClause[bool]')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    FilterPredicate = _coconut_type_alias('FilterPredicate', 'FindClause[bool]', _coconut.globals())  #69 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    RecursionPredicate = _coconut.TypeAliasType("RecursionPredicate", 'FindClause[bool]')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    RecursionPredicate = _coconut_type_alias('RecursionPredicate', 'FindClause[bool]', _coconut.globals())  #70 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def evalClause(clause: FindClause[_coconut_typevar_A_1], info: FileInfo) -> _coconut_typevar_A_1:  #73 (line in Coconut source)
    """
    evalClause :: FindClause a -> FileInfo -> a
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(clause.runFC)(info)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalClause)  #73 (line in Coconut source)


@deriving(Ord)  #80 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FileType'))  #81 (line in Coconut source)
class _coconut_union_FileType(_coconut.union_base):  #81 (line in Coconut source)
    """
    data FileType
      = BlockDevice | CharacterDevice | NamedPipe | RegularFile | Directory | SymbolicLink
      | Socket | Unknown
    """  #86 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BlockDevice], _coconut.typing.Type[CharacterDevice], _coconut.typing.Type[NamedPipe], _coconut.typing.Type[RegularFile], _coconut.typing.Type[Directory], _coconut.typing.Type[SymbolicLink], _coconut.typing.Type[Socket], _coconut.typing.Type[Unknown]], ...]]'  #81 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FileType]]'  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        _coconut_union_variants = ('BlockDevice', 'CharacterDevice', 'NamedPipe', 'RegularFile', 'Directory', 'SymbolicLink', 'Socket', 'Unknown')  #81 (line in Coconut source)
class BlockDevice(_coconut_union_FileType, _coconut.collections.namedtuple("BlockDevice", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

class CharacterDevice(_coconut_union_FileType, _coconut.collections.namedtuple("CharacterDevice", ()), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ()  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

class NamedPipe(_coconut_union_FileType, _coconut.collections.namedtuple("NamedPipe", ()), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ()  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)

class RegularFile(_coconut_union_FileType, _coconut.collections.namedtuple("RegularFile", ()), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ()  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)

class Directory(_coconut_union_FileType, _coconut.collections.namedtuple("Directory", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class SymbolicLink(_coconut_union_FileType, _coconut.collections.namedtuple("SymbolicLink", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class Socket(_coconut_union_FileType, _coconut.collections.namedtuple("Socket", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

class Unknown(_coconut_union_FileType, _coconut.collections.namedtuple("Unknown", ()), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ()  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)



# Searching:


if TYPE_CHECKING:  #81 (line in Coconut source)
    FileType: _coconut.typing.TypeAlias = BlockDevice | CharacterDevice | NamedPipe | RegularFile | Directory | SymbolicLink | Socket | Unknown  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_FileType.__union_variants__ = (BlockDevice, CharacterDevice, NamedPipe, RegularFile, Directory, SymbolicLink, Socket, Unknown)  #81 (line in Coconut source)
    _coconut_union_FileType.__union__ = _coconut_union_FileType  #81 (line in Coconut source)
    FileType = _coconut_union_FileType  #81 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def _status(path: str) -> _os.stat_result:  #100 (line in Coconut source)
    return _coconut_tail_call_of(_os.lstat)(path)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_status)  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _is_entered(recurse: RecursionPredicate, info: FileInfo) -> bool:  #103 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        return _stat.S_ISDIR(info.infoStatus.st_mode) and evalClause(recurse, info)  #104 (line in Coconut source)
    else:  #104 (line in Coconut source)
        _coconut_tail_operand_0 = _stat.S_ISDIR(info.infoStatus.st_mode)  #104 (line in Coconut source)
        if not _coconut_tail_operand_0:  #104 (line in Coconut source)
            return _coconut_tail_operand_0  #104 (line in Coconut source)
        return _coconut_tail_call_of(evalClause)(recurse, info)  #104 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_entered)  #103 (line in Coconut source)


def _names_in(directory: str) -> T.List[str]:  #107 (line in Coconut source)
    return sorted(_os.listdir(directory))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_in)  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def findWithHandler(  #110 (line in Coconut source)
    handler: _coconut.typing.Callable[[str, IOException], IO[T.List[str]]],  #111 (line in Coconut source)
    recurse: RecursionPredicate,  #112 (line in Coconut source)
    pred: FilterPredicate,  #113 (line in Coconut source)
    path: str  #114 (line in Coconut source)
    ) -> IO[T.List[str]]:  #115 (line in Coconut source)
    """
    findWithHandler
      :: (FilePath -> IOException -> IO [FilePath])
      -> RecursionPredicate -> FilterPredicate -> FilePath -> IO [FilePath]
    -- like find, with a function that says what to do about a file or directory that can't
    --  be read: its result is used instead
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find(handler, recurse, pred, path, 0))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithHandler)  #110 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _find(  #126 (line in Coconut source)
    handler: T.Any,  #127 (line in Coconut source)
    recurse: RecursionPredicate,  #128 (line in Coconut source)
    pred: FilterPredicate,  #129 (line in Coconut source)
    path: str,  #130 (line in Coconut source)
    depth: int  #131 (line in Coconut source)
    ) -> T.List[str]:  #132 (line in Coconut source)
    try:  #133 (line in Coconut source)
        info = FileInfo(path, depth, _status(path))  #134 (line in Coconut source)
    except OSError as exc:  #135 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(handler(path, exc))  #136 (line in Coconut source)
    itself = [path,] if evalClause(pred, info) else []  #137 (line in Coconut source)
    if not _is_entered(recurse, info):  #138 (line in Coconut source)
        return itself  #139 (line in Coconut source)
    try:  #140 (line in Coconut source)
        names = _names_in(path)  #141 (line in Coconut source)
    except OSError as unreadable:  #142 (line in Coconut source)
        return [*itself, *unIO(handler(path, unreadable))]  #143 (line in Coconut source)
    return [  #144 (line in Coconut source)
        *itself,  #145 (line in Coconut source)
        *flatten(  #146 (line in Coconut source)
            map(  #147 (line in Coconut source)
                lambda name: _find(  #148 (line in Coconut source)
                    handler, recurse, pred, _os.path.join(path, name), depth + 1),  #149 (line in Coconut source)
                names))]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #126 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def _warn(result: _coconut_typevar_A_2, path: str, exc: IOException) -> IO[_coconut_typevar_A_2]:  #157 (line in Coconut source)
    return _coconut_tail_call_of(hPutStrLn(_stderr, f"{path}: {exc}").__fmap__)(const(result))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_warn)  #157 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def find(  #161 (line in Coconut source)
    recurse: RecursionPredicate,  #162 (line in Coconut source)
    pred: FilterPredicate,  #163 (line in Coconut source)
    path: str  #164 (line in Coconut source)
    ) -> IO[T.List[str]]:  #165 (line in Coconut source)
    """
    find :: RecursionPredicate -> FilterPredicate -> FilePath -> IO [FilePath]
    -- the files and directories at a path that pred is true of. Those in a directory come
    --  after it, sorted, if recurse is true of it. Symbolic links aren't followed. What
    --  can't be read is left out, with a warning on stderr
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(findWithHandler)(_coconut_partial(_warn, []), recurse, pred, path)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #161 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def foldWithHandler(  #175 (line in Coconut source)
    handler: _coconut.typing.Callable[[str, _coconut_typevar_A_3, IOException], IO[_coconut_typevar_A_3]],  #176 (line in Coconut source)
    recurse: RecursionPredicate,  #177 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_3, FileInfo], _coconut_typevar_A_3],  #178 (line in Coconut source)
    start: _coconut_typevar_A_3,  #179 (line in Coconut source)
    path: str  #180 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #181 (line in Coconut source)
    """
    foldWithHandler
      :: (FilePath -> a -> IOException -> IO a)
      -> RecursionPredicate -> (a -> FileInfo -> a) -> a -> FilePath -> IO a
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fold(handler, recurse, func, 0, start, path))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWithHandler)  #175 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _fold(  #190 (line in Coconut source)
    handler: T.Any,  #191 (line in Coconut source)
    recurse: RecursionPredicate,  #192 (line in Coconut source)
    func: T.Any,  #193 (line in Coconut source)
    depth: int,  #194 (line in Coconut source)
    acc: T.Any,  #195 (line in Coconut source)
    path: str  #196 (line in Coconut source)
    ) -> T.Any:  #197 (line in Coconut source)
    try:  #198 (line in Coconut source)
        info = FileInfo(path, depth, _status(path))  #199 (line in Coconut source)
    except OSError as exc:  #200 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(handler(path, acc, exc))  #201 (line in Coconut source)
    with_it = func(acc, info)  #202 (line in Coconut source)
    if not _is_entered(recurse, info):  #203 (line in Coconut source)
        return with_it  #204 (line in Coconut source)
    try:  #205 (line in Coconut source)
        names = _names_in(path)  #206 (line in Coconut source)
    except OSError as unreadable:  #207 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(handler(path, with_it, unreadable))  #208 (line in Coconut source)
    return reduce(  #209 (line in Coconut source)
        _coconut_partial(_fold, handler, recurse, func, depth + 1),  #210 (line in Coconut source)
        map(_coconut_partial(_os.path.join, path), names),  #211 (line in Coconut source)
        with_it)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold)  #190 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def fold(  #216 (line in Coconut source)
    recurse: RecursionPredicate,  #217 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_4, FileInfo], _coconut_typevar_A_4],  #218 (line in Coconut source)
    start: _coconut_typevar_A_4,  #219 (line in Coconut source)
    path: str  #220 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_4]:  #221 (line in Coconut source)
    """
    fold :: RecursionPredicate -> (a -> FileInfo -> a) -> a -> FilePath -> IO a
    -- goes through the same files as find, in the same order
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(foldWithHandler)(  #226 (line in Coconut source)
        lambda path, acc, exc: _warn(acc, path, exc), recurse, func, start, path)  #227 (line in Coconut source)


# What there is to know about a file:

#: always :: FindClause Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #216 (line in Coconut source)


always: FindClause[bool] = FindClause(const(True))  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)

#: fileInfo :: FindClause FileInfo
fileInfo: FindClause[FileInfo] = FindClause(ident)  #237 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)

#: filePath :: FindClause FilePath
filePath: FindClause[str] = FindClause(((lambda _coconut_obj: _coconut_obj.infoPath) if TYPE_CHECKING else _coconut.operator.attrgetter("infoPath")))  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)

#: depth :: FindClause Int
depth: FindClause[int] = FindClause(((lambda _coconut_obj: _coconut_obj.infoDepth) if TYPE_CHECKING else _coconut.operator.attrgetter("infoDepth")))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)

#: fileStatus :: FindClause FileStatus
fileStatus: FindClause[_os.stat_result] = FindClause(((lambda _coconut_obj: _coconut_obj.infoStatus) if TYPE_CHECKING else _coconut.operator.attrgetter("infoStatus")))  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)

#: extension :: FindClause FilePath -- with the dot, or ""
extension: FindClause[str] = filePath.__fmap__(lambda path: _os.path.splitext(path)[1])  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)

#: fileName :: FindClause FilePath
fileName: FindClause[str] = filePath.__fmap__(_os.path.basename)  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)

#: directory :: FindClause FilePath
directory: FindClause[str] = filePath.__fmap__(lambda path: _os.path.dirname(path) or ".")  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)

#: canonicalPath :: FindClause FilePath -- without symbolic links
canonicalPath: FindClause[str] = filePath.__fmap__(_os.path.realpath)  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)

#: canonicalName :: FindClause FilePath
canonicalName: FindClause[str] = canonicalPath.__fmap__(_os.path.basename)  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #264 (line in Coconut source)

def _with_link(func: _coconut.typing.Callable[[str], _coconut_typevar_A_5]) -> FindClause[Maybe[_coconut_typevar_A_5]]:  #264 (line in Coconut source)
    return FindClause(  #264 (line in Coconut source)
        lambda info:  #265 (line in Coconut source)
            (((fmap)(  #266 (line in Coconut source)
                Just,  #267 (line in Coconut source)
            safe_call(func, info.infoPath).expect_error(OSError)))  #266 (line in Coconut source)
            .result_or(nothing)  #268 (line in Coconut source)
            if _stat.S_ISLNK(info.infoStatus.st_mode)  #269 (line in Coconut source)
            else nothing))  #270 (line in Coconut source)


#: readLink :: FindClause (Maybe FilePath) -- what a symbolic link is to
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_link)  #264 (line in Coconut source)


readLink: FindClause[Maybe[str]] = _with_link(lambda path: _os.readlink(path))  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)

#: followStatus :: FindClause (Maybe FileStatus) -- the status of what it's to
followStatus: FindClause[Maybe[_os.stat_result]] = _with_link(lambda path: _os.stat(path))  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)

_TYPES: _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Callable[[int], bool]), FileType])] = [  #281 (line in Coconut source)
    (_stat.S_ISBLK, BlockDevice()),  #282 (line in Coconut source)
    (_stat.S_ISCHR, CharacterDevice()),  #283 (line in Coconut source)
    (_stat.S_ISFIFO, NamedPipe()),  #284 (line in Coconut source)
    (_stat.S_ISREG, RegularFile()),  #285 (line in Coconut source)
    (_stat.S_ISDIR, Directory()),  #286 (line in Coconut source)
    (_stat.S_ISLNK, SymbolicLink()),  #287 (line in Coconut source)
    (_stat.S_ISSOCK, Socket())]  #288 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #281 (line in Coconut source)


def statusType(status: _os.stat_result) -> FileType:  #292 (line in Coconut source)
    """
    statusType :: FileStatus -> FileType
    """  #295 (line in Coconut source)
    return next((tp for is_type, tp in _TYPES if is_type(status.st_mode)), Unknown())  #296 (line in Coconut source)


#: fileType :: FindClause FileType
if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusType)  #292 (line in Coconut source)


fileType: FindClause[FileType] = fileStatus.__fmap__(statusType)  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)

#: deviceID :: FindClause DeviceID
deviceID: FindClause[int] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_dev) if TYPE_CHECKING else _coconut.operator.attrgetter("st_dev")))  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)

#: fileID :: FindClause FileID
fileID: FindClause[int] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_ino) if TYPE_CHECKING else _coconut.operator.attrgetter("st_ino")))  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)

#: fileOwner :: FindClause UserID
fileOwner: FindClause[int] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_uid) if TYPE_CHECKING else _coconut.operator.attrgetter("st_uid")))  #309 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #309 (line in Coconut source)

#: fileGroup :: FindClause GroupID
fileGroup: FindClause[int] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_gid) if TYPE_CHECKING else _coconut.operator.attrgetter("st_gid")))  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #312 (line in Coconut source)

#: fileSize :: FindClause FileOffset -- in bytes
fileSize: FindClause[int] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_size) if TYPE_CHECKING else _coconut.operator.attrgetter("st_size")))  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)

#: linkCount :: FindClause LinkCount
linkCount: FindClause[int] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_nlink) if TYPE_CHECKING else _coconut.operator.attrgetter("st_nlink")))  #318 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #318 (line in Coconut source)

#: specialDeviceID :: FindClause DeviceID -- (0 where there's no such thing)
specialDeviceID: FindClause[int] = fileStatus.__fmap__(_coconut_complex_partial(getattr, {1: "st_rdev", 2: 0}, 3, ()))  #321 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #321 (line in Coconut source)

#: fileMode :: FindClause FileMode
fileMode: FindClause[int] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_mode) if TYPE_CHECKING else _coconut.operator.attrgetter("st_mode")))  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #324 (line in Coconut source)

#: filePerms :: FindClause FileMode -- only the permissions
filePerms: FindClause[int] = fileMode.__fmap__(_coconut_complex_partial(_coconut.operator.and_, {1: 0o777}, 2, ()))  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)

#: accessTime :: FindClause EpochTime -- in seconds
accessTime: FindClause[float] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_atime) if TYPE_CHECKING else _coconut.operator.attrgetter("st_atime")))  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)

#: modificationTime :: FindClause EpochTime
modificationTime: FindClause[float] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_mtime) if TYPE_CHECKING else _coconut.operator.attrgetter("st_mtime")))  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)

#: statusChangeTime :: FindClause EpochTime
statusChangeTime: FindClause[float] = fileStatus.__fmap__(((lambda _coconut_obj: _coconut_obj.st_ctime) if TYPE_CHECKING else _coconut.operator.attrgetter("st_ctime")))  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def anyPerms(perms: int) -> FindClause[bool]:  #339 (line in Coconut source)
    """
    anyPerms :: FileMode -> FindClause Bool
    -- whether a file has any of these permissions, such as 0o111 for running it
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(filePerms.__fmap__)(lambda mode: mode & perms != 0)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyPerms)  #339 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def contains(name: str) -> FindClause[bool]:  #347 (line in Coconut source)
    """
    contains :: FilePath -> FindClause Bool
    -- whether it's a directory with something by that name in it
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(filePath.__fmap__)(lambda path: _os.path.exists(_os.path.join(path, name)))  #352 (line in Coconut source)


# Comparing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #347 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #362 (line in Coconut source)
def liftOp(op: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3], _coconut_typevar_C_0], clause: FindClause[_coconut_typevar_A_6], x: _coconut_typevar_B_3) -> FindClause[_coconut_typevar_C_0]:  #358 (line in Coconut source)
    """
    liftOp :: Monad m => (a -> b -> c) -> m a -> b -> m c
    -- an operator on what a clause finds and a value
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(clause.__fmap__)(lambda found: op(found, x))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp)  #358 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _coconut_op_U7e_U7e_U3f(clause: FindClause[str], pattern: str) -> FindClause[bool]:  #366 (line in Coconut source)
    """(~~?) :: FindClause FilePath -> GlobPattern -> FindClause Bool -- matches a pattern"""  #367 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)((_coconut_op_U7e_U7e), clause, pattern)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U7e_U3f)  #366 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _coconut_op_U2f_U7e_U3f(clause: FindClause[str], pattern: str) -> FindClause[bool]:  #371 (line in Coconut source)
    """(/~?) :: FindClause FilePath -> GlobPattern -> FindClause Bool -- doesn't match it"""  #372 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(lambda path, pat: not ((_coconut_op_U7e_U7e)(path, pat)), clause, pattern)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U7e_U3f)  #371 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def _coconut_op_U3d_U3d_U3f(clause: FindClause[T.Any], x: T.Any) -> FindClause[bool]:  #376 (line in Coconut source)
    """(==?) :: Eq a => FindClause a -> a -> FindClause Bool"""  #377 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)((_coconut.operator.eq), clause, x)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3f)  #376 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def _coconut_op_U2f_U3d_U3f(clause: FindClause[T.Any], x: T.Any) -> FindClause[bool]:  #381 (line in Coconut source)
    """(/=?) :: Eq a => FindClause a -> a -> FindClause Bool"""  #382 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)((_coconut.operator.ne), clause, x)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3d_U3f)  #381 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _coconut_op_U3e_U3f(clause: FindClause[T.Any], x: T.Any) -> FindClause[bool]:  #386 (line in Coconut source)
    """(>?) :: Ord a => FindClause a -> a -> FindClause Bool"""  #387 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)((_coconut.operator.gt), clause, x)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3f)  #386 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _coconut_op_U3c_U3f(clause: FindClause[T.Any], x: T.Any) -> FindClause[bool]:  #391 (line in Coconut source)
    """(<?) :: Ord a => FindClause a -> a -> FindClause Bool"""  #392 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)((_coconut.operator.lt), clause, x)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f)  #391 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def _coconut_op_U3e_U3d_U3f(clause: FindClause[T.Any], x: T.Any) -> FindClause[bool]:  #396 (line in Coconut source)
    """(>=?) :: Ord a => FindClause a -> a -> FindClause Bool"""  #397 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)((_coconut.operator.ge), clause, x)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3d_U3f)  #396 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def _coconut_op_U3c_U3d_U3f(clause: FindClause[T.Any], x: T.Any) -> FindClause[bool]:  #401 (line in Coconut source)
    """(<=?) :: Ord a => FindClause a -> a -> FindClause Bool"""  #402 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)((_coconut.operator.le), clause, x)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3d_U3f)  #401 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def _coconut_op_U2e_U26_U2e_U3f(clause: FindClause[int], bits: int) -> FindClause[int]:  #406 (line in Coconut source)
    """(.&.?) :: Bits a => FindClause a -> a -> FindClause a"""  #407 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)((_coconut.operator.and_), clause, bits)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U2e_U3f)  #406 (line in Coconut source)


def _coconut_op_U26_U26_U3f(left: FindClause[bool], right: FindClause[bool]) -> FindClause[bool]:  #411 (line in Coconut source)
    """(&&?) :: FindClause Bool -> FindClause Bool -> FindClause Bool"""  #412 (line in Coconut source)
    return FindClause(lambda info: evalClause(left, info) and evalClause(right, info))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U3f)  #411 (line in Coconut source)


def _coconut_op_U7c_U7c_U3f(left: FindClause[bool], right: FindClause[bool]) -> FindClause[bool]:  #416 (line in Coconut source)
    """(||?) :: FindClause Bool -> FindClause Bool -> FindClause Bool"""  #417 (line in Coconut source)
    return FindClause(lambda info: evalClause(left, info) or evalClause(right, info))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U3f)  #416 (line in Coconut source)


__all__ = [  #421 (line in Coconut source)
    "FileInfo", "FileType", "BlockDevice", "CharacterDevice", "NamedPipe", "RegularFile",  #422 (line in Coconut source)
    "Directory", "SymbolicLink", "Socket", "Unknown", "FindClause", "FilterPredicate",  #423 (line in Coconut source)
    "RecursionPredicate",  #424 (line in Coconut source)
    "find",  #425 (line in Coconut source)
    "fold",  #426 (line in Coconut source)
    "findWithHandler",  #427 (line in Coconut source)
    "foldWithHandler",  #428 (line in Coconut source)
    "evalClause",  #429 (line in Coconut source)
    "statusType", "liftOp", "filePath", "fileStatus", "depth", "fileInfo", "always",  #430 (line in Coconut source)
    "extension", "directory", "fileName", "fileType", "contains", "deviceID", "fileID",  #431 (line in Coconut source)
    "fileOwner", "fileGroup", "fileSize", "linkCount", "specialDeviceID", "fileMode",  #432 (line in Coconut source)
    "accessTime", "modificationTime", "statusChangeTime", "filePerms", "anyPerms",  #433 (line in Coconut source)
    "canonicalPath", "canonicalName", "readLink", "followStatus", "_coconut_op_U7e_U7e_U3f", "_coconut_op_U2f_U7e_U3f", "_coconut_op_U3d_U3d_U3f", "_coconut_op_U2f_U3d_U3f", "_coconut_op_U3e_U3f", "_coconut_op_U3c_U3f", "_coconut_op_U3e_U3d_U3f", "_coconut_op_U3c_U3d_U3f", "_coconut_op_U2e_U26_U2e_U3f", "_coconut_op_U26_U26_U3f", "_coconut_op_U7c_U7c_U3f"]  #434 (line in Coconut source)
