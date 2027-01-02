#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a2bf45c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Posix/Files/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.Files: files' modes, owners, times, links, and everything else
that's known about them. Paths may be strs or bytes.
    from prelude.System.Posix.Files import fileMode, getFileStatus
    getFileStatus("/etc/passwd").__fmap__(fileMode)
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



import ctypes as _ctypes  #8 (line in Coconut source)
import errno as _errno  #9 (line in Coconut source)
import os as _os  #10 (line in Coconut source)
import stat as _stat  #11 (line in Coconut source)
import struct as _struct  #12 (line in Coconut source)
import sys as _sys  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import _to_pico  #19 (line in Coconut source)
from prelude.System.Posix.Internal import maybe_fd  #20 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #20 (line in Coconut source)
from prelude.System.Posix.Internal import system_call_  #20 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", '_coconut.typing.Union[str, bytes]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Union[str, bytes]', _coconut.globals())  #22 (line in Coconut source)



# Modes:

#: nullFileMode :: FileMode
nullFileMode: int = 0  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)

#: ownerReadMode :: FileMode
ownerReadMode: int = _stat.S_IRUSR  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)

#: ownerWriteMode :: FileMode
ownerWriteMode: int = _stat.S_IWUSR  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)

#: ownerExecuteMode :: FileMode
ownerExecuteMode: int = _stat.S_IXUSR  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)

#: groupReadMode :: FileMode
groupReadMode: int = _stat.S_IRGRP  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: groupWriteMode :: FileMode
groupWriteMode: int = _stat.S_IWGRP  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

#: groupExecuteMode :: FileMode
groupExecuteMode: int = _stat.S_IXGRP  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)

#: otherReadMode :: FileMode
otherReadMode: int = _stat.S_IROTH  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

#: otherWriteMode :: FileMode
otherWriteMode: int = _stat.S_IWOTH  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)

#: otherExecuteMode :: FileMode
otherExecuteMode: int = _stat.S_IXOTH  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)

#: setUserIDMode :: FileMode
setUserIDMode: int = _stat.S_ISUID  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: setGroupIDMode :: FileMode
setGroupIDMode: int = _stat.S_ISGID  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

#: stdFileMode :: FileMode
#: -- everyone may read and write, which setFileCreationMask takes away from
stdFileMode: int = 0o666  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)

#: ownerModes :: FileMode
ownerModes: int = _stat.S_IRWXU  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)

#: groupModes :: FileMode
groupModes: int = _stat.S_IRWXG  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: otherModes :: FileMode
otherModes: int = _stat.S_IRWXO  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: accessModes :: FileMode
accessModes: int = ownerModes | groupModes | otherModes  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)

#: fileTypeModes :: FileMode
#: -- the part of a mode that says what kind of file it is
fileTypeModes: int = 0o170000  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)

#: blockSpecialMode :: FileMode
blockSpecialMode: int = _stat.S_IFBLK  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)

#: characterSpecialMode :: FileMode
characterSpecialMode: int = _stat.S_IFCHR  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)

#: namedPipeMode :: FileMode
namedPipeMode: int = _stat.S_IFIFO  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)

#: regularFileMode :: FileMode
regularFileMode: int = _stat.S_IFREG  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: directoryMode :: FileMode
directoryMode: int = _stat.S_IFDIR  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: symbolicLinkMode :: FileMode
symbolicLinkMode: int = _stat.S_IFLNK  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

#: socketMode :: FileMode
socketMode: int = _stat.S_IFSOCK  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


def unionFileModes(a: int, b: int) -> int:  #105 (line in Coconut source)
    """
    unionFileModes :: FileMode -> FileMode -> FileMode
    """  #108 (line in Coconut source)
    return a | b  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionFileModes)  #105 (line in Coconut source)


def intersectFileModes(a: int, b: int) -> int:  #112 (line in Coconut source)
    """
    intersectFileModes :: FileMode -> FileMode -> FileMode
    """  #115 (line in Coconut source)
    return a & b  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectFileModes)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def setFileMode(path: _Path, mode: int) -> IO[Unit]:  #119 (line in Coconut source)
    """
    setFileMode :: FilePath -> FileMode -> IO ()
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setFileMode", lambda: _os.chmod(path, mode))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFileMode)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def setFdMode(fd: int, mode: int) -> IO[Unit]:  #126 (line in Coconut source)
    """
    setFdMode :: Fd -> FileMode -> IO ()
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setFdMode", lambda: _os.fchmod(fd, mode))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFdMode)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def setFileCreationMask(mask: int) -> IO[int]:  #133 (line in Coconut source)
    """
    setFileCreationMask :: FileMode -> IO FileMode
    -- what new files' modes don't have; returns what it was
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("setFileCreationMask", lambda: _os.umask(mask))  #138 (line in Coconut source)


# Whether a file is there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFileCreationMask)  #133 (line in Coconut source)


def _accessible(path: _Path, mode: int) -> bool:  #144 (line in Coconut source)
    """Whether a file can be accessed; if there's no such file, that's an error."""  #145 (line in Coconut source)
    if _os.access(path, mode):  #146 (line in Coconut source)
        return True  #147 (line in Coconut source)
    _os.stat(path)  #148 (line in Coconut source)
    return False  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accessible)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def fileAccess(path: _Path, read: bool, write: bool, execute: bool) -> IO[bool]:  #152 (line in Coconut source)
    """
    fileAccess :: FilePath -> Bool -> Bool -> Bool -> IO Bool
    -- whether the real user may read, write, and execute a file
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(system_call)(  #157 (line in Coconut source)
        "fileAccess",  #158 (line in Coconut source)
        lambda: _accessible(  #159 (line in Coconut source)
            path, _os.R_OK * read | _os.W_OK * write | _os.X_OK * execute))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileAccess)  #152 (line in Coconut source)


def _exists(path: _Path) -> bool:  #165 (line in Coconut source)
    try:  #166 (line in Coconut source)
        _os.stat(path)  #167 (line in Coconut source)
        return True  #168 (line in Coconut source)
    except FileNotFoundError:  #169 (line in Coconut source)
        return False  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exists)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def fileExist(path: _Path) -> IO[bool]:  #173 (line in Coconut source)
    """
    fileExist :: FilePath -> IO Bool
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("fileExist", lambda: _exists(path))  #177 (line in Coconut source)


# What's known about files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileExist)  #173 (line in Coconut source)


class FileStatus(_coconut.NamedTuple("FileStatus", [("stat", 'T.Any')])):  #183 (line in Coconut source)
    """
    data FileStatus
    -- what stat says about a file: Python's os.stat_result
    """  #187 (line in Coconut source)


    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('stat',)  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        stat: T.Any  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stat,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stat',))  #183 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def _maybe(x: T.Any) -> Maybe[T.Any]:  #190 (line in Coconut source)
    if x is None:  #190 (line in Coconut source)
        return nothing  #190 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #190 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _posix_time(ns: int) -> NominalDiffTime:  #193 (line in Coconut source)
    return _coconut_tail_call_of(NominalDiffTime)(ns * 1000)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix_time)  #193 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def getFileStatus(path: _Path) -> IO[FileStatus]:  #196 (line in Coconut source)
    """
    getFileStatus :: FilePath -> IO FileStatus
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getFileStatus", lambda: FileStatus(_os.stat(path)))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileStatus)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def getFdStatus(fd: int) -> IO[FileStatus]:  #203 (line in Coconut source)
    """
    getFdStatus :: Fd -> IO FileStatus
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getFdStatus", lambda: FileStatus(_os.fstat(fd)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFdStatus)  #203 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def getSymbolicLinkStatus(path: _Path) -> IO[FileStatus]:  #210 (line in Coconut source)
    """
    getSymbolicLinkStatus :: FilePath -> IO FileStatus
    -- of a symbolic link itself, rather than of where it goes
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getSymbolicLinkStatus", lambda: FileStatus(_os.lstat(path)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSymbolicLinkStatus)  #210 (line in Coconut source)


def deviceID(status: FileStatus) -> int:  #218 (line in Coconut source)
    """
    deviceID :: FileStatus -> DeviceID
    """  #221 (line in Coconut source)
    return status.stat.st_dev  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deviceID)  #218 (line in Coconut source)


def fileID(status: FileStatus) -> int:  #225 (line in Coconut source)
    """
    fileID :: FileStatus -> FileID
    """  #228 (line in Coconut source)
    return status.stat.st_ino  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileID)  #225 (line in Coconut source)


def fileMode(status: FileStatus) -> int:  #232 (line in Coconut source)
    """
    fileMode :: FileStatus -> FileMode
    """  #235 (line in Coconut source)
    return status.stat.st_mode  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileMode)  #232 (line in Coconut source)


def linkCount(status: FileStatus) -> int:  #239 (line in Coconut source)
    """
    linkCount :: FileStatus -> LinkCount
    """  #242 (line in Coconut source)
    return status.stat.st_nlink  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkCount)  #239 (line in Coconut source)


def fileOwner(status: FileStatus) -> int:  #246 (line in Coconut source)
    """
    fileOwner :: FileStatus -> UserID
    """  #249 (line in Coconut source)
    return status.stat.st_uid  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileOwner)  #246 (line in Coconut source)


