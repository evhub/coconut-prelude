#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa6af06b5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Posix/Directory/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.Directory: directories, and reading them one name at a time.
System.Directory has more, for every system. Paths may be strs or bytes, and
names in a directory are what its path is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import errno as _errno  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import stat as _stat  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.System.Posix.Files import FileStatus  #16 (line in Coconut source)
from prelude.System.Posix.Files import fileMode  #16 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #17 (line in Coconut source)
from prelude.System.Posix.Internal import system_call_  #17 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", '_coconut.typing.Union[str, bytes]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Union[str, bytes]', _coconut.globals())  #19 (line in Coconut source)



# What's in a directory:


@deriving(Ord, Read)  #25 (line in Coconut source)
class DirType(_coconut.NamedTuple("DirType", [("code", 'int')])):  #26 (line in Coconut source)
    """
    newtype DirType = DirType CChar
    -- what kind of file a name is, if that's known without looking at the file
    """  #30 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('code',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        code: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #26 (line in Coconut source)

UnknownType: DirType = DirType(0)  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
NamedPipeType: DirType = DirType(_stat.S_IFIFO >> 12)  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
CharacterDeviceType: DirType = DirType(_stat.S_IFCHR >> 12)  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
DirectoryType: DirType = DirType(_stat.S_IFDIR >> 12)  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
BlockDeviceType: DirType = DirType(_stat.S_IFBLK >> 12)  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
RegularFileType: DirType = DirType(_stat.S_IFREG >> 12)  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
SymbolicLinkType: DirType = DirType(_stat.S_IFLNK >> 12)  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
SocketType: DirType = DirType(_stat.S_IFSOCK >> 12)  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
WhiteoutType: DirType = DirType(14)  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


def isUnknownType(found: DirType) -> bool:  #44 (line in Coconut source)
    """
    isUnknownType :: DirType -> Bool
    """  #47 (line in Coconut source)
    return found == UnknownType  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUnknownType)  #44 (line in Coconut source)


def isNamedPipeType(found: DirType) -> bool:  #51 (line in Coconut source)
    """
    isNamedPipeType :: DirType -> Bool
    """  #54 (line in Coconut source)
    return found == NamedPipeType  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNamedPipeType)  #51 (line in Coconut source)


def isCharacterDeviceType(found: DirType) -> bool:  #58 (line in Coconut source)
    """
    isCharacterDeviceType :: DirType -> Bool
    """  #61 (line in Coconut source)
    return found == CharacterDeviceType  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCharacterDeviceType)  #58 (line in Coconut source)


def isDirectoryType(found: DirType) -> bool:  #65 (line in Coconut source)
    """
    isDirectoryType :: DirType -> Bool
    """  #68 (line in Coconut source)
    return found == DirectoryType  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDirectoryType)  #65 (line in Coconut source)


def isBlockDeviceType(found: DirType) -> bool:  #72 (line in Coconut source)
    """
    isBlockDeviceType :: DirType -> Bool
    """  #75 (line in Coconut source)
    return found == BlockDeviceType  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isBlockDeviceType)  #72 (line in Coconut source)


def isRegularFileType(found: DirType) -> bool:  #79 (line in Coconut source)
    """
    isRegularFileType :: DirType -> Bool
    """  #82 (line in Coconut source)
    return found == RegularFileType  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRegularFileType)  #79 (line in Coconut source)


def isSymbolicLinkType(found: DirType) -> bool:  #86 (line in Coconut source)
    """
    isSymbolicLinkType :: DirType -> Bool
    """  #89 (line in Coconut source)
    return found == SymbolicLinkType  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymbolicLinkType)  #86 (line in Coconut source)


def isSocketType(found: DirType) -> bool:  #93 (line in Coconut source)
    """
    isSocketType :: DirType -> Bool
    """  #96 (line in Coconut source)
    return found == SocketType  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSocketType)  #93 (line in Coconut source)


