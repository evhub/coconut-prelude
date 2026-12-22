#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x390c1e97

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../prelude-source/System/Directory.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Directory: creating, removing, and querying files and directories
(as in Haskell's directory package). Every function returns an IO action,
which does nothing until it's run.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import shutil as _shutil  #9 (line in Coconut source)
import stat as _stat  #10 (line in Coconut source)
import tempfile as _tempfile  #11 (line in Coconut source)
import datetime as _datetime  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import seqM  #14 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.System.FilePath import makeRelative  #17 (line in Coconut source)
from prelude.Control.Exception import bracket  #18 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def _unit_io(func: _coconut.typing.Callable[..., T.Any], *args: T.Any, **kwargs: T.Any) -> IO:  #21 (line in Coconut source)
    """IO action that calls func(*args, **kwargs) and returns ()."""  #22 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: func(*args, **kwargs)))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_io)  #21 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _maybe(x: T.Any) -> Maybe:  #26 (line in Coconut source)
    if x is None:  #27 (line in Coconut source)
        return nothing  #27 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #27 (line in Coconut source)


# Creating and removing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #26 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def createDirectory(path: str) -> IO[Unit]:  #33 (line in Coconut source)
    """
    createDirectory :: FilePath -> IO ()
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.mkdir, path)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectory)  #33 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def createDirectoryIfMissing(parents: bool, path: str) -> IO[Unit]:  #40 (line in Coconut source)
    """
    createDirectoryIfMissing :: Bool -> FilePath -> IO ()
    -- with parents, also creates any missing parent directories
    """  #44 (line in Coconut source)
    if parents:  #45 (line in Coconut source)
        return _coconut_tail_call_of(_unit_io)(_os.makedirs, path, exist_ok=True)  #45 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: () if _os.path.isdir(path) else ident((), side_effect=lambda _: _os.mkdir(path)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectoryIfMissing)  #40 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def removeDirectory(path: str) -> IO[Unit]:  #50 (line in Coconut source)
    """
    removeDirectory :: FilePath -> IO ()
    -- the directory must be empty
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.rmdir, path)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirectory)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def removeDirectoryRecursive(path: str) -> IO[Unit]:  #58 (line in Coconut source)
    """
    removeDirectoryRecursive :: FilePath -> IO ()
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_shutil.rmtree, path)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirectoryRecursive)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _remove_path(path: str) -> None:  #65 (line in Coconut source)
    if _os.path.isdir(path) and not _os.path.islink(path):  #66 (line in Coconut source)
        return _coconut_tail_call_of(_shutil.rmtree)(path)  #66 (line in Coconut source)
    if _os.path.lexists(path):  #66 (line in Coconut source)
        return _coconut_tail_call_of(_os.remove)(path)  #66 (line in Coconut source)
    return None  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_path)  #65 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def removePathForcibly(path: str) -> IO[Unit]:  #71 (line in Coconut source)
    """
    removePathForcibly :: FilePath -> IO ()
    -- removes a file or a whole directory tree, doing nothing if path
    --  doesn't exist
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_remove_path, path)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removePathForcibly)  #71 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def removeFile(path: str) -> IO[Unit]:  #80 (line in Coconut source)
    """
    removeFile :: FilePath -> IO ()
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.remove, path)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeFile)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def renameFile(old: str, new: str) -> IO[Unit]:  #87 (line in Coconut source)
    """
    renameFile :: FilePath -> FilePath -> IO ()
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.replace, old, new)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameFile)  #87 (line in Coconut source)


renameDirectory = renameFile  #94 (line in Coconut source)
renamePath = renameFile  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def copyFile(old: str, new: str) -> IO[Unit]:  #98 (line in Coconut source)
    """
    copyFile :: FilePath -> FilePath -> IO ()
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_shutil.copyfile, old, new)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyFile)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def copyFileWithMetadata(old: str, new: str) -> IO[Unit]:  #105 (line in Coconut source)
    """
    copyFileWithMetadata :: FilePath -> FilePath -> IO ()
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_shutil.copy2, old, new)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyFileWithMetadata)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def createFileLink(target: str, link: str) -> IO[Unit]:  #112 (line in Coconut source)
    """
    createFileLink :: FilePath -> FilePath -> IO ()
    -- makes link a symbolic link to target
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.symlink, target, link)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createFileLink)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def createDirectoryLink(target: str, link: str) -> IO[Unit]:  #120 (line in Coconut source)
    """
    createDirectoryLink :: FilePath -> FilePath -> IO ()
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.symlink, target, link, target_is_directory=True)  #124 (line in Coconut source)