def fileGroup(status: FileStatus) -> int:  #253 (line in Coconut source)
    """
    fileGroup :: FileStatus -> GroupID
    """  #256 (line in Coconut source)
    return status.stat.st_gid  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileGroup)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def specialDeviceID(status: FileStatus) -> int:  #260 (line in Coconut source)
    """
    specialDeviceID :: FileStatus -> DeviceID
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(status.stat, "st_rdev", 0)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(specialDeviceID)  #260 (line in Coconut source)


def fileSize(status: FileStatus) -> int:  #267 (line in Coconut source)
    """
    fileSize :: FileStatus -> FileOffset
    """  #270 (line in Coconut source)
    return status.stat.st_size  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileSize)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def fileBlocks(status: FileStatus) -> Maybe[int]:  #274 (line in Coconut source)
    """
    fileBlocks :: FileStatus -> Maybe CBlkCnt
    -- of 512 bytes each
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_maybe)(getattr(status.stat, "st_blocks", None))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileBlocks)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def fileBlockSize(status: FileStatus) -> Maybe[int]:  #282 (line in Coconut source)
    """
    fileBlockSize :: FileStatus -> Maybe CBlkSize
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_maybe)(getattr(status.stat, "st_blksize", None))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileBlockSize)  #282 (line in Coconut source)


def accessTime(status: FileStatus) -> int:  #289 (line in Coconut source)
    """
    accessTime :: FileStatus -> EpochTime
    """  #292 (line in Coconut source)
    return status.stat.st_atime_ns // 1000000000  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accessTime)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def accessTimeHiRes(status: FileStatus) -> NominalDiffTime:  #296 (line in Coconut source)
    """
    accessTimeHiRes :: FileStatus -> POSIXTime
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.stat.st_atime_ns)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accessTimeHiRes)  #296 (line in Coconut source)


def modificationTime(status: FileStatus) -> int:  #303 (line in Coconut source)
    """
    modificationTime :: FileStatus -> EpochTime
    """  #306 (line in Coconut source)
    return status.stat.st_mtime_ns // 1000000000  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modificationTime)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def modificationTimeHiRes(status: FileStatus) -> NominalDiffTime:  #310 (line in Coconut source)
    """
    modificationTimeHiRes :: FileStatus -> POSIXTime
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.stat.st_mtime_ns)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modificationTimeHiRes)  #310 (line in Coconut source)


def statusChangeTime(status: FileStatus) -> int:  #317 (line in Coconut source)
    """
    statusChangeTime :: FileStatus -> EpochTime
    """  #320 (line in Coconut source)
    return status.stat.st_ctime_ns // 1000000000  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusChangeTime)  #317 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def statusChangeTimeHiRes(status: FileStatus) -> NominalDiffTime:  #324 (line in Coconut source)
    """
    statusChangeTimeHiRes :: FileStatus -> POSIXTime
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.stat.st_ctime_ns)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusChangeTimeHiRes)  #324 (line in Coconut source)


def isBlockDevice(status: FileStatus) -> bool:  #331 (line in Coconut source)
    """
    isBlockDevice :: FileStatus -> Bool
    """  #334 (line in Coconut source)
    return (intersectFileModes)(fileMode(status), fileTypeModes) == blockSpecialMode  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isBlockDevice)  #331 (line in Coconut source)


def isCharacterDevice(status: FileStatus) -> bool:  #338 (line in Coconut source)
    """
    isCharacterDevice :: FileStatus -> Bool
    """  #341 (line in Coconut source)
    return (intersectFileModes)(fileMode(status), fileTypeModes) == characterSpecialMode  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCharacterDevice)  #338 (line in Coconut source)


def isNamedPipe(status: FileStatus) -> bool:  #345 (line in Coconut source)
    """
    isNamedPipe :: FileStatus -> Bool
    """  #348 (line in Coconut source)
    return (intersectFileModes)(fileMode(status), fileTypeModes) == namedPipeMode  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNamedPipe)  #345 (line in Coconut source)


def isRegularFile(status: FileStatus) -> bool:  #352 (line in Coconut source)
    """
    isRegularFile :: FileStatus -> Bool
    """  #355 (line in Coconut source)
    return (intersectFileModes)(fileMode(status), fileTypeModes) == regularFileMode  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRegularFile)  #352 (line in Coconut source)


def isDirectory(status: FileStatus) -> bool:  #359 (line in Coconut source)
    """
    isDirectory :: FileStatus -> Bool
    """  #362 (line in Coconut source)
    return (intersectFileModes)(fileMode(status), fileTypeModes) == directoryMode  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDirectory)  #359 (line in Coconut source)


def isSymbolicLink(status: FileStatus) -> bool:  #366 (line in Coconut source)
    """
    isSymbolicLink :: FileStatus -> Bool
    """  #369 (line in Coconut source)
    return (intersectFileModes)(fileMode(status), fileTypeModes) == symbolicLinkMode  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymbolicLink)  #366 (line in Coconut source)


def isSocket(status: FileStatus) -> bool:  #373 (line in Coconut source)
    """
    isSocket :: FileStatus -> Bool
    """  #376 (line in Coconut source)
    return (intersectFileModes)(fileMode(status), fileTypeModes) == socketMode  #377 (line in Coconut source)


# What Linux knows besides that:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSocket)  #373 (line in Coconut source)


class _Flags():  #383 (line in Coconut source)
    """Sets of bits, which are joined with |, or as the monoid that they are."""  #384 (line in Coconut source)
    __slots__ = ()  #385 (line in Coconut source)

    @_coconut_tco  #387 (line in Coconut source)
    def __or__(self, other: T.Any) -> T.Any:  #387 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #387 (line in Coconut source)


    @_coconut_tco  # type: ignore  #389 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  # type: ignore  #389 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(self[0] | other[0])  # type: ignore  #389 (line in Coconut source)


    @classmethod  #391 (line in Coconut source)
    @_coconut_tco  # type: ignore  #392 (line in Coconut source)
    def __mempty__(cls) -> T.Any:  # type: ignore  #392 (line in Coconut source)
        return _coconut_tail_call_of(cls)(0)  # type: ignore  #392 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #392 (line in Coconut source)

@deriving(Ord, Read)  #395 (line in Coconut source)
class StatxFlags(_coconut.NamedTuple("StatxFlags", [("flags", 'int')]), _Flags):  #396 (line in Coconut source)
    """
    newtype StatxFlags = StatxFlags CInt
    """  #399 (line in Coconut source)


    __slots__ = ()  #396 (line in Coconut source)
    _coconut_is_data = True  #396 (line in Coconut source)
    __match_args__ = ('flags',)  #396 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #396 (line in Coconut source)
    def __eq__(self, other):  #396 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #396 (line in Coconut source)
    def __hash__(self):  #396 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #396 (line in Coconut source)
    if not TYPE_CHECKING:  #396 (line in Coconut source)
        flags: int  #396 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #396 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #396 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #396 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #396 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #396 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flags,) = _coconut.data_field_getters(1)  #396 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #396 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #396 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #396 (line in Coconut source)
        __iter_getitem__ = None  #396 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flags',))  #396 (line in Coconut source)

@deriving(Ord, Read)  #402 (line in Coconut source)
class StatxMask(_coconut.NamedTuple("StatxMask", [("mask", 'int')]), _Flags):  #403 (line in Coconut source)
    """
    newtype StatxMask = StatxMask CInt
    -- what statx should find out
    """  #407 (line in Coconut source)


    __slots__ = ()  #403 (line in Coconut source)
    _coconut_is_data = True  #403 (line in Coconut source)
    __match_args__ = ('mask',)  #403 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #403 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #403 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #403 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
    def __eq__(self, other):  #403 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #403 (line in Coconut source)
    def __hash__(self):  #403 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        mask: int  #403 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mask,) = _coconut.data_field_getters(1)  #403 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #403 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #403 (line in Coconut source)
        __iter_getitem__ = None  #403 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mask',))  #403 (line in Coconut source)

EmptyPath: StatxFlags = StatxFlags(0x1000)  #410 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #410 (line in Coconut source)
NoAutoMount: StatxFlags = StatxFlags(0x800)  #411 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #411 (line in Coconut source)
SymlinkNoFollow: StatxFlags = StatxFlags(0x100)  #412 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #412 (line in Coconut source)
SyncAsStat: StatxFlags = StatxFlags(0)  #413 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #413 (line in Coconut source)
ForceSync: StatxFlags = StatxFlags(0x2000)  #414 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #414 (line in Coconut source)
DontSync: StatxFlags = StatxFlags(0x4000)  #415 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #415 (line in Coconut source)

#: defaultStatxFlags :: StatxFlags
defaultStatxFlags: StatxFlags = StatxFlags(0)  #418 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #418 (line in Coconut source)

StatxType: StatxMask = StatxMask(1)  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)
StatxMode: StatxMask = StatxMask(2)  #421 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #421 (line in Coconut source)
StatxNlink: StatxMask = StatxMask(4)  #422 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #422 (line in Coconut source)
StatxUid: StatxMask = StatxMask(8)  #423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)
StatxGid: StatxMask = StatxMask(0x10)  #424 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #424 (line in Coconut source)
StatxAtime: StatxMask = StatxMask(0x20)  #425 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #425 (line in Coconut source)
StatxMtime: StatxMask = StatxMask(0x40)  #426 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)
StatxCtime: StatxMask = StatxMask(0x80)  #427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)
StatxIno: StatxMask = StatxMask(0x100)  #428 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #428 (line in Coconut source)
StatxSize: StatxMask = StatxMask(0x200)  #429 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #429 (line in Coconut source)
StatxBlocks: StatxMask = StatxMask(0x400)  #430 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #430 (line in Coconut source)
StatxBasicStats: StatxMask = StatxMask(0x7FF)  #431 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #431 (line in Coconut source)
StatxBtime: StatxMask = StatxMask(0x800)  #432 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #432 (line in Coconut source)
StatxMntId: StatxMask = StatxMask(0x1000)  #433 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #433 (line in Coconut source)
StatxAll: StatxMask = StatxMask(0xFFF)  #434 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)

#: defaultStatxMask :: StatxMask
defaultStatxMask: StatxMask = StatxMask(0)  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)