def isWhiteoutType(found: DirType) -> bool:  #100 (line in Coconut source)
    """
    isWhiteoutType :: DirType -> Bool
    """  #103 (line in Coconut source)
    return found == WhiteoutType  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isWhiteoutType)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def getRealDirType(status: IO[FileStatus], found: DirType) -> IO[DirType]:  #107 (line in Coconut source)
    """
    getRealDirType :: IO FileStatus -> DirType -> IO DirType
    -- asks for the file's status if its type isn't known, or if it's a
    --  symbolic link, whose type is that of the file it goes to
    """  #112 (line in Coconut source)
    if found in (UnknownType, SymbolicLinkType):  #115 (line in Coconut source)
        return _coconut_tail_call_of(status.__fmap__)(lambda s: DirType(_stat.S_IFMT(fileMode(s)) >> 12))  #114 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(found)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRealDirType)  #107 (line in Coconut source)


class DirEnt(_coconut.NamedTuple("DirEnt", [("name", '_coconut.typing.Union[str, bytes]'), ("type_", 'DirType')])):  #120 (line in Coconut source)
    """
    newtype DirEnt
    -- a name in a directory, and what it is
    """  #124 (line in Coconut source)


    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('name', 'type_')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        name: _coconut.typing.Union[str, bytes]  #120 (line in Coconut source)
        type_: DirType  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, type_,) = _coconut.data_field_getters(2)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'type_'))  #120 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def dirEntName(entry: DirEnt) -> IO[T.Any]:  #127 (line in Coconut source)
    """
    dirEntName :: DirEnt -> IO CString
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(entry.name)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirEntName)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def dirEntType(entry: DirEnt) -> IO[DirType]:  #134 (line in Coconut source)
    """
    dirEntType :: DirEnt -> IO DirType
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(entry.type_)  #138 (line in Coconut source)


# Reading directories:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirEntType)  #134 (line in Coconut source)


class _Listing(_coconut.NamedTuple("_Listing", [("entries", '_coconut.typing.Sequence[DirEnt]'), ("position", 'int')])):  #144 (line in Coconut source)
    """What a directory had when it was opened, or begun again."""  #145 (line in Coconut source)


    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('entries', 'position')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        entries: _coconut.typing.Sequence[DirEnt]  #144 (line in Coconut source)
        position: int  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries, position,) = _coconut.data_field_getters(2)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries', 'position'))  #144 (line in Coconut source)

class DirStream(_coconut.NamedTuple("DirStream", [("path", 'T.Any'), ("state", 'IORef[Maybe[_Listing]]')])):  #148 (line in Coconut source)
    """
    newtype DirStream
    -- a directory that's being read, until it's closed
    """  #152 (line in Coconut source)


    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('path', 'state')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        path: T.Any  #148 (line in Coconut source)
        state: IORef[Maybe[_Listing]]  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, state,) = _coconut.data_field_getters(2)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'state'))  #148 (line in Coconut source)

if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def _type_of(entry: T.Any) -> DirType:  #155 (line in Coconut source)
        """What the system already said that an entry is."""  #155 (line in Coconut source)

        _coconut_case_entry_0 = entry  #158 (line in Coconut source)
        if _coconut_case_entry_0.is_symlink():  #158 (line in Coconut source)
            return SymbolicLinkType  #158 (line in Coconut source)
        _coconut_case_entry_1 = entry  #159 (line in Coconut source)
        if _coconut_case_entry_1.is_dir(follow_symlinks=False):  #159 (line in Coconut source)
            return DirectoryType  #159 (line in Coconut source)
        _coconut_case_entry_2 = entry  #160 (line in Coconut source)
        if _coconut_case_entry_2.is_file(follow_symlinks=False):  #160 (line in Coconut source)
            return RegularFileType  #160 (line in Coconut source)
        return _looked_up(entry)  #161 (line in Coconut source)


