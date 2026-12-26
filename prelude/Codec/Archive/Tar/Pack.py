#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c82a64f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Pack.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Pack: entries for the files on this system.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import os as _os  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import raiseProblem  #10 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import encodeLongNames  #11 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entry  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import LinkTarget  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NormalFile  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import TarPath  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import directoryEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import executableFilePermissions  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import ordinaryFilePermissions  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import simpleEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import symlinkEntry  #12 (line in Coconut source)


# Finding files:


def _contents(top: str, path: str) -> _coconut.typing.Iterable[str]:  #29 (line in Coconut source)
    """What's in a directory, with the contents of each one after it."""  #30 (line in Coconut source)
    names = sorted(_os.listdir(_os.path.join(top, path)))  #31 (line in Coconut source)
    return flatten((_with_contents(top, _os.path.join(path, name)) for name in names))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #29 (line in Coconut source)


def _with_contents(top: str, path: str) -> _coconut.typing.Iterable[str]:  #35 (line in Coconut source)
    """path, and if it's a directory, what's in it."""  #36 (line in Coconut source)
    here = _os.path.join(top, path)  #37 (line in Coconut source)
    if _os.path.islink(here) or not _os.path.isdir(here):  #38 (line in Coconut source)
        return [path,]  #39 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [_os.path.join(path, ""),], lambda: _contents(top, path))))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_contents)  #35 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def getDirectoryContentsRecursive(top: str) -> IO[T.List[str]]:  #43 (line in Coconut source)
    """
    getDirectoryContentsRecursive :: FilePath -> IO [FilePath]
    -- everything in a directory, relative to it, in order. The names of
    --  directories end in a separator, and links aren't followed
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: list(_contents(top, "")))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDirectoryContentsRecursive)  #43 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _prepared(base: str, path: str) -> _coconut.typing.Iterable[str]:  #52 (line in Coconut source)
    if path:  #53 (line in Coconut source)
        return _coconut_tail_call_of(_with_contents)(base, path)  #53 (line in Coconut source)
    return _coconut_tail_call_of(_contents)(base, "")  #53 (line in Coconut source)


# Entries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepared)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _file_entry(read: _coconut.typing.Callable[[str, int], T.Any], filepath: str, tarpath: T.Any) -> T.Any:  #59 (line in Coconut source)
    size = _os.path.getsize(filepath)  #60 (line in Coconut source)
    content = read(filepath, size)  #61 (line in Coconut source)
    entry = simpleEntry(  #62 (line in Coconut source)
        tarpath,  #63 (line in Coconut source)
        NormalFile(content, len(content) if (isinstance)(content, bytes) else size))  #64 (line in Coconut source)
    return _coconut_tail_call_of(entry._replace)(  #66 (line in Coconut source)
        entryPermissions=(  #67 (line in Coconut source)
            executableFilePermissions  #68 (line in Coconut source)
            if _os.access(filepath, _os.X_OK)  #69 (line in Coconut source)
            else ordinaryFilePermissions),  #70 (line in Coconut source)
        entryTime=int(_os.path.getmtime(filepath)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_entry)  #59 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _directory_entry(filepath: str, tarpath: T.Any) -> T.Any:  #76 (line in Coconut source)
    return _coconut_tail_call_of(directoryEntry(tarpath)._replace)(entryTime=int(_os.path.getmtime(filepath)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory_entry)  #76 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _symlink_entry(filepath: str, tarpath: T.Any) -> T.Any:  #80 (line in Coconut source)
    return _coconut_tail_call_of(symlinkEntry)(  #80 (line in Coconut source)
        tarpath, _os.readlink(filepath))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symlink_entry)  #80 (line in Coconut source)


def readFile(path: str, _: int) -> bytes:  #85 (line in Coconut source)
    """What packEach reads files with, if it's to have what's in them."""  #86 (line in Coconut source)
    with open(path, "rb") as file:  #87 (line in Coconut source)
        return file.read()  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #85 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def packFileEntry(filepath: str, tarpath: _coconut_typevar_P_0) -> IO[GenEntry[bytes, _coconut_typevar_P_0, T.Any]]:  #91 (line in Coconut source)
    """
    packFileEntry :: FilePath -> tarPath -> IO (GenEntry ByteString tarPath linkTarget)
    -- the file at a path, with another one in the archive
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file_entry(readFile, filepath, tarpath))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packFileEntry)  #91 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def packDirectoryEntry(filepath: str, tarpath: _coconut_typevar_P_1) -> IO[GenEntry[T.Any, _coconut_typevar_P_1, T.Any]]:  #99 (line in Coconut source)
    """
    packDirectoryEntry :: FilePath -> tarPath -> IO (GenEntry content tarPath linkTarget)
    -- a directory, without what's in it
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _directory_entry(filepath, tarpath))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packDirectoryEntry)  #99 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def packSymlinkEntry(filepath: str, tarpath: _coconut_typevar_P_2) -> IO[GenEntry[T.Any, _coconut_typevar_P_2, str]]:  #107 (line in Coconut source)
    """
    packSymlinkEntry :: FilePath -> tarPath -> IO (GenEntry content tarPath FilePath)
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _symlink_entry(filepath, tarpath))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packSymlinkEntry)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _entry(read: _coconut.typing.Callable[[str, int], T.Any], base: str, path: str) -> T.Any:  #114 (line in Coconut source)
    filepath = _os.path.join(base, path)  #115 (line in Coconut source)
    if _os.path.islink(filepath):  #116 (line in Coconut source)
        return _coconut_tail_call_of(_symlink_entry)(filepath, path)  #117 (line in Coconut source)
    if path.endswith(_os.sep):  #118 (line in Coconut source)
        return _coconut_tail_call_of(_directory_entry)(filepath, path)  #119 (line in Coconut source)
    return _coconut_tail_call_of(_file_entry)(read, filepath, path)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #114 (line in Coconut source)