class ExtendedFileStatus(_coconut.NamedTuple("ExtendedFileStatus", [("mask", 'int'), ("blksize", 'int'), ("attributes", 'int'), ("nlink", 'int'), ("uid", 'int'), ("gid", 'int'), ("mode", 'int'), ("ino", 'int'), ("size", 'int'), ("blocks", 'int'), ("attributes_mask", 'int'), ("atime", 'NominalDiffTime'), ("btime", 'NominalDiffTime'), ("ctime", 'NominalDiffTime'), ("mtime", 'NominalDiffTime'), ("rdev", 'int'), ("dev", 'int'), ("mnt_id", 'int')])):  #440 (line in Coconut source)
    """
    data ExtendedFileStatus
    -- what statx says about a file, which also knows when it was created
    """  #463 (line in Coconut source)


    #: C's struct statx: numbers, four times, devices, and the mount
    __slots__ = ()  #440 (line in Coconut source)
    _coconut_is_data = True  #440 (line in Coconut source)
    __match_args__ = ('mask', 'blksize', 'attributes', 'nlink', 'uid', 'gid', 'mode', 'ino', 'size', 'blocks', 'attributes_mask', 'atime', 'btime', 'ctime', 'mtime', 'rdev', 'dev', 'mnt_id')  #440 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #440 (line in Coconut source)
    def __eq__(self, other):  #440 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #440 (line in Coconut source)
    def __hash__(self):  #440 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #440 (line in Coconut source)
    if not TYPE_CHECKING:  #440 (line in Coconut source)
        mask: int  #440 (line in Coconut source)
        blksize: int  #440 (line in Coconut source)
        attributes: int  #440 (line in Coconut source)
        nlink: int  #440 (line in Coconut source)
        uid: int  #440 (line in Coconut source)
        gid: int  #440 (line in Coconut source)
        mode: int  #440 (line in Coconut source)
        ino: int  #440 (line in Coconut source)
        size: int  #440 (line in Coconut source)
        blocks: int  #440 (line in Coconut source)
        attributes_mask: int  #440 (line in Coconut source)
        atime: NominalDiffTime  #440 (line in Coconut source)
        btime: NominalDiffTime  #440 (line in Coconut source)
        ctime: NominalDiffTime  #440 (line in Coconut source)
        mtime: NominalDiffTime  #440 (line in Coconut source)
        rdev: int  #440 (line in Coconut source)
        dev: int  #440 (line in Coconut source)
        mnt_id: int  #440 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #440 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #440 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #440 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #440 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #440 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mask, blksize, attributes, nlink, uid, gid, mode, ino, size, blocks, attributes_mask, atime, btime, ctime, mtime, rdev, dev, mnt_id,) = _coconut.data_field_getters(18)  #440 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #440 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mask', 'blksize', 'attributes', 'nlink', 'uid', 'gid', 'mode', 'ino', 'size', 'blocks', 'attributes_mask', 'atime', 'btime', 'ctime', 'mtime', 'rdev', 'dev', 'mnt_id'))  #440 (line in Coconut source)

_STATX = _struct.Struct("=IIQIIIHHQQQQ" + "qIi" * 4 + "IIIIQ")  #467 (line in Coconut source)


def _extended(data: bytes) -> ExtendedFileStatus:  #470 (line in Coconut source)
    _coconut_where_fields_0: T.Any = _STATX.unpack_from(data)  #483 (line in Coconut source)


    #: haveStatx :: Bool
    return (T.cast(T.Any, ExtendedFileStatus)(  #471 (line in Coconut source)
            *_coconut_where_fields_0[:7],  #472 (line in Coconut source)
            *_coconut_where_fields_0[8:12], *(  #473 (line in Coconut source)
                _posix_time(seconds * 1000000000 + ns)  #475 (line in Coconut source)
                for seconds, ns, _ in groupsof(3, _coconut_where_fields_0[12:24])),  #476 (line in Coconut source)
            _os.makedev(_coconut_where_fields_0[24], _coconut_where_fields_0[25]),  #478 (line in Coconut source)
            _os.makedev(_coconut_where_fields_0[26], _coconut_where_fields_0[27]), _coconut_where_fields_0[28]))  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extended)  #470 (line in Coconut source)


haveStatx: bool = (  #487 (line in Coconut source)
    _sys.platform.startswith("linux") and hasattr(_ctypes.CDLL(None), "statx"))  #488 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #487 (line in Coconut source)