else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('0 entry', {"entry": 'T.Any', "return": 'DirType'})  #155 (line in Coconut source)
    def _type_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """What the system already said that an entry is."""  #155 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
        if not _coconut_match_check_0:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("entry" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("entry")  #158 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_0  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #158 (line in Coconut source)
                if entry.is_symlink():  #158 (line in Coconut source)

                    return SymbolicLinkType  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_0 = False  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("entry" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("entry")  #159 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_1  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #159 (line in Coconut source)
                if entry.is_dir(follow_symlinks=False):  #159 (line in Coconut source)

                    return DirectoryType  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut_match_check_0 = False  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("entry" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("entry")  #160 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_2  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #160 (line in Coconut source)
                if entry.is_file(follow_symlinks=False):  #160 (line in Coconut source)

                    return RegularFileType  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_0 = False  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("entry" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("entry")  #161 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_3  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #161 (line in Coconut source)

                return _coconut_tail_call_of(_looked_up)(entry)  #161 (line in Coconut source)



        if _coconut_match_check_0 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_of', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




def _looked_up(entry: T.Any) -> DirType:  #164 (line in Coconut source)
    try:  #165 (line in Coconut source)
        return DirType(_stat.S_IFMT(entry.stat(follow_symlinks=False).st_mode) >> 12)  #166 (line in Coconut source)
    except OSError:  #167 (line in Coconut source)
        return UnknownType  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_looked_up)  #164 (line in Coconut source)


def _listing(path: T.Any) -> _Listing:  #171 (line in Coconut source)
    with _os.scandir(path) as entries:  #172 (line in Coconut source)
        return _Listing((*(  #173 (line in Coconut source)
                    DirEnt(name, DirectoryType)  #176 (line in Coconut source)
                    for name in (  #177 (line in Coconut source)
                        (b".", b"..") if (_coconut.isinstance)(path, bytes) else (".", ".."))),  #178 (line in Coconut source)
                *(DirEnt(entry.name, _type_of(entry)) for entry in entries)), 0)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listing)  #171 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def openDirStream(path: _Path) -> IO[DirStream]:  #187 (line in Coconut source)
    """
    openDirStream :: FilePath -> IO DirStream
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("openDirStream", lambda: DirStream(path, IORef(Just(_listing(path)))))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openDirStream)  #187 (line in Coconut source)


def _opened(stream: DirStream) -> _Listing:  #194 (line in Coconut source)
    _coconut_case_match_to_0 = stream.state._value  #194 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #195 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #195 (line in Coconut source)
        _coconut_match_set_name_listing = _coconut.unmatched  #195 (line in Coconut source)
        listing = _coconut.unmatched  #195 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #195 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #195 (line in Coconut source)
            _coconut_match_set_name_listing = _coconut_match_temp_4[0]  #195 (line in Coconut source)
            _coconut_case_match_check_0 = True  #195 (line in Coconut source)
    if _coconut_case_match_check_0:  #195 (line in Coconut source)
        listing = _coconut_match_set_name_listing  #195 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #195 (line in Coconut source)
        return listing  #195 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #196 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #196 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #196 (line in Coconut source)
                _coconut_case_match_check_0 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #196 (line in Coconut source)
            (_coconut_raise)(OSError(_errno.EBADF, _os.strerror(_errno.EBADF)))  #196 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #194 (line in Coconut source)
                _coconut.match_already_handled()  #194 (line in Coconut source)
            else:  #194 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #194 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #194 (line in Coconut source)

    raise _coconut_MatchError('def _opened(stream: DirStream) -> _Listing = match stream.state._value:', _coconut_case_match_to_0)  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #194 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _next(stream: DirStream) -> Maybe[DirEnt]:  #199 (line in Coconut source)
    listing = _opened(stream)  #200 (line in Coconut source)
    if listing.position >= len(listing.entries):  #201 (line in Coconut source)
        return nothing  #202 (line in Coconut source)
    _move(stream, listing.position + 1)  #203 (line in Coconut source)
    return _coconut_tail_call_of(Just)(listing.entries[listing.position])  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #199 (line in Coconut source)


def _move(stream: DirStream, position: int) -> None:  #207 (line in Coconut source)
    stream.state._value = Just(_opened(stream)._replace(position=position))  # NOQA (how far it has been read)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #207 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def readDirStreamMaybe(stream: DirStream) -> IO[Maybe[T.Any]]:  #211 (line in Coconut source)
    """
    readDirStreamMaybe :: DirStream -> IO (Maybe FilePath)
    -- the next name, which may also be "." or "..", or Nothing at the end
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("readDirStream", lambda: _next(stream).__fmap__(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDirStreamMaybe)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def readDirStream(stream: DirStream) -> IO[T.Any]:  #219 (line in Coconut source)
    """
    readDirStream :: DirStream -> IO FilePath
    -- the next name, or "" at the end
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(readDirStreamMaybe(stream).__fmap__)(  #224 (line in Coconut source)
        lambda found: found.x if (isinstance)(found, Just) else type(stream.path)())  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDirStream)  #219 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def readDirStreamWith(func: _coconut.typing.Callable[[DirEnt], IO[_coconut_typevar_A_0]], stream: DirStream) -> IO[Maybe[_coconut_typevar_A_0]]:  #229 (line in Coconut source)
    """
    readDirStreamWith :: (DirEnt -> IO a) -> DirStream -> IO (Maybe a)
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(system_call("readDirStreamWith", lambda: _next(stream)).__bind__)(_coconut_partial(_with, func))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDirStreamWith)  #229 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def _with(func: _coconut.typing.Callable[[DirEnt], IO[_coconut_typevar_A_1]], found: Maybe[DirEnt]) -> IO[Maybe[_coconut_typevar_A_1]]:  #236 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #236 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #236 (line in Coconut source)
                pass  #236 (line in Coconut source)
            else:  #236 (line in Coconut source)
                _coconut.match_must_be_total(found)  #236 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #238 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #238 (line in Coconut source)
            return func(entry).__fmap__(Just)  #238 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #239 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #239 (line in Coconut source)
            return IO.__pure__(nothing)  #239 (line in Coconut source)


        raise _coconut.NotImplementedError  #236 (line in Coconut source)
else:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    @_coconut_match_params('2 func, found', {"found": 'Maybe[DirEnt]'})  #236 (line in Coconut source)
    def _with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not _coconut_match_check_1:  #238 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #238 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #238 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_7[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_1 = True  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #238 (line in Coconut source)
                        _coconut_match_check_1 = None  #238 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                func = _coconut_match_set_name_func  #238 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #238 (line in Coconut source)

                return _coconut_tail_call_of(func(entry).__fmap__)(Just)  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            if _coconut_match_args_len == 2:  #239 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #239 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #239 (line in Coconut source)
                        _coconut_match_check_1 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(nothing)  #239 (line in Coconut source)



        if not _coconut_match_check_1:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #236 (line in Coconut source)




def _rewind(stream: DirStream) -> None:  #242 (line in Coconut source)
    _opened(stream)  #243 (line in Coconut source)
    stream.state._value = Just(_listing(stream.path))  # NOQA (it begins again)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rewind)  #242 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def rewindDirStream(stream: DirStream) -> IO[Unit]:  #247 (line in Coconut source)
    """
    rewindDirStream :: DirStream -> IO ()
    -- begins again, with what's in the directory now
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("rewindDirStream", lambda: _rewind(stream))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewindDirStream)  #247 (line in Coconut source)


def _close(stream: DirStream) -> None:  #255 (line in Coconut source)
    _opened(stream)  #256 (line in Coconut source)
    stream.state._value = nothing  # NOQA (it's closed)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #255 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def closeDirStream(stream: DirStream) -> IO[Unit]:  #260 (line in Coconut source)
    """
    closeDirStream :: DirStream -> IO ()
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("closeDirStream", lambda: _close(stream))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeDirStream)  #260 (line in Coconut source)


@deriving(Ord, Read)  #267 (line in Coconut source)
class DirStreamOffset(_coconut.NamedTuple("DirStreamOffset", [("offset", 'int')])):  #268 (line in Coconut source)
    """
    newtype DirStreamOffset = DirStreamOffset COff
    """  #271 (line in Coconut source)


    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('offset',)  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        offset: int  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset,) = _coconut.data_field_getters(1)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset',))  #268 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def tellDirStream(stream: DirStream) -> IO[DirStreamOffset]:  #274 (line in Coconut source)
    """
    tellDirStream :: DirStream -> IO DirStreamOffset
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("tellDirStream", lambda: DirStreamOffset(_opened(stream).position))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tellDirStream)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def seekDirStream(stream: DirStream, offset: DirStreamOffset) -> IO[Unit]:  #281 (line in Coconut source)
    """
    seekDirStream :: DirStream -> DirStreamOffset -> IO ()
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("seekDirStream", lambda: _move(stream, offset.offset))  #285 (line in Coconut source)