# Listing and the current directory:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectoryLink)  #120 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def listDirectory(path: str) -> IO[T.List[str]]:  #130 (line in Coconut source)
    """
    listDirectory :: FilePath -> IO [FilePath]
    -- the entries of a directory, in no particular order (without . and ..)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.listdir(path))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirectory)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def getDirectoryContents(path: str) -> IO[T.List[str]]:  #138 (line in Coconut source)
    """
    getDirectoryContents :: FilePath -> IO [FilePath]
    -- like listDirectory, but including . and ..
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: [_os.curdir, _os.pardir] + _os.listdir(path))  #143 (line in Coconut source)


#: getCurrentDirectory :: IO FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDirectoryContents)  #138 (line in Coconut source)


getCurrentDirectory: IO[str] = IO(_os.getcwd)  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def setCurrentDirectory(path: str) -> IO[Unit]:  #150 (line in Coconut source)
    """
    setCurrentDirectory :: FilePath -> IO ()
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.chdir, path)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCurrentDirectory)  #150 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def withCurrentDirectory(path: str, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #157 (line in Coconut source)
    """
    withCurrentDirectory :: FilePath -> IO a -> IO a
    -- runs action in path, then changes back (even if action raises)
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(getCurrentDirectory, setCurrentDirectory, lambda _: (seqM)(setCurrentDirectory(path), action))  #162 (line in Coconut source)


#: getHomeDirectory :: IO FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCurrentDirectory)  #157 (line in Coconut source)


getHomeDirectory: IO[str] = IO(lambda: _os.path.expanduser("~"))  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)

#: getTemporaryDirectory :: IO FilePath
getTemporaryDirectory: IO[str] = IO(_tempfile.gettempdir)  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def getAppUserDataDirectory(app: str) -> IO[str]:  #172 (line in Coconut source)
    """
    getAppUserDataDirectory :: String -> IO FilePath
    -- e.g. ~/.app on POSIX and %APPDATA%/app on Windows
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.join(_os.environ["APPDATA"], app) if _os.name == "nt" and "APPDATA" in _os.environ else _os.path.join(_os.path.expanduser("~"), "." + app))  #177 (line in Coconut source)


# Paths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAppUserDataDirectory)  #172 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def makeAbsolute(path: str) -> IO[str]:  #187 (line in Coconut source)
    """
    makeAbsolute :: FilePath -> IO FilePath
    -- an absolute version of path (without resolving symbolic links)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.abspath(path))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAbsolute)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def canonicalizePath(path: str) -> IO[str]:  #195 (line in Coconut source)
    """
    canonicalizePath :: FilePath -> IO FilePath
    -- an absolute version of path, with symbolic links resolved
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.realpath(path))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizePath)  #195 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def makeRelativeToCurrentDirectory(path: str) -> IO[str]:  #203 (line in Coconut source)
    """
    makeRelativeToCurrentDirectory :: FilePath -> IO FilePath
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: makeRelative(_os.getcwd(), path))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelativeToCurrentDirectory)  #203 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def doesPathExist(path: str) -> IO[bool]:  #210 (line in Coconut source)
    """
    doesPathExist :: FilePath -> IO Bool
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.exists(path))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesPathExist)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def doesFileExist(path: str) -> IO[bool]:  #217 (line in Coconut source)
    """
    doesFileExist :: FilePath -> IO Bool
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.isfile(path))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesFileExist)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def doesDirectoryExist(path: str) -> IO[bool]:  #224 (line in Coconut source)
    """
    doesDirectoryExist :: FilePath -> IO Bool
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.isdir(path))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesDirectoryExist)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def pathIsSymbolicLink(path: str) -> IO[bool]:  #231 (line in Coconut source)
    """
    pathIsSymbolicLink :: FilePath -> IO Bool
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.islink(path))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathIsSymbolicLink)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def getSymbolicLinkTarget(path: str) -> IO[str]:  #238 (line in Coconut source)
    """
    getSymbolicLinkTarget :: FilePath -> IO FilePath
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.readlink(path))  #242 (line in Coconut source)


#: the file extension of executables on this platform ("" or ".exe")
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSymbolicLinkTarget)  #238 (line in Coconut source)


exeExtension: str = ".exe" if _os.name == "nt" else ""  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def findExecutable(name: str) -> IO[Maybe[str]]:  #249 (line in Coconut source)
    """
    findExecutable :: String -> IO (Maybe FilePath)
    -- searches the PATH for an executable
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _maybe(_shutil.which(name)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutable)  #249 (line in Coconut source)