#: Linux's AT_FDCWD: paths start from the current directory
_AT_FDCWD = -100  #492 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def _statx(dirfd: _coconut.typing.Optional[int], path: _Path, flags: int, mask: int) -> ExtendedFileStatus:  #495 (line in Coconut source)
    buffer = _ctypes.create_string_buffer(256)  #496 (line in Coconut source)
    statx: T.Any = _ctypes.CDLL(None, use_errno=True).statx  #497 (line in Coconut source)
    if statx(  #498 (line in Coconut source)
        (_AT_FDCWD if dirfd is None else dirfd), _os.fsencode(path), flags, _ctypes.c_uint(mask), buffer):  #499 (line in Coconut source)
        code = _ctypes.get_errno()  #501 (line in Coconut source)
        raise OSError(code, _os.strerror(code), path)  #502 (line in Coconut source)
    return _coconut_tail_call_of(_extended)(buffer.raw)  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statx)  #495 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def getExtendedFileStatus(  #506 (line in Coconut source)
    dirfd: Maybe[int],  #507 (line in Coconut source)
    path: _Path,  #508 (line in Coconut source)
    flags: StatxFlags,  #509 (line in Coconut source)
    mask: StatxMask  #510 (line in Coconut source)
    ) -> IO[ExtendedFileStatus]:  #511 (line in Coconut source)
    """
    getExtendedFileStatus :: Maybe Fd -> FilePath -> StatxFlags -> StatxMask
                          -> IO ExtendedFileStatus
    -- a path that isn't absolute starts from the directory, if there's one;
    --  only for Linux (haveStatx)
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(system_call)(  #518 (line in Coconut source)
        "getExtendedFileStatus",  #519 (line in Coconut source)
        lambda: _statx(maybe_fd(dirfd), path, flags.flags, mask.mask))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExtendedFileStatus)  #506 (line in Coconut source)


def fileBlockSizeX(status: ExtendedFileStatus) -> int:  #524 (line in Coconut source)
    """
    fileBlockSizeX :: ExtendedFileStatus -> CBlkSize
    """  #527 (line in Coconut source)
    return status.blksize  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileBlockSizeX)  #524 (line in Coconut source)


def linkCountX(status: ExtendedFileStatus) -> int:  #531 (line in Coconut source)
    """
    linkCountX :: ExtendedFileStatus -> CNlink
    """  #534 (line in Coconut source)
    return status.nlink  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkCountX)  #531 (line in Coconut source)


def fileOwnerX(status: ExtendedFileStatus) -> int:  #538 (line in Coconut source)
    """
    fileOwnerX :: ExtendedFileStatus -> UserID
    """  #541 (line in Coconut source)
    return status.uid  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileOwnerX)  #538 (line in Coconut source)


def fileGroupX(status: ExtendedFileStatus) -> int:  #545 (line in Coconut source)
    """
    fileGroupX :: ExtendedFileStatus -> GroupID
    """  #548 (line in Coconut source)
    return status.gid  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileGroupX)  #545 (line in Coconut source)


def fileModeX(status: ExtendedFileStatus) -> int:  #552 (line in Coconut source)
    """
    fileModeX :: ExtendedFileStatus -> FileMode
    """  #555 (line in Coconut source)
    return status.mode  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileModeX)  #552 (line in Coconut source)


def fileIDX(status: ExtendedFileStatus) -> int:  #559 (line in Coconut source)
    """
    fileIDX :: ExtendedFileStatus -> FileID
    """  #562 (line in Coconut source)
    return status.ino  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileIDX)  #559 (line in Coconut source)


def fileSizeX(status: ExtendedFileStatus) -> int:  #566 (line in Coconut source)
    """
    fileSizeX :: ExtendedFileStatus -> Word64
    """  #569 (line in Coconut source)
    return status.size  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileSizeX)  #566 (line in Coconut source)


def fileBlocksX(status: ExtendedFileStatus) -> int:  #573 (line in Coconut source)
    """
    fileBlocksX :: ExtendedFileStatus -> Word64
    """  #576 (line in Coconut source)
    return status.blocks  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileBlocksX)  #573 (line in Coconut source)


def deviceIDX(status: ExtendedFileStatus) -> int:  #580 (line in Coconut source)
    """
    deviceIDX :: ExtendedFileStatus -> DeviceID
    """  #583 (line in Coconut source)
    return status.dev  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deviceIDX)  #580 (line in Coconut source)


def specialDeviceIDX(status: ExtendedFileStatus) -> int:  #587 (line in Coconut source)
    """
    specialDeviceIDX :: ExtendedFileStatus -> DeviceID
    """  #590 (line in Coconut source)
    return status.rdev  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(specialDeviceIDX)  #587 (line in Coconut source)


def mountIDX(status: ExtendedFileStatus) -> int:  #594 (line in Coconut source)
    """
    mountIDX :: ExtendedFileStatus -> Word64
    """  #597 (line in Coconut source)
    return status.mnt_id  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mountIDX)  #594 (line in Coconut source)


def accessTimeHiResX(status: ExtendedFileStatus) -> NominalDiffTime:  #601 (line in Coconut source)
    """
    accessTimeHiResX :: ExtendedFileStatus -> POSIXTime
    """  #604 (line in Coconut source)
    return status.atime  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accessTimeHiResX)  #601 (line in Coconut source)


def creationTimeHiResX(status: ExtendedFileStatus) -> NominalDiffTime:  #608 (line in Coconut source)
    """
    creationTimeHiResX :: ExtendedFileStatus -> POSIXTime
    """  #611 (line in Coconut source)
    return status.btime  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(creationTimeHiResX)  #608 (line in Coconut source)


def modificationTimeHiResX(status: ExtendedFileStatus) -> NominalDiffTime:  #615 (line in Coconut source)
    """
    modificationTimeHiResX :: ExtendedFileStatus -> POSIXTime
    """  #618 (line in Coconut source)
    return status.mtime  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modificationTimeHiResX)  #615 (line in Coconut source)


def statusChangeTimeHiResX(status: ExtendedFileStatus) -> NominalDiffTime:  #622 (line in Coconut source)
    """
    statusChangeTimeHiResX :: ExtendedFileStatus -> POSIXTime
    """  #625 (line in Coconut source)
    return status.ctime  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusChangeTimeHiResX)  #622 (line in Coconut source)


def fileCompressedX(status: ExtendedFileStatus) -> bool:  #629 (line in Coconut source)
    """
    fileCompressedX :: ExtendedFileStatus -> Bool
    """  #632 (line in Coconut source)
    return bool(status.attributes & 0x4)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileCompressedX)  #629 (line in Coconut source)


def fileImmutableX(status: ExtendedFileStatus) -> bool:  #636 (line in Coconut source)
    """
    fileImmutableX :: ExtendedFileStatus -> Bool
    """  #639 (line in Coconut source)
    return bool(status.attributes & 0x10)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileImmutableX)  #636 (line in Coconut source)


def fileAppendX(status: ExtendedFileStatus) -> bool:  #643 (line in Coconut source)
    """
    fileAppendX :: ExtendedFileStatus -> Bool
    """  #646 (line in Coconut source)
    return bool(status.attributes & 0x20)  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileAppendX)  #643 (line in Coconut source)


def fileNoDumpX(status: ExtendedFileStatus) -> bool:  #650 (line in Coconut source)
    """
    fileNoDumpX :: ExtendedFileStatus -> Bool
    """  #653 (line in Coconut source)
    return bool(status.attributes & 0x40)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileNoDumpX)  #650 (line in Coconut source)


def fileEncryptedX(status: ExtendedFileStatus) -> bool:  #657 (line in Coconut source)
    """
    fileEncryptedX :: ExtendedFileStatus -> Bool
    """  #660 (line in Coconut source)
    return bool(status.attributes & 0x800)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileEncryptedX)  #657 (line in Coconut source)


def fileVerityX(status: ExtendedFileStatus) -> bool:  #664 (line in Coconut source)
    """
    fileVerityX :: ExtendedFileStatus -> Bool
    """  #667 (line in Coconut source)
    return bool(status.attributes & 0x100000)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileVerityX)  #664 (line in Coconut source)


def fileDaxX(status: ExtendedFileStatus) -> bool:  #671 (line in Coconut source)
    """
    fileDaxX :: ExtendedFileStatus -> Bool
    """  #674 (line in Coconut source)
    return bool(status.attributes & 0x200000)  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileDaxX)  #671 (line in Coconut source)


def isBlockDeviceX(status: ExtendedFileStatus) -> bool:  #678 (line in Coconut source)
    """
    isBlockDeviceX :: ExtendedFileStatus -> Bool
    """  #681 (line in Coconut source)
    return (intersectFileModes)(status.mode, fileTypeModes) == blockSpecialMode  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isBlockDeviceX)  #678 (line in Coconut source)


def isCharacterDeviceX(status: ExtendedFileStatus) -> bool:  #685 (line in Coconut source)
    """
    isCharacterDeviceX :: ExtendedFileStatus -> Bool
    """  #688 (line in Coconut source)
    return (intersectFileModes)(status.mode, fileTypeModes) == characterSpecialMode  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCharacterDeviceX)  #685 (line in Coconut source)


def isNamedPipeX(status: ExtendedFileStatus) -> bool:  #692 (line in Coconut source)
    """
    isNamedPipeX :: ExtendedFileStatus -> Bool
    """  #695 (line in Coconut source)
    return (intersectFileModes)(status.mode, fileTypeModes) == namedPipeMode  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNamedPipeX)  #692 (line in Coconut source)


def isRegularFileX(status: ExtendedFileStatus) -> bool:  #699 (line in Coconut source)
    """
    isRegularFileX :: ExtendedFileStatus -> Bool
    """  #702 (line in Coconut source)
    return (intersectFileModes)(status.mode, fileTypeModes) == regularFileMode  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRegularFileX)  #699 (line in Coconut source)


def isDirectoryX(status: ExtendedFileStatus) -> bool:  #706 (line in Coconut source)
    """
    isDirectoryX :: ExtendedFileStatus -> Bool
    """  #709 (line in Coconut source)
    return (intersectFileModes)(status.mode, fileTypeModes) == directoryMode  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDirectoryX)  #706 (line in Coconut source)


def isSymbolicLinkX(status: ExtendedFileStatus) -> bool:  #713 (line in Coconut source)
    """
    isSymbolicLinkX :: ExtendedFileStatus -> Bool
    """  #716 (line in Coconut source)
    return (intersectFileModes)(status.mode, fileTypeModes) == symbolicLinkMode  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymbolicLinkX)  #713 (line in Coconut source)


def isSocketX(status: ExtendedFileStatus) -> bool:  #720 (line in Coconut source)
    """
    isSocketX :: ExtendedFileStatus -> Bool
    """  #723 (line in Coconut source)
    return (intersectFileModes)(status.mode, fileTypeModes) == socketMode  #724 (line in Coconut source)


# Making files, and links to them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSocketX)  #720 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def createNamedPipe(path: _Path, mode: int) -> IO[Unit]:  #730 (line in Coconut source)
    """
    createNamedPipe :: FilePath -> FileMode -> IO ()
    """  #733 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("createNamedPipe", lambda: _os.mkfifo(path, mode))  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createNamedPipe)  #730 (line in Coconut source)


@_coconut_tco  #737 (line in Coconut source)
def createDevice(path: _Path, mode: int, device: int) -> IO[Unit]:  #737 (line in Coconut source)
    """
    createDevice :: FilePath -> FileMode -> DeviceID -> IO ()
    -- the mode says what kind of file to make, such as regularFileMode
    """  #741 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("createDevice", lambda: _os.mknod(path, mode, device))  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDevice)  #737 (line in Coconut source)


@_coconut_tco  #745 (line in Coconut source)
def createLink(path: _Path, new: _Path) -> IO[Unit]:  #745 (line in Coconut source)
    """
    createLink :: FilePath -> FilePath -> IO ()
    -- new is another name for the same file
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("createLink", lambda: _os.link(path, new))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createLink)  #745 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def removeLink(path: _Path) -> IO[Unit]:  #753 (line in Coconut source)
    """
    removeLink :: FilePath -> IO ()
    -- removes a file's name, and the file if it has no other
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("removeLink", lambda: _os.unlink(path))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeLink)  #753 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def createSymbolicLink(path: _Path, new: _Path) -> IO[Unit]:  #761 (line in Coconut source)
    """
    createSymbolicLink :: FilePath -> FilePath -> IO ()
    -- new goes to path, whether there's a file or not
    """  #765 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("createSymbolicLink", lambda: _os.symlink(path, new))  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSymbolicLink)  #761 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", 'str', 'bytes', infer_variance=True)  #769 (line in Coconut source)

@_coconut_tco  #772 (line in Coconut source)
def readSymbolicLink(path: _coconut_typevar_P_0) -> IO[_coconut_typevar_P_0]:  #769 (line in Coconut source)
    """
    readSymbolicLink :: FilePath -> IO FilePath
    """  #772 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("readSymbolicLink", lambda: _os.readlink(path))  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSymbolicLink)  #769 (line in Coconut source)


@_coconut_tco  #776 (line in Coconut source)
def rename(old: _Path, new: _Path) -> IO[Unit]:  #776 (line in Coconut source)
    """
    rename :: FilePath -> FilePath -> IO ()
    -- replaces new, if there is one, in one step
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("rename", lambda: _os.rename(old, new))  #781 (line in Coconut source)


# Changing what belongs to files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rename)  #776 (line in Coconut source)