# Making, removing, and being in them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seekDirStream)  #281 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def createDirectory(path: _Path, mode: int) -> IO[Unit]:  #291 (line in Coconut source)
    """
    createDirectory :: FilePath -> FileMode -> IO ()
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("createDirectory", lambda: _os.mkdir(path, mode))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectory)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def removeDirectory(path: _Path) -> IO[Unit]:  #298 (line in Coconut source)
    """
    removeDirectory :: FilePath -> IO ()
    -- it has to be empty
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("removeDirectory", lambda: _os.rmdir(path))  #303 (line in Coconut source)


#: getWorkingDirectory :: IO FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirectory)  #298 (line in Coconut source)


getWorkingDirectory: IO[str] = system_call("getWorkingDirectory", lambda: _os.getcwd())  #307 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #307 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def changeWorkingDirectory(path: _Path) -> IO[Unit]:  #310 (line in Coconut source)
    """
    changeWorkingDirectory :: FilePath -> IO ()
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("changeWorkingDirectory", lambda: _os.chdir(path))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeWorkingDirectory)  #310 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def changeWorkingDirectoryFd(fd: int) -> IO[Unit]:  #317 (line in Coconut source)
    """
    changeWorkingDirectoryFd :: Fd -> IO ()
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("changeWorkingDirectoryFd", lambda: _os.fchdir(fd))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeWorkingDirectoryFd)  #317 (line in Coconut source)