def packEach(  #123 (line in Coconut source)
    read: _coconut.typing.Callable[[str, int], T.Any],  #124 (line in Coconut source)
    check: _coconut.typing.Callable[[T.Any], Maybe[BaseException]],  #125 (line in Coconut source)
    base: str,  #126 (line in Coconut source)
    paths: _coconut.typing.Iterable[str]) -> _coconut.typing.Iterable[T.Any]:  #127 (line in Coconut source)
    """The entries for paths and what's in them, each made when it's needed."""  #129 (line in Coconut source)
    return (flatten)((map)(  #130 (line in Coconut source)
        encodeLongNames,  #131 (line in Coconut source)
        (map)(_coconut_partial(raiseProblem, check), (map)(_coconut_partial(_entry, read, base), (flatten)((map)(_coconut_partial(_prepared, base), paths))))))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packEach)  #123 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def pack(base: str, paths: _coconut.typing.Iterable[str]) -> IO[T.List[Entry]]:  #135 (line in Coconut source)
    """
    pack :: FilePath -> [FilePath] -> IO [Entry]
    -- entries for files and directories (and all that's in them), whose paths
    --  are relative to base
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(packAndCheck)(const(nothing), base, paths)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #135 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def packAndCheck(  #144 (line in Coconut source)
    check: _coconut.typing.Callable[[GenEntry[bytes, str, str]], Maybe[BaseException]],  #145 (line in Coconut source)
    base: str,  #146 (line in Coconut source)
    paths: _coconut.typing.Iterable[str]  #147 (line in Coconut source)
    ) -> IO[T.List[Entry]]:  #148 (line in Coconut source)
    """
    packAndCheck :: (GenEntry ByteString FilePath FilePath -> Maybe SomeException) -> FilePath -> [FilePath] -> IO [Entry]
    -- pack, but an entry that check gives an exception for raises it
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: list(packEach(readFile, check, base, paths)))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packAndCheck)  #144 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def pack_(base: str, paths: _coconut.typing.Iterable[str]) -> IO[T.List[GenEntry[str, TarPath, LinkTarget]]]:  #156 (line in Coconut source)
    """
    pack' :: FilePath -> [FilePath] -> IO [GenEntry OsPath TarPath LinkTarget]
    -- pack, but with files' paths instead of what's in them, which write'
    --  reads
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: list(packEach(lambda path, _: path, const(nothing), base, paths)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack_)  #156 (line in Coconut source)


__all__ = [  #165 (line in Coconut source)
    "getDirectoryContentsRecursive",  #166 (line in Coconut source)
    "readFile",  #167 (line in Coconut source)
    "packFileEntry",  #168 (line in Coconut source)
    "packDirectoryEntry",  #169 (line in Coconut source)
    "packSymlinkEntry",  #170 (line in Coconut source)
    "packEach",  #171 (line in Coconut source)
    "pack",  #172 (line in Coconut source)
    "packAndCheck",  #173 (line in Coconut source)
    "pack_"]  #174 (line in Coconut source)