@_coconut_tco  #787 (line in Coconut source)
def setOwnerAndGroup(path: _Path, uid: int, gid: int) -> IO[Unit]:  #787 (line in Coconut source)
    """
    setOwnerAndGroup :: FilePath -> UserID -> GroupID -> IO ()
    -- -1 leaves one as it is
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setOwnerAndGroup", lambda: _os.chown(path, uid, gid))  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerAndGroup)  #787 (line in Coconut source)


@_coconut_tco  #795 (line in Coconut source)
def setFdOwnerAndGroup(fd: int, uid: int, gid: int) -> IO[Unit]:  #795 (line in Coconut source)
    """
    setFdOwnerAndGroup :: Fd -> UserID -> GroupID -> IO ()
    """  #798 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setFdOwnerAndGroup", lambda: _os.fchown(fd, uid, gid))  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFdOwnerAndGroup)  #795 (line in Coconut source)


@_coconut_tco  #802 (line in Coconut source)
def setSymbolicLinkOwnerAndGroup(path: _Path, uid: int, gid: int) -> IO[Unit]:  #802 (line in Coconut source)
    """
    setSymbolicLinkOwnerAndGroup :: FilePath -> UserID -> GroupID -> IO ()
    """  #805 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setSymbolicLinkOwnerAndGroup", lambda: _os.lchown(path, uid, gid))  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSymbolicLinkOwnerAndGroup)  #802 (line in Coconut source)


def _nanoseconds(*times: NominalDiffTime) -> T.Any:  #809 (line in Coconut source)
    return tuple(  #809 (line in Coconut source)
        (_to_pico(t) // 1000 for t in times))  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nanoseconds)  #809 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def setFileTimes(path: _Path, access: int, modification: int) -> IO[Unit]:  #814 (line in Coconut source)
    """
    setFileTimes :: FilePath -> EpochTime -> EpochTime -> IO ()
    """  #817 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setFileTimes", lambda: _os.utime(path, (access, modification)))  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFileTimes)  #814 (line in Coconut source)


@_coconut_tco  #821 (line in Coconut source)
def setFileTimesHiRes(  #821 (line in Coconut source)
    path: _Path,  #822 (line in Coconut source)
    access: NominalDiffTime,  #823 (line in Coconut source)
    modification: NominalDiffTime  #824 (line in Coconut source)
    ) -> IO[Unit]:  #825 (line in Coconut source)
    """
    setFileTimesHiRes :: FilePath -> POSIXTime -> POSIXTime -> IO ()
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)(  #829 (line in Coconut source)
        "setFileTimesHiRes", lambda: _os.utime(path, ns=_nanoseconds(access, modification)))  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFileTimesHiRes)  #821 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def setFdTimesHiRes(  #834 (line in Coconut source)
    fd: int,  #835 (line in Coconut source)
    access: NominalDiffTime,  #836 (line in Coconut source)
    modification: NominalDiffTime  #837 (line in Coconut source)
    ) -> IO[Unit]:  #838 (line in Coconut source)
    """
    setFdTimesHiRes :: Fd -> POSIXTime -> POSIXTime -> IO ()
    """  #841 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)(  #842 (line in Coconut source)
        "setFdTimesHiRes", lambda: _os.utime(fd, ns=_nanoseconds(access, modification)))  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFdTimesHiRes)  #834 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def setSymbolicLinkTimesHiRes(  #847 (line in Coconut source)
    path: _Path,  #848 (line in Coconut source)
    access: NominalDiffTime,  #849 (line in Coconut source)
    modification: NominalDiffTime  #850 (line in Coconut source)
    ) -> IO[Unit]:  #851 (line in Coconut source)
    """
    setSymbolicLinkTimesHiRes :: FilePath -> POSIXTime -> POSIXTime -> IO ()
    """  #854 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)(  #855 (line in Coconut source)
        "setSymbolicLinkTimesHiRes",  #856 (line in Coconut source)
        lambda: _os.utime(  #857 (line in Coconut source)
            path, ns=_nanoseconds(access, modification), follow_symlinks=False))  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSymbolicLinkTimesHiRes)  #847 (line in Coconut source)


@_coconut_tco  #863 (line in Coconut source)
def touchFile(path: _Path) -> IO[Unit]:  #863 (line in Coconut source)
    """
    touchFile :: FilePath -> IO ()
    -- sets both times to now
    """  #867 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("touchFile", lambda: _os.utime(path))  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touchFile)  #863 (line in Coconut source)


@_coconut_tco  #871 (line in Coconut source)
def touchFd(fd: int) -> IO[Unit]:  #871 (line in Coconut source)
    """
    touchFd :: Fd -> IO ()
    """  #874 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("touchFd", lambda: _os.utime(fd))  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touchFd)  #871 (line in Coconut source)


@_coconut_tco  #878 (line in Coconut source)
def touchSymbolicLink(path: _Path) -> IO[Unit]:  #878 (line in Coconut source)
    """
    touchSymbolicLink :: FilePath -> IO ()
    """  #881 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("touchSymbolicLink", lambda: _os.utime(path, follow_symlinks=False))  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touchSymbolicLink)  #878 (line in Coconut source)


@_coconut_tco  #885 (line in Coconut source)
def setFileSize(path: _Path, size: int) -> IO[Unit]:  #885 (line in Coconut source)
    """
    setFileSize :: FilePath -> FileOffset -> IO ()
    """  #888 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setFileSize", lambda: _os.truncate(path, size))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFileSize)  #885 (line in Coconut source)


@_coconut_tco  #892 (line in Coconut source)
def setFdSize(fd: int, size: int) -> IO[Unit]:  #892 (line in Coconut source)
    """
    setFdSize :: Fd -> FileOffset -> IO ()
    """  #895 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setFdSize", lambda: _os.ftruncate(fd, size))  #896 (line in Coconut source)


# The limits of file systems:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFdSize)  #892 (line in Coconut source)


class _coconut_union_PathVar(_coconut.union_base):  #902 (line in Coconut source)
    """
    data PathVar = FileSizeBits | LinkLimit | InputLineLimit | ...
    """  #905 (line in Coconut source)
    __slots__ = ()  #902 (line in Coconut source)
    if TYPE_CHECKING:  #902 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FileSizeBits], _coconut.typing.Type[LinkLimit], _coconut.typing.Type[InputLineLimit], _coconut.typing.Type[InputQueueLimit], _coconut.typing.Type[FileNameLimit], _coconut.typing.Type[PathNameLimit], _coconut.typing.Type[PipeBufferLimit], _coconut.typing.Type[SymbolicLinkLimit], _coconut.typing.Type[SetOwnerAndGroupIsRestricted], _coconut.typing.Type[FileNamesAreNotTruncated], _coconut.typing.Type[VDisableChar], _coconut.typing.Type[AsyncIOAvailable], _coconut.typing.Type[PrioIOAvailable], _coconut.typing.Type[SyncIOAvailable]], ...]]'  #902 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PathVar]]'  #902 (line in Coconut source)
    else:  #902 (line in Coconut source)
        _coconut_union_variants = ('FileSizeBits', 'LinkLimit', 'InputLineLimit', 'InputQueueLimit', 'FileNameLimit', 'PathNameLimit', 'PipeBufferLimit', 'SymbolicLinkLimit', 'SetOwnerAndGroupIsRestricted', 'FileNamesAreNotTruncated', 'VDisableChar', 'AsyncIOAvailable', 'PrioIOAvailable', 'SyncIOAvailable')  #902 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PathVar = _coconut.class_named(_coconut_py_str('PathVar'))(_coconut_union_PathVar)  #902 (line in Coconut source)
class FileSizeBits(_coconut_union_PathVar, _coconut.collections.namedtuple("FileSizeBits", ()), _coconut.union_variant):  #906 (line in Coconut source)
    __slots__ = ()  #906 (line in Coconut source)
    _coconut_is_data = True  #906 (line in Coconut source)
    __match_args__ = ()  #906 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #906 (line in Coconut source)
    def __eq__(self, other):  #906 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #906 (line in Coconut source)
    def __hash__(self):  #906 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #906 (line in Coconut source)
    if not TYPE_CHECKING:  #906 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #906 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #906 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #906 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #906 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #906 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #906 (line in Coconut source)

class LinkLimit(_coconut_union_PathVar, _coconut.collections.namedtuple("LinkLimit", ()), _coconut.union_variant):  #907 (line in Coconut source)
    __slots__ = ()  #907 (line in Coconut source)
    _coconut_is_data = True  #907 (line in Coconut source)
    __match_args__ = ()  #907 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #907 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #907 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #907 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #907 (line in Coconut source)
    def __eq__(self, other):  #907 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #907 (line in Coconut source)
    def __hash__(self):  #907 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #907 (line in Coconut source)
    if not TYPE_CHECKING:  #907 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #907 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #907 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #907 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #907 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #907 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #907 (line in Coconut source)

class InputLineLimit(_coconut_union_PathVar, _coconut.collections.namedtuple("InputLineLimit", ()), _coconut.union_variant):  #908 (line in Coconut source)
    __slots__ = ()  #908 (line in Coconut source)
    _coconut_is_data = True  #908 (line in Coconut source)
    __match_args__ = ()  #908 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #908 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #908 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #908 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #908 (line in Coconut source)
    def __eq__(self, other):  #908 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #908 (line in Coconut source)
    def __hash__(self):  #908 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #908 (line in Coconut source)
    if not TYPE_CHECKING:  #908 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #908 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #908 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #908 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #908 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #908 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #908 (line in Coconut source)

class InputQueueLimit(_coconut_union_PathVar, _coconut.collections.namedtuple("InputQueueLimit", ()), _coconut.union_variant):  #909 (line in Coconut source)
    __slots__ = ()  #909 (line in Coconut source)
    _coconut_is_data = True  #909 (line in Coconut source)
    __match_args__ = ()  #909 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #909 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #909 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #909 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #909 (line in Coconut source)
    def __eq__(self, other):  #909 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #909 (line in Coconut source)
    def __hash__(self):  #909 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #909 (line in Coconut source)
    if not TYPE_CHECKING:  #909 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #909 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #909 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #909 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #909 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #909 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #909 (line in Coconut source)

class FileNameLimit(_coconut_union_PathVar, _coconut.collections.namedtuple("FileNameLimit", ()), _coconut.union_variant):  #910 (line in Coconut source)
    __slots__ = ()  #910 (line in Coconut source)
    _coconut_is_data = True  #910 (line in Coconut source)
    __match_args__ = ()  #910 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #910 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #910 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #910 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #910 (line in Coconut source)
    def __eq__(self, other):  #910 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #910 (line in Coconut source)
    def __hash__(self):  #910 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #910 (line in Coconut source)
    if not TYPE_CHECKING:  #910 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #910 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #910 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #910 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #910 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #910 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #910 (line in Coconut source)

class PathNameLimit(_coconut_union_PathVar, _coconut.collections.namedtuple("PathNameLimit", ()), _coconut.union_variant):  #911 (line in Coconut source)
    __slots__ = ()  #911 (line in Coconut source)
    _coconut_is_data = True  #911 (line in Coconut source)
    __match_args__ = ()  #911 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #911 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #911 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #911 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #911 (line in Coconut source)
    def __eq__(self, other):  #911 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #911 (line in Coconut source)
    def __hash__(self):  #911 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #911 (line in Coconut source)
    if not TYPE_CHECKING:  #911 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #911 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #911 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #911 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #911 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #911 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #911 (line in Coconut source)