__all__ = [  #324 (line in Coconut source)
    "BlockDeviceType",  #325 (line in Coconut source)
    "changeWorkingDirectory",  #326 (line in Coconut source)
    "changeWorkingDirectoryFd",  #327 (line in Coconut source)
    "CharacterDeviceType",  #328 (line in Coconut source)
    "closeDirStream",  #329 (line in Coconut source)
    "createDirectory",  #330 (line in Coconut source)
    "DirectoryType",  #331 (line in Coconut source)
    "DirEnt",  #332 (line in Coconut source)
    "dirEntName",  #333 (line in Coconut source)
    "dirEntType",  #334 (line in Coconut source)
    "DirStream",  #335 (line in Coconut source)
    "DirStreamOffset",  #336 (line in Coconut source)
    "DirType",  #337 (line in Coconut source)
    "getRealDirType",  #338 (line in Coconut source)
    "getWorkingDirectory",  #339 (line in Coconut source)
    "isBlockDeviceType",  #340 (line in Coconut source)
    "isCharacterDeviceType",  #341 (line in Coconut source)
    "isDirectoryType",  #342 (line in Coconut source)
    "isNamedPipeType",  #343 (line in Coconut source)
    "isRegularFileType",  #344 (line in Coconut source)
    "isSocketType",  #345 (line in Coconut source)
    "isSymbolicLinkType",  #346 (line in Coconut source)
    "isUnknownType",  #347 (line in Coconut source)
    "isWhiteoutType",  #348 (line in Coconut source)
    "NamedPipeType",  #349 (line in Coconut source)
    "openDirStream",  #350 (line in Coconut source)
    "readDirStream",  #351 (line in Coconut source)
    "readDirStreamMaybe",  #352 (line in Coconut source)
    "readDirStreamWith",  #353 (line in Coconut source)
    "RegularFileType",  #354 (line in Coconut source)
    "removeDirectory",  #355 (line in Coconut source)
    "rewindDirStream",  #356 (line in Coconut source)
    "seekDirStream",  #357 (line in Coconut source)
    "SocketType",  #358 (line in Coconut source)
    "SymbolicLinkType",  #359 (line in Coconut source)
    "tellDirStream",  #360 (line in Coconut source)
    "UnknownType",  #361 (line in Coconut source)
    "WhiteoutType"]  #362 (line in Coconut source)