def _find_files(dirs: _coconut.typing.Iterable[str], name: str, cond: _coconut.typing.Callable[[str], bool]) -> T.List[str]:  #257 (line in Coconut source)
    return [p for p in (_os.path.join(d, name) for d in dirs) if _os.path.isfile(p) and cond(p)]  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_files)  #257 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def findFiles(dirs: _coconut.typing.Iterable[str], name: str) -> IO[T.List[str]]:  #261 (line in Coconut source)
    """
    findFiles :: [FilePath] -> String -> IO [FilePath]
    -- every dir </> name in dirs that's a file
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find_files(dirs, name, const(True)))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFiles)  #261 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def findFilesWith(cond: _coconut.typing.Callable[[str], IO[bool]], dirs: _coconut.typing.Iterable[str], name: str) -> IO[T.List[str]]:  #269 (line in Coconut source)
    """
    findFilesWith :: (FilePath -> IO Bool) -> [FilePath] -> String -> IO [FilePath]
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find_files(dirs, name, _coconut_base_compose(cond, (unIO, 0, False))))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFilesWith)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def findFile(dirs: _coconut.typing.Iterable[str], name: str) -> IO[Maybe[str]]:  #276 (line in Coconut source)
    """
    findFile :: [FilePath] -> String -> IO (Maybe FilePath)
    -- the first dir </> name in dirs that's a file
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda fs: Just(fs[0]) if fs else nothing, findFiles(dirs, name))  #281 (line in Coconut source)


# Metadata:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFile)  #276 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def getFileSize(path: str) -> IO[int]:  #287 (line in Coconut source)
    """
    getFileSize :: FilePath -> IO Integer
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.getsize(path))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileSize)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _utc(timestamp: float) -> _datetime.datetime:  #294 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.datetime.fromtimestamp)(timestamp, _datetime.timezone.utc)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc)  #294 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def getModificationTime(path: str) -> IO[_datetime.datetime]:  #298 (line in Coconut source)
    """
    getModificationTime :: FilePath -> IO UTCTime
    -- a timezone-aware datetime in UTC
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _utc(_os.path.getmtime(path)))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModificationTime)  #298 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def getAccessTime(path: str) -> IO[_datetime.datetime]:  #306 (line in Coconut source)
    """
    getAccessTime :: FilePath -> IO UTCTime
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _utc(_os.path.getatime(path)))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTime)  #306 (line in Coconut source)


class Permissions(_coconut.typing.NamedTuple("Permissions", [("readable", 'bool'), ("writable", 'bool'), ("executable", 'bool'), ("searchable", 'bool')])):  #313 (line in Coconut source)
    """
    data Permissions = Permissions {readable, writable, executable, searchable :: Bool}
    -- a directory is searchable (and never executable); a file is
    --  executable (and never searchable)
    """  #318 (line in Coconut source)


    __slots__ = ()  #313 (line in Coconut source)
    _coconut_is_data = True  #313 (line in Coconut source)
    __match_args__ = ('readable', 'writable', 'executable', 'searchable')  #313 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #313 (line in Coconut source)
    def __eq__(self, other):  #313 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #313 (line in Coconut source)
    def __hash__(self):  #313 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #313 (line in Coconut source)
    if not TYPE_CHECKING:  #313 (line in Coconut source)
        readable: bool  #313 (line in Coconut source)
        writable: bool  #313 (line in Coconut source)
        executable: bool  #313 (line in Coconut source)
        searchable: bool  #313 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #313 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #313 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #313 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #313 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #313 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (readable, writable, executable, searchable,) = _coconut.data_field_getters(4)  #313 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #313 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('readable', 'writable', 'executable', 'searchable'))  #313 (line in Coconut source)