class PipeBufferLimit(_coconut_union_PathVar, _coconut.collections.namedtuple("PipeBufferLimit", ()), _coconut.union_variant):  #912 (line in Coconut source)
    __slots__ = ()  #912 (line in Coconut source)
    _coconut_is_data = True  #912 (line in Coconut source)
    __match_args__ = ()  #912 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #912 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #912 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #912 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #912 (line in Coconut source)
    def __eq__(self, other):  #912 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #912 (line in Coconut source)
    def __hash__(self):  #912 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #912 (line in Coconut source)
    if not TYPE_CHECKING:  #912 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #912 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #912 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #912 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #912 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #912 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #912 (line in Coconut source)

class SymbolicLinkLimit(_coconut_union_PathVar, _coconut.collections.namedtuple("SymbolicLinkLimit", ()), _coconut.union_variant):  #913 (line in Coconut source)
    __slots__ = ()  #913 (line in Coconut source)
    _coconut_is_data = True  #913 (line in Coconut source)
    __match_args__ = ()  #913 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #913 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #913 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #913 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #913 (line in Coconut source)
    def __eq__(self, other):  #913 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #913 (line in Coconut source)
    def __hash__(self):  #913 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #913 (line in Coconut source)
    if not TYPE_CHECKING:  #913 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #913 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #913 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #913 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #913 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #913 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #913 (line in Coconut source)

class SetOwnerAndGroupIsRestricted(_coconut_union_PathVar, _coconut.collections.namedtuple("SetOwnerAndGroupIsRestricted", ()), _coconut.union_variant):  #914 (line in Coconut source)
    __slots__ = ()  #914 (line in Coconut source)
    _coconut_is_data = True  #914 (line in Coconut source)
    __match_args__ = ()  #914 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #914 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #914 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #914 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #914 (line in Coconut source)
    def __eq__(self, other):  #914 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #914 (line in Coconut source)
    def __hash__(self):  #914 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #914 (line in Coconut source)
    if not TYPE_CHECKING:  #914 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #914 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #914 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #914 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #914 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #914 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #914 (line in Coconut source)

class FileNamesAreNotTruncated(_coconut_union_PathVar, _coconut.collections.namedtuple("FileNamesAreNotTruncated", ()), _coconut.union_variant):  #915 (line in Coconut source)
    __slots__ = ()  #915 (line in Coconut source)
    _coconut_is_data = True  #915 (line in Coconut source)
    __match_args__ = ()  #915 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #915 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #915 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #915 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #915 (line in Coconut source)
    def __eq__(self, other):  #915 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #915 (line in Coconut source)
    def __hash__(self):  #915 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #915 (line in Coconut source)
    if not TYPE_CHECKING:  #915 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #915 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #915 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #915 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #915 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #915 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #915 (line in Coconut source)

class VDisableChar(_coconut_union_PathVar, _coconut.collections.namedtuple("VDisableChar", ()), _coconut.union_variant):  #916 (line in Coconut source)
    __slots__ = ()  #916 (line in Coconut source)
    _coconut_is_data = True  #916 (line in Coconut source)
    __match_args__ = ()  #916 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #916 (line in Coconut source)
    def __eq__(self, other):  #916 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #916 (line in Coconut source)
    def __hash__(self):  #916 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #916 (line in Coconut source)
    if not TYPE_CHECKING:  #916 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #916 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #916 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #916 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #916 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #916 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #916 (line in Coconut source)

class AsyncIOAvailable(_coconut_union_PathVar, _coconut.collections.namedtuple("AsyncIOAvailable", ()), _coconut.union_variant):  #917 (line in Coconut source)
    __slots__ = ()  #917 (line in Coconut source)
    _coconut_is_data = True  #917 (line in Coconut source)
    __match_args__ = ()  #917 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #917 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #917 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #917 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #917 (line in Coconut source)
    def __eq__(self, other):  #917 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #917 (line in Coconut source)
    def __hash__(self):  #917 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #917 (line in Coconut source)
    if not TYPE_CHECKING:  #917 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #917 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #917 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #917 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #917 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #917 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #917 (line in Coconut source)

class PrioIOAvailable(_coconut_union_PathVar, _coconut.collections.namedtuple("PrioIOAvailable", ()), _coconut.union_variant):  #918 (line in Coconut source)
    __slots__ = ()  #918 (line in Coconut source)
    _coconut_is_data = True  #918 (line in Coconut source)
    __match_args__ = ()  #918 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #918 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #918 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #918 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #918 (line in Coconut source)
    def __eq__(self, other):  #918 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #918 (line in Coconut source)
    def __hash__(self):  #918 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #918 (line in Coconut source)
    if not TYPE_CHECKING:  #918 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #918 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #918 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #918 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #918 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #918 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #918 (line in Coconut source)

class SyncIOAvailable(_coconut_union_PathVar, _coconut.collections.namedtuple("SyncIOAvailable", ()), _coconut.union_variant):  #919 (line in Coconut source)
    __slots__ = ()  #919 (line in Coconut source)
    _coconut_is_data = True  #919 (line in Coconut source)
    __match_args__ = ()  #919 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #919 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #919 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #919 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #919 (line in Coconut source)
    def __eq__(self, other):  #919 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #919 (line in Coconut source)
    def __hash__(self):  #919 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #919 (line in Coconut source)
    if not TYPE_CHECKING:  #919 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #919 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #919 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #919 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #919 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #919 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #919 (line in Coconut source)



if TYPE_CHECKING:  #902 (line in Coconut source)
    PathVar: _coconut.typing.TypeAlias = FileSizeBits | LinkLimit | InputLineLimit | InputQueueLimit | FileNameLimit | PathNameLimit | PipeBufferLimit | SymbolicLinkLimit | SetOwnerAndGroupIsRestricted | FileNamesAreNotTruncated | VDisableChar | AsyncIOAvailable | PrioIOAvailable | SyncIOAvailable  #902 (line in Coconut source)
else:  #902 (line in Coconut source)
    _coconut_union_PathVar.__union_variants__ = (FileSizeBits, LinkLimit, InputLineLimit, InputQueueLimit, FileNameLimit, PathNameLimit, PipeBufferLimit, SymbolicLinkLimit, SetOwnerAndGroupIsRestricted, FileNamesAreNotTruncated, VDisableChar, AsyncIOAvailable, PrioIOAvailable, SyncIOAvailable)  #902 (line in Coconut source)
    _coconut_union_PathVar.__union__ = _coconut_union_PathVar  #902 (line in Coconut source)
    PathVar = _coconut_union_PathVar  #902 (line in Coconut source)

if TYPE_CHECKING:  #922 (line in Coconut source)
    def _pathconf_name(var: PathVar) -> str:  #922 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #922 (line in Coconut source)
            if _coconut.isinstance(var, FileSizeBits) or _coconut.isinstance(var, LinkLimit) or _coconut.isinstance(var, InputLineLimit) or _coconut.isinstance(var, InputQueueLimit) or _coconut.isinstance(var, FileNameLimit) or _coconut.isinstance(var, PathNameLimit) or _coconut.isinstance(var, PipeBufferLimit) or _coconut.isinstance(var, SymbolicLinkLimit) or _coconut.isinstance(var, SetOwnerAndGroupIsRestricted) or _coconut.isinstance(var, FileNamesAreNotTruncated) or _coconut.isinstance(var, VDisableChar) or _coconut.isinstance(var, AsyncIOAvailable) or _coconut.isinstance(var, PrioIOAvailable) or _coconut.isinstance(var, SyncIOAvailable):  #922 (line in Coconut source)
                pass  #922 (line in Coconut source)
            else:  #922 (line in Coconut source)
                _coconut.match_must_be_total(var)  #922 (line in Coconut source)
        if _coconut.isinstance(var, FileSizeBits):  #924 (line in Coconut source)
            return "PC_FILESIZEBITS"  #924 (line in Coconut source)
        if _coconut.isinstance(var, LinkLimit):  #925 (line in Coconut source)
            return "PC_LINK_MAX"  #925 (line in Coconut source)
        if _coconut.isinstance(var, InputLineLimit):  #926 (line in Coconut source)
            return "PC_MAX_CANON"  #926 (line in Coconut source)
        if _coconut.isinstance(var, InputQueueLimit):  #927 (line in Coconut source)
            return "PC_MAX_INPUT"  #927 (line in Coconut source)
        if _coconut.isinstance(var, FileNameLimit):  #928 (line in Coconut source)
            return "PC_NAME_MAX"  #928 (line in Coconut source)
        if _coconut.isinstance(var, PathNameLimit):  #929 (line in Coconut source)
            return "PC_PATH_MAX"  #929 (line in Coconut source)
        if _coconut.isinstance(var, PipeBufferLimit):  #930 (line in Coconut source)
            return "PC_PIPE_BUF"  #930 (line in Coconut source)
        if _coconut.isinstance(var, SymbolicLinkLimit):  #931 (line in Coconut source)
            return "PC_SYMLINK_MAX"  #931 (line in Coconut source)
        if _coconut.isinstance(var, SetOwnerAndGroupIsRestricted):  #932 (line in Coconut source)
            return "PC_CHOWN_RESTRICTED"  #932 (line in Coconut source)
        if _coconut.isinstance(var, FileNamesAreNotTruncated):  #933 (line in Coconut source)
            return "PC_NO_TRUNC"  #933 (line in Coconut source)
        if _coconut.isinstance(var, VDisableChar):  #934 (line in Coconut source)
            return "PC_VDISABLE"  #934 (line in Coconut source)
        if _coconut.isinstance(var, AsyncIOAvailable):  #935 (line in Coconut source)
            return "PC_ASYNC_IO"  #935 (line in Coconut source)
        if _coconut.isinstance(var, PrioIOAvailable):  #936 (line in Coconut source)
            return "PC_PRIO_IO"  #936 (line in Coconut source)
        if _coconut.isinstance(var, SyncIOAvailable):  #937 (line in Coconut source)
            return "PC_SYNC_IO"  #937 (line in Coconut source)


        raise _coconut.NotImplementedError  #922 (line in Coconut source)
else:  #922 (line in Coconut source)
    @_coconut_match_params('1 var', {"var": 'PathVar', "return": 'str'})  #922 (line in Coconut source)
    def _pathconf_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #922 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #922 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #922 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #922 (line in Coconut source)
        if not _coconut_match_check_0:  #924 (line in Coconut source)
            if _coconut_match_args_len == 1:  #924 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #924 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FileSizeBits):  #924 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FileSizeBits and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, FileSizeBits, 'FileSizeBits', 0)  #924 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #924 (line in Coconut source)
                        if not _coconut_match_kwargs:  #924 (line in Coconut source)
                            _coconut_match_check_0 = True  #924 (line in Coconut source)
            if _coconut_match_check_0:  #924 (line in Coconut source)

                return "PC_FILESIZEBITS"  #924 (line in Coconut source)

        if not _coconut_match_check_0:  #925 (line in Coconut source)
            if _coconut_match_args_len == 1:  #925 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #925 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LinkLimit):  #925 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is LinkLimit and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, LinkLimit, 'LinkLimit', 0)  #925 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #925 (line in Coconut source)
                        if not _coconut_match_kwargs:  #925 (line in Coconut source)
                            _coconut_match_check_0 = True  #925 (line in Coconut source)
            if _coconut_match_check_0:  #925 (line in Coconut source)

                return "PC_LINK_MAX"  #925 (line in Coconut source)

        if not _coconut_match_check_0:  #926 (line in Coconut source)
            if _coconut_match_args_len == 1:  #926 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #926 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, InputLineLimit):  #926 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is InputLineLimit and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, InputLineLimit, 'InputLineLimit', 0)  #926 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #926 (line in Coconut source)
                        if not _coconut_match_kwargs:  #926 (line in Coconut source)
                            _coconut_match_check_0 = True  #926 (line in Coconut source)
            if _coconut_match_check_0:  #926 (line in Coconut source)

                return "PC_MAX_CANON"  #926 (line in Coconut source)

        if not _coconut_match_check_0:  #927 (line in Coconut source)
            if _coconut_match_args_len == 1:  #927 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #927 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, InputQueueLimit):  #927 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is InputQueueLimit and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, InputQueueLimit, 'InputQueueLimit', 0)  #927 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #927 (line in Coconut source)
                        if not _coconut_match_kwargs:  #927 (line in Coconut source)
                            _coconut_match_check_0 = True  #927 (line in Coconut source)
            if _coconut_match_check_0:  #927 (line in Coconut source)

                return "PC_MAX_INPUT"  #927 (line in Coconut source)

        if not _coconut_match_check_0:  #928 (line in Coconut source)
            if _coconut_match_args_len == 1:  #928 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #928 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, FileNameLimit):  #928 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is FileNameLimit and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, FileNameLimit, 'FileNameLimit', 0)  #928 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #928 (line in Coconut source)
                        if not _coconut_match_kwargs:  #928 (line in Coconut source)
                            _coconut_match_check_0 = True  #928 (line in Coconut source)
            if _coconut_match_check_0:  #928 (line in Coconut source)

                return "PC_NAME_MAX"  #928 (line in Coconut source)

        if not _coconut_match_check_0:  #929 (line in Coconut source)
            if _coconut_match_args_len == 1:  #929 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #929 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, PathNameLimit):  #929 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is PathNameLimit and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, PathNameLimit, 'PathNameLimit', 0)  #929 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #929 (line in Coconut source)
                        if not _coconut_match_kwargs:  #929 (line in Coconut source)
                            _coconut_match_check_0 = True  #929 (line in Coconut source)
            if _coconut_match_check_0:  #929 (line in Coconut source)

                return "PC_PATH_MAX"  #929 (line in Coconut source)

        if not _coconut_match_check_0:  #930 (line in Coconut source)
            if _coconut_match_args_len == 1:  #930 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #930 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, PipeBufferLimit):  #930 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is PipeBufferLimit and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, PipeBufferLimit, 'PipeBufferLimit', 0)  #930 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #930 (line in Coconut source)
                        if not _coconut_match_kwargs:  #930 (line in Coconut source)
                            _coconut_match_check_0 = True  #930 (line in Coconut source)
            if _coconut_match_check_0:  #930 (line in Coconut source)

                return "PC_PIPE_BUF"  #930 (line in Coconut source)

        if not _coconut_match_check_0:  #931 (line in Coconut source)
            if _coconut_match_args_len == 1:  #931 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #931 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, SymbolicLinkLimit):  #931 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is SymbolicLinkLimit and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, SymbolicLinkLimit, 'SymbolicLinkLimit', 0)  #931 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #931 (line in Coconut source)
                        if not _coconut_match_kwargs:  #931 (line in Coconut source)
                            _coconut_match_check_0 = True  #931 (line in Coconut source)
            if _coconut_match_check_0:  #931 (line in Coconut source)

                return "PC_SYMLINK_MAX"  #931 (line in Coconut source)

        if not _coconut_match_check_0:  #932 (line in Coconut source)
            if _coconut_match_args_len == 1:  #932 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #932 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, SetOwnerAndGroupIsRestricted):  #932 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is SetOwnerAndGroupIsRestricted and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, SetOwnerAndGroupIsRestricted, 'SetOwnerAndGroupIsRestricted', 0)  #932 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #932 (line in Coconut source)
                        if not _coconut_match_kwargs:  #932 (line in Coconut source)
                            _coconut_match_check_0 = True  #932 (line in Coconut source)
            if _coconut_match_check_0:  #932 (line in Coconut source)

                return "PC_CHOWN_RESTRICTED"  #932 (line in Coconut source)

        if not _coconut_match_check_0:  #933 (line in Coconut source)
            if _coconut_match_args_len == 1:  #933 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #933 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, FileNamesAreNotTruncated):  #933 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is FileNamesAreNotTruncated and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, FileNamesAreNotTruncated, 'FileNamesAreNotTruncated', 0)  #933 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #933 (line in Coconut source)
                        if not _coconut_match_kwargs:  #933 (line in Coconut source)
                            _coconut_match_check_0 = True  #933 (line in Coconut source)
            if _coconut_match_check_0:  #933 (line in Coconut source)

                return "PC_NO_TRUNC"  #933 (line in Coconut source)

        if not _coconut_match_check_0:  #934 (line in Coconut source)
            if _coconut_match_args_len == 1:  #934 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #934 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, VDisableChar):  #934 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is VDisableChar and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, VDisableChar, 'VDisableChar', 0)  #934 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #934 (line in Coconut source)
                        if not _coconut_match_kwargs:  #934 (line in Coconut source)
                            _coconut_match_check_0 = True  #934 (line in Coconut source)
            if _coconut_match_check_0:  #934 (line in Coconut source)

                return "PC_VDISABLE"  #934 (line in Coconut source)

        if not _coconut_match_check_0:  #935 (line in Coconut source)
            if _coconut_match_args_len == 1:  #935 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #935 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, AsyncIOAvailable):  #935 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is AsyncIOAvailable and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, AsyncIOAvailable, 'AsyncIOAvailable', 0)  #935 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #935 (line in Coconut source)
                        if not _coconut_match_kwargs:  #935 (line in Coconut source)
                            _coconut_match_check_0 = True  #935 (line in Coconut source)
            if _coconut_match_check_0:  #935 (line in Coconut source)

                return "PC_ASYNC_IO"  #935 (line in Coconut source)

        if not _coconut_match_check_0:  #936 (line in Coconut source)
            if _coconut_match_args_len == 1:  #936 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #936 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, PrioIOAvailable):  #936 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is PrioIOAvailable and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, PrioIOAvailable, 'PrioIOAvailable', 0)  #936 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #936 (line in Coconut source)
                        if not _coconut_match_kwargs:  #936 (line in Coconut source)
                            _coconut_match_check_0 = True  #936 (line in Coconut source)
            if _coconut_match_check_0:  #936 (line in Coconut source)

                return "PC_PRIO_IO"  #936 (line in Coconut source)

        if not _coconut_match_check_0:  #937 (line in Coconut source)
            if _coconut_match_args_len == 1:  #937 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #937 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, SyncIOAvailable):  #937 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is SyncIOAvailable and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, SyncIOAvailable, 'SyncIOAvailable', 0)  #937 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #937 (line in Coconut source)
                        if not _coconut_match_kwargs:  #937 (line in Coconut source)
                            _coconut_match_check_0 = True  #937 (line in Coconut source)
            if _coconut_match_check_0:  #937 (line in Coconut source)

                return "PC_SYNC_IO"  #937 (line in Coconut source)



        if _coconut_match_check_0 is False:  #922 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pathconf_name', _coconut_match_args, _coconut_match_kwargs)  #922 (line in Coconut source)




def _path_limit(limit: int) -> int:  #940 (line in Coconut source)
    """A limit, where there is one."""  #941 (line in Coconut source)
    if limit < 0:  #942 (line in Coconut source)
        raise OSError(_errno.EINVAL, "no limit")  #943 (line in Coconut source)
    return limit  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_limit)  #940 (line in Coconut source)


@_coconut_tco  #947 (line in Coconut source)
def getPathVar(path: _Path, var: PathVar) -> IO[int]:  #947 (line in Coconut source)
    """
    getPathVar :: FilePath -> PathVar -> IO Limit
    """  #950 (line in Coconut source)
    return _coconut_tail_call_of(system_call)(  #951 (line in Coconut source)
        "getPathVar", lambda: _path_limit(_os.pathconf(path, _pathconf_name(var))))  #952 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPathVar)  #947 (line in Coconut source)