emptyPermissions = Permissions(False, False, False, False)  #321 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def setOwnerReadable(b: bool, p: Permissions) -> Permissions:  #324 (line in Coconut source)
    """
    setOwnerReadable :: Bool -> Permissions -> Permissions
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(readable=b)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerReadable)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def setOwnerWritable(b: bool, p: Permissions) -> Permissions:  #331 (line in Coconut source)
    """
    setOwnerWritable :: Bool -> Permissions -> Permissions
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(writable=b)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerWritable)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def setOwnerExecutable(b: bool, p: Permissions) -> Permissions:  #338 (line in Coconut source)
    """
    setOwnerExecutable :: Bool -> Permissions -> Permissions
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(executable=b)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerExecutable)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def setOwnerSearchable(b: bool, p: Permissions) -> Permissions:  #345 (line in Coconut source)
    """
    setOwnerSearchable :: Bool -> Permissions -> Permissions
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(searchable=b)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerSearchable)  #345 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _get_permissions(path: str) -> Permissions:  #352 (line in Coconut source)
    if not _os.path.exists(path):  #353 (line in Coconut source)
        raise FileNotFoundError(path)  #354 (line in Coconut source)
    is_dir = _os.path.isdir(path)  #355 (line in Coconut source)
    return _coconut_tail_call_of(Permissions)(readable=_os.access(path, _os.R_OK), writable=_os.access(path, _os.W_OK), executable=not is_dir and _os.access(path, _os.X_OK), searchable=is_dir and _os.access(path, _os.X_OK))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_permissions)  #352 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def getPermissions(path: str) -> IO[Permissions]:  #364 (line in Coconut source)
    """
    getPermissions :: FilePath -> IO Permissions
    -- the current user's permissions on path
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_permissions(path))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPermissions)  #364 (line in Coconut source)


def _set_permissions(path: str, p: Permissions) -> None:  #372 (line in Coconut source)
    _coconut_where_bits_0 = [(p.readable, _stat.S_IRUSR), (p.writable, _stat.S_IWUSR), (p.executable or p.searchable, _stat.S_IXUSR)]  #374 (line in Coconut source)
    _coconut_where_others_0 = _os.stat(path).st_mode & ~(_stat.S_IRUSR | _stat.S_IWUSR | _stat.S_IXUSR)  #379 (line in Coconut source)
    _coconut_where_mode_0 = reduce((_coconut.operator.or_), (bit for on, bit in _coconut_where_bits_0 if on), _coconut_where_others_0)  #380 (line in Coconut source)


    return _os.chmod(path, _coconut_where_mode_0)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_permissions)  #372 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def setPermissions(path: str, p: Permissions) -> IO[Unit]:  #383 (line in Coconut source)
    """
    setPermissions :: FilePath -> Permissions -> IO ()
    -- sets the owner's permission bits (the rest are left alone)
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_set_permissions, path, p)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPermissions)  #383 (line in Coconut source)


__all__ = ["createDirectory", "createDirectoryIfMissing", "removeDirectory", "removeDirectoryRecursive", "removePathForcibly", "removeFile", "renameFile", "renameDirectory", "renamePath", "copyFile", "copyFileWithMetadata", "createFileLink", "createDirectoryLink", "listDirectory", "getDirectoryContents", "getCurrentDirectory", "setCurrentDirectory", "withCurrentDirectory", "getHomeDirectory", "getTemporaryDirectory", "getAppUserDataDirectory", "makeAbsolute", "canonicalizePath", "makeRelativeToCurrentDirectory", "doesPathExist", "doesFileExist", "doesDirectoryExist", "pathIsSymbolicLink", "getSymbolicLinkTarget", "exeExtension", "findExecutable", "findFiles", "findFilesWith", "findFile", "getFileSize", "getModificationTime", "getAccessTime", "Permissions", "emptyPermissions", "setOwnerReadable", "setOwnerWritable", "setOwnerExecutable", "setOwnerSearchable", "getPermissions", "setPermissions"]  #391 (line in Coconut source)