@_coconut_tco  #956 (line in Coconut source)
def getFdPathVar(fd: int, var: PathVar) -> IO[int]:  #956 (line in Coconut source)
    """
    getFdPathVar :: Fd -> PathVar -> IO Limit
    """  #959 (line in Coconut source)
    return _coconut_tail_call_of(system_call)(  #960 (line in Coconut source)
        "getFdPathVar", lambda: _path_limit(_os.fpathconf(fd, _pathconf_name(var))))  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFdPathVar)  #956 (line in Coconut source)


__all__ = [  #965 (line in Coconut source)
    "accessModes",  #966 (line in Coconut source)
    "accessTime",  #967 (line in Coconut source)
    "accessTimeHiRes",  #968 (line in Coconut source)
    "accessTimeHiResX",  #969 (line in Coconut source)
    "AsyncIOAvailable",  #970 (line in Coconut source)
    "blockSpecialMode",  #971 (line in Coconut source)
    "characterSpecialMode",  #972 (line in Coconut source)
    "createDevice",  #973 (line in Coconut source)
    "createLink",  #974 (line in Coconut source)
    "createNamedPipe",  #975 (line in Coconut source)
    "createSymbolicLink",  #976 (line in Coconut source)
    "creationTimeHiResX",  #977 (line in Coconut source)
    "defaultStatxFlags",  #978 (line in Coconut source)
    "defaultStatxMask",  #979 (line in Coconut source)
    "deviceID",  #980 (line in Coconut source)
    "deviceIDX",  #981 (line in Coconut source)
    "directoryMode",  #982 (line in Coconut source)
    "DontSync",  #983 (line in Coconut source)
    "EmptyPath",  #984 (line in Coconut source)
    "ExtendedFileStatus",  #985 (line in Coconut source)
    "fileAccess",  #986 (line in Coconut source)
    "fileAppendX",  #987 (line in Coconut source)
    "fileBlocks",  #988 (line in Coconut source)
    "fileBlockSize",  #989 (line in Coconut source)
    "fileBlockSizeX",  #990 (line in Coconut source)
    "fileBlocksX",  #991 (line in Coconut source)
    "fileCompressedX",  #992 (line in Coconut source)
    "fileDaxX",  #993 (line in Coconut source)
    "fileEncryptedX",  #994 (line in Coconut source)
    "fileExist",  #995 (line in Coconut source)
    "fileGroup",  #996 (line in Coconut source)
    "fileGroupX",  #997 (line in Coconut source)
    "fileID",  #998 (line in Coconut source)
    "fileIDX",  #999 (line in Coconut source)
    "fileImmutableX",  #1000 (line in Coconut source)
    "fileMode",  #1001 (line in Coconut source)
    "fileModeX",  #1002 (line in Coconut source)
    "FileNameLimit",  #1003 (line in Coconut source)
    "FileNamesAreNotTruncated",  #1004 (line in Coconut source)
    "fileNoDumpX",  #1005 (line in Coconut source)
    "fileOwner",  #1006 (line in Coconut source)
    "fileOwnerX",  #1007 (line in Coconut source)
    "fileSize",  #1008 (line in Coconut source)
    "FileSizeBits",  #1009 (line in Coconut source)
    "fileSizeX",  #1010 (line in Coconut source)
    "FileStatus",  #1011 (line in Coconut source)
    "fileTypeModes",  #1012 (line in Coconut source)
    "fileVerityX",  #1013 (line in Coconut source)
    "ForceSync",  #1014 (line in Coconut source)
    "getExtendedFileStatus",  #1015 (line in Coconut source)
    "getFdPathVar",  #1016 (line in Coconut source)
    "getFdStatus",  #1017 (line in Coconut source)
    "getFileStatus",  #1018 (line in Coconut source)
    "getPathVar",  #1019 (line in Coconut source)
    "getSymbolicLinkStatus",  #1020 (line in Coconut source)
    "groupExecuteMode",  #1021 (line in Coconut source)
    "groupModes",  #1022 (line in Coconut source)
    "groupReadMode",  #1023 (line in Coconut source)
    "groupWriteMode",  #1024 (line in Coconut source)
    "haveStatx",  #1025 (line in Coconut source)
    "InputLineLimit",  #1026 (line in Coconut source)
    "InputQueueLimit",  #1027 (line in Coconut source)
    "intersectFileModes",  #1028 (line in Coconut source)
    "isBlockDevice",  #1029 (line in Coconut source)
    "isBlockDeviceX",  #1030 (line in Coconut source)
    "isCharacterDevice",  #1031 (line in Coconut source)
    "isCharacterDeviceX",  #1032 (line in Coconut source)
    "isDirectory",  #1033 (line in Coconut source)
    "isDirectoryX",  #1034 (line in Coconut source)
    "isNamedPipe",  #1035 (line in Coconut source)
    "isNamedPipeX",  #1036 (line in Coconut source)
    "isRegularFile",  #1037 (line in Coconut source)
    "isRegularFileX",  #1038 (line in Coconut source)
    "isSocket",  #1039 (line in Coconut source)
    "isSocketX",  #1040 (line in Coconut source)
    "isSymbolicLink",  #1041 (line in Coconut source)
    "isSymbolicLinkX",  #1042 (line in Coconut source)
    "linkCount",  #1043 (line in Coconut source)
    "linkCountX",  #1044 (line in Coconut source)
    "LinkLimit",  #1045 (line in Coconut source)
    "modificationTime",  #1046 (line in Coconut source)
    "modificationTimeHiRes",  #1047 (line in Coconut source)
    "modificationTimeHiResX",  #1048 (line in Coconut source)
    "mountIDX",  #1049 (line in Coconut source)
    "namedPipeMode",  #1050 (line in Coconut source)
    "NoAutoMount",  #1051 (line in Coconut source)
    "nullFileMode",  #1052 (line in Coconut source)
    "otherExecuteMode",  #1053 (line in Coconut source)
    "otherModes",  #1054 (line in Coconut source)
    "otherReadMode",  #1055 (line in Coconut source)
    "otherWriteMode",  #1056 (line in Coconut source)
    "ownerExecuteMode",  #1057 (line in Coconut source)
    "ownerModes",  #1058 (line in Coconut source)
    "ownerReadMode",  #1059 (line in Coconut source)
    "ownerWriteMode",  #1060 (line in Coconut source)
    "PathNameLimit",  #1061 (line in Coconut source)
    "PathVar",  #1062 (line in Coconut source)
    "PipeBufferLimit",  #1063 (line in Coconut source)
    "PrioIOAvailable",  #1064 (line in Coconut source)
    "readSymbolicLink",  #1065 (line in Coconut source)
    "regularFileMode",  #1066 (line in Coconut source)
    "removeLink",  #1067 (line in Coconut source)
    "rename",  #1068 (line in Coconut source)
    "setFdMode",  #1069 (line in Coconut source)
    "setFdOwnerAndGroup",  #1070 (line in Coconut source)
    "setFdSize",  #1071 (line in Coconut source)
    "setFdTimesHiRes",  #1072 (line in Coconut source)
    "setFileCreationMask",  #1073 (line in Coconut source)
    "setFileMode",  #1074 (line in Coconut source)
    "setFileSize",  #1075 (line in Coconut source)
    "setFileTimes",  #1076 (line in Coconut source)
    "setFileTimesHiRes",  #1077 (line in Coconut source)
    "setGroupIDMode",  #1078 (line in Coconut source)
    "setOwnerAndGroup",  #1079 (line in Coconut source)
    "SetOwnerAndGroupIsRestricted",  #1080 (line in Coconut source)
    "setSymbolicLinkOwnerAndGroup",  #1081 (line in Coconut source)
    "setSymbolicLinkTimesHiRes",  #1082 (line in Coconut source)
    "setUserIDMode",  #1083 (line in Coconut source)
    "socketMode",  #1084 (line in Coconut source)
    "specialDeviceID",  #1085 (line in Coconut source)
    "specialDeviceIDX",  #1086 (line in Coconut source)
    "statusChangeTime",  #1087 (line in Coconut source)
    "statusChangeTimeHiRes",  #1088 (line in Coconut source)
    "statusChangeTimeHiResX",  #1089 (line in Coconut source)
    "StatxAll",  #1090 (line in Coconut source)
    "StatxAtime",  #1091 (line in Coconut source)
    "StatxBasicStats",  #1092 (line in Coconut source)
    "StatxBlocks",  #1093 (line in Coconut source)
    "StatxBtime",  #1094 (line in Coconut source)
    "StatxCtime",  #1095 (line in Coconut source)
    "StatxFlags",  #1096 (line in Coconut source)
    "StatxGid",  #1097 (line in Coconut source)
    "StatxIno",  #1098 (line in Coconut source)
    "StatxMask",  #1099 (line in Coconut source)
    "StatxMntId",  #1100 (line in Coconut source)
    "StatxMode",  #1101 (line in Coconut source)
    "StatxMtime",  #1102 (line in Coconut source)
    "StatxNlink",  #1103 (line in Coconut source)
    "StatxSize",  #1104 (line in Coconut source)
    "StatxType",  #1105 (line in Coconut source)
    "StatxUid",  #1106 (line in Coconut source)
    "stdFileMode",  #1107 (line in Coconut source)
    "SymbolicLinkLimit",  #1108 (line in Coconut source)
    "symbolicLinkMode",  #1109 (line in Coconut source)
    "SymlinkNoFollow",  #1110 (line in Coconut source)
    "SyncAsStat",  #1111 (line in Coconut source)
    "SyncIOAvailable",  #1112 (line in Coconut source)
    "touchFd",  #1113 (line in Coconut source)
    "touchFile",  #1114 (line in Coconut source)
    "touchSymbolicLink",  #1115 (line in Coconut source)
    "unionFileModes",  #1116 (line in Coconut source)
    "VDisableChar"]  #1117 (line in Coconut source)
