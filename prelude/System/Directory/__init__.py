#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a08c99c

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/System/Directory/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Directory: creating, removing, and querying files and directories
(as in Haskell's directory package). Every function returns an IO action,
which does nothing until it's run.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from prelude.System.FilePath import getSearchPath  #17 (line in Coconut source)
from prelude.System.FilePath import splitSearchPath  #17 (line in Coconut source)
from prelude.util import deriving  #18 (line in Coconut source)
from prelude.Control.Exception import bracket  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _unit_io(func: _coconut.typing.Callable[..., T.Any], *args: T.Any, **kwargs: T.Any) -> IO:  #22 (line in Coconut source)
    """IO action that calls func(*args, **kwargs) and returns ()."""  #23 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: func(*args, **kwargs)))  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_io)  #22 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def _maybe(x: T.Any) -> Maybe:  #27 (line in Coconut source)
    if x is None:  #28 (line in Coconut source)
        return nothing  #28 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #28 (line in Coconut source)


# Creating and removing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #27 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def createDirectory(path: str) -> IO[Unit]:  #34 (line in Coconut source)
    """
    createDirectory :: FilePath -> IO ()
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.mkdir, path)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectory)  #34 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def createDirectoryIfMissing(parents: bool, path: str) -> IO[Unit]:  #41 (line in Coconut source)
    """
    createDirectoryIfMissing :: Bool -> FilePath -> IO ()
    -- with parents, also creates any missing parent directories
    """  #45 (line in Coconut source)
    if parents:  #46 (line in Coconut source)
        return _coconut_tail_call_of(_unit_io)(_os.makedirs, path, exist_ok=True)  #46 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #46 (line in Coconut source)
        lambda: () if _os.path.isdir(path) else ident((), side_effect=lambda _: _os.mkdir(path)))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectoryIfMissing)  #41 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def removeDirectory(path: str) -> IO[Unit]:  #51 (line in Coconut source)
    """
    removeDirectory :: FilePath -> IO ()
    -- the directory must be empty
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.rmdir, path)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirectory)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def removeDirectoryRecursive(path: str) -> IO[Unit]:  #59 (line in Coconut source)
    """
    removeDirectoryRecursive :: FilePath -> IO ()
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_shutil.rmtree, path)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirectoryRecursive)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _remove_path(path: str) -> None:  #66 (line in Coconut source)
    if _os.path.isdir(path) and not _os.path.islink(path):  #67 (line in Coconut source)
        return _coconut_tail_call_of(_shutil.rmtree)(path)  #67 (line in Coconut source)
    if _os.path.lexists(path):  #69 (line in Coconut source)
        return _coconut_tail_call_of(_os.remove)(path)  #67 (line in Coconut source)
    return None  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_path)  #66 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def removePathForcibly(path: str) -> IO[Unit]:  #72 (line in Coconut source)
    """
    removePathForcibly :: FilePath -> IO ()
    -- removes a file or a whole directory tree, doing nothing if path
    --  doesn't exist
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_remove_path, path)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removePathForcibly)  #72 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def removeFile(path: str) -> IO[Unit]:  #81 (line in Coconut source)
    """
    removeFile :: FilePath -> IO ()
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.remove, path)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeFile)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def renameFile(old: str, new: str) -> IO[Unit]:  #88 (line in Coconut source)
    """
    renameFile :: FilePath -> FilePath -> IO ()
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.replace, old, new)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameFile)  #88 (line in Coconut source)


renameDirectory = renameFile  #95 (line in Coconut source)
renamePath = renameFile  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def copyFile(old: str, new: str) -> IO[Unit]:  #99 (line in Coconut source)
    """
    copyFile :: FilePath -> FilePath -> IO ()
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_shutil.copyfile, old, new)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyFile)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def copyFileWithMetadata(old: str, new: str) -> IO[Unit]:  #106 (line in Coconut source)
    """
    copyFileWithMetadata :: FilePath -> FilePath -> IO ()
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_shutil.copy2, old, new)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyFileWithMetadata)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def createFileLink(target: str, link: str) -> IO[Unit]:  #113 (line in Coconut source)
    """
    createFileLink :: FilePath -> FilePath -> IO ()
    -- makes link a symbolic link to target
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.symlink, target, link)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createFileLink)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def createDirectoryLink(target: str, link: str) -> IO[Unit]:  #121 (line in Coconut source)
    """
    createDirectoryLink :: FilePath -> FilePath -> IO ()
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.symlink, target, link, target_is_directory=True)  #125 (line in Coconut source)


# Listing and the current directory:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectoryLink)  #121 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def removeDirectoryLink(path: str) -> IO[Unit]:  #131 (line in Coconut source)
    """
    removeDirectoryLink :: FilePath -> IO ()
    """  #134 (line in Coconut source)
    if _os.name == "nt":  #135 (line in Coconut source)
        return _coconut_tail_call_of(removeDirectory)(path)  #135 (line in Coconut source)
    return _coconut_tail_call_of(removeFile)(path)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirectoryLink)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def listDirectory(path: str) -> IO[T.List[str]]:  #138 (line in Coconut source)
    """
    listDirectory :: FilePath -> IO [FilePath]
    -- the entries of a directory, in no particular order (without . and ..)
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.listdir(path))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirectory)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def getDirectoryContents(path: str) -> IO[T.List[str]]:  #146 (line in Coconut source)
    """
    getDirectoryContents :: FilePath -> IO [FilePath]
    -- like listDirectory, but including . and ..
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: [_os.curdir, _os.pardir] + _os.listdir(path))  #151 (line in Coconut source)


#: getCurrentDirectory :: IO FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDirectoryContents)  #146 (line in Coconut source)


getCurrentDirectory: IO[str] = IO(_os.getcwd)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def setCurrentDirectory(path: str) -> IO[Unit]:  #158 (line in Coconut source)
    """
    setCurrentDirectory :: FilePath -> IO ()
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_os.chdir, path)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCurrentDirectory)  #158 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def withCurrentDirectory(path: str, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #165 (line in Coconut source)
    """
    withCurrentDirectory :: FilePath -> IO a -> IO a
    -- runs action in path, then changes back (even if action raises)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(getCurrentDirectory, setCurrentDirectory, lambda _: (seqM)(setCurrentDirectory(path), action))  #170 (line in Coconut source)


#: getHomeDirectory :: IO FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCurrentDirectory)  #165 (line in Coconut source)


getHomeDirectory: IO[str] = IO(lambda: _os.path.expanduser("~"))  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)

#: getTemporaryDirectory :: IO FilePath
getTemporaryDirectory: IO[str] = IO(lambda: _os.environ.get("TMPDIR") or _tempfile.gettempdir())  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def getAppUserDataDirectory(app: str) -> IO[str]:  #180 (line in Coconut source)
    """
    getAppUserDataDirectory :: String -> IO FilePath
    -- e.g. ~/.app on POSIX and %APPDATA%/app on Windows
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #185 (line in Coconut source)
        lambda: _os.path.join(  #186 (line in Coconut source)
            _os.environ["APPDATA"], app  #187 (line in Coconut source)
        ) if _os.name == "nt" and "APPDATA" in _os.environ else _os.path.join(_os.path.expanduser("~"), "." + app))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAppUserDataDirectory)  #180 (line in Coconut source)


class _coconut_union_XdgDirectory(_coconut.union_base):  #192 (line in Coconut source)
    """
    data XdgDirectory = XdgData | XdgConfig | XdgCache | XdgState
    -- directories for an application's files: data (like /usr/share, but for
    --  one user), configuration, a cache, and state (like logs and history)
    """  #197 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XdgData], _coconut.typing.Type[XdgConfig], _coconut.typing.Type[XdgCache], _coconut.typing.Type[XdgState]], ...]]'  #192 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XdgDirectory]]'  #192 (line in Coconut source)
    else:  #192 (line in Coconut source)
        _coconut_union_variants = ('XdgData', 'XdgConfig', 'XdgCache', 'XdgState')  #192 (line in Coconut source)
_coconut.class_named(_coconut_py_str('XdgDirectory'))(_coconut_union_XdgDirectory)  #192 (line in Coconut source)
class XdgData(_coconut_union_XdgDirectory, _coconut.collections.namedtuple("XdgData", ()), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ()  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)

class XdgConfig(_coconut_union_XdgDirectory, _coconut.collections.namedtuple("XdgConfig", ()), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ()  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)

class XdgCache(_coconut_union_XdgDirectory, _coconut.collections.namedtuple("XdgCache", ()), _coconut.union_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ()  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)

class XdgState(_coconut_union_XdgDirectory, _coconut.collections.namedtuple("XdgState", ()), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ()  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)



if TYPE_CHECKING:  #192 (line in Coconut source)
    XdgDirectory = XdgData | XdgConfig | XdgCache | XdgState  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    _coconut_union_XdgDirectory.__union_variants__ = (XdgData, XdgConfig, XdgCache, XdgState)  #192 (line in Coconut source)
    _coconut_union_XdgDirectory.__union__ = _coconut_union_XdgDirectory  #192 (line in Coconut source)
    XdgDirectory = _coconut_union_XdgDirectory  #192 (line in Coconut source)

class _coconut_union_XdgDirectoryList(_coconut.union_base):  #204 (line in Coconut source)
    """
    data XdgDirectoryList = XdgDataDirs | XdgConfigDirs
    -- the directories to search for data and configuration files, after the
    --  user's own
    """  #209 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XdgDataDirs], _coconut.typing.Type[XdgConfigDirs]], ...]]'  #204 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XdgDirectoryList]]'  #204 (line in Coconut source)
    else:  #204 (line in Coconut source)
        _coconut_union_variants = ('XdgDataDirs', 'XdgConfigDirs')  #204 (line in Coconut source)
_coconut.class_named(_coconut_py_str('XdgDirectoryList'))(_coconut_union_XdgDirectoryList)  #204 (line in Coconut source)
class XdgDataDirs(_coconut_union_XdgDirectoryList, _coconut.collections.namedtuple("XdgDataDirs", ()), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ()  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

class XdgConfigDirs(_coconut_union_XdgDirectoryList, _coconut.collections.namedtuple("XdgConfigDirs", ()), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ()  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)



if TYPE_CHECKING:  #204 (line in Coconut source)
    XdgDirectoryList = XdgDataDirs | XdgConfigDirs  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    _coconut_union_XdgDirectoryList.__union_variants__ = (XdgDataDirs, XdgConfigDirs)  #204 (line in Coconut source)
    _coconut_union_XdgDirectoryList.__union__ = _coconut_union_XdgDirectoryList  #204 (line in Coconut source)
    XdgDirectoryList = _coconut_union_XdgDirectoryList  #204 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(XdgDirectory)  #214 (line in Coconut source)
deriving("Ord", "Enum", "Bounded", "Read")(XdgDirectoryList)  #215 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    def _xdg_place(kind: XdgDirectory) -> (_coconut.typing.Tuple[str, str, (_coconut.typing.Tuple[str, str])]):  #218 (line in Coconut source)
        """The variable that sets a directory, and where it is by default on POSIX and (under which variable) on Windows."""  #218 (line in Coconut source)

        if _coconut.isinstance(kind, XdgData):  #221 (line in Coconut source)
            return ("XDG_DATA_HOME", ".local/share", ("APPDATA", ""))  #221 (line in Coconut source)
        if _coconut.isinstance(kind, XdgConfig):  #222 (line in Coconut source)
            return ("XDG_CONFIG_HOME", ".config", ("APPDATA", ""))  #222 (line in Coconut source)
        if _coconut.isinstance(kind, XdgCache):  #223 (line in Coconut source)
            return ("XDG_CACHE_HOME", ".cache", ("LOCALAPPDATA", "cache"))  #223 (line in Coconut source)
        if _coconut.isinstance(kind, XdgState):  #224 (line in Coconut source)
            return ("XDG_STATE_HOME", ".local/state", ("LOCALAPPDATA", ""))  #224 (line in Coconut source)


        raise _coconut.NotImplementedError  #218 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(kind: XdgDirectory) -> None:  #218 (line in Coconut source)
        if _coconut.isinstance(kind, XdgData) or _coconut.isinstance(kind, XdgConfig) or _coconut.isinstance(kind, XdgCache) or _coconut.isinstance(kind, XdgState):  #218 (line in Coconut source)
            pass  #218 (line in Coconut source)
        else:  #218 (line in Coconut source)
            _coconut.match_must_be_total(kind)  #218 (line in Coconut source)

else:  #218 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'XdgDirectory', "return": '(_coconut.typing.Tuple[str, str, (_coconut.typing.Tuple[str, str])])'})  #218 (line in Coconut source)
    def _xdg_place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)
        """The variable that sets a directory, and where it is by default on POSIX and (under which variable) on Windows."""  #218 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        if not _coconut_match_check_0:  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, XdgData):  #221 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is XdgData and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, XdgData, 'XdgData', 0)  #221 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_0 = True  #221 (line in Coconut source)
            if _coconut_match_check_0:  #221 (line in Coconut source)

                return ("XDG_DATA_HOME", ".local/share", ("APPDATA", ""))  #221 (line in Coconut source)

        if not _coconut_match_check_0:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, XdgConfig):  #222 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is XdgConfig and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, XdgConfig, 'XdgConfig', 0)  #222 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_0 = True  #222 (line in Coconut source)
            if _coconut_match_check_0:  #222 (line in Coconut source)

                return ("XDG_CONFIG_HOME", ".config", ("APPDATA", ""))  #222 (line in Coconut source)

        if not _coconut_match_check_0:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, XdgCache):  #223 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is XdgCache and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, XdgCache, 'XdgCache', 0)  #223 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_0 = True  #223 (line in Coconut source)
            if _coconut_match_check_0:  #223 (line in Coconut source)

                return ("XDG_CACHE_HOME", ".cache", ("LOCALAPPDATA", "cache"))  #223 (line in Coconut source)

        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, XdgState):  #224 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is XdgState and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, XdgState, 'XdgState', 0)  #224 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)

                return ("XDG_STATE_HOME", ".local/state", ("LOCALAPPDATA", ""))  #224 (line in Coconut source)



        if _coconut_match_check_0 is False:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _xdg_place:', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)




def _absolute_or(path: str, default: str) -> str:  #227 (line in Coconut source)
# (the specification says to ignore relative paths)
    return path if _os.path.isabs(path) else default  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_absolute_or)  #227 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _xdg_directory(kind: XdgDirectory, path: str) -> str:  #232 (line in Coconut source)
    _coconut_where_var_0, _coconut_where_posix_0, (_coconut_where_windows_var_0, _coconut_where_windows_0) = _xdg_place(kind)  #234 (line in Coconut source)
    _coconut_where_default_0 = _os.path.join(  #235 (line in Coconut source)
        _os.path.expanduser("~"),  #236 (line in Coconut source)
        _coconut_where_posix_0) if _os.name != "nt" else _os.path.join(_os.environ.get(_coconut_where_windows_var_0, _os.path.expanduser("~")), _coconut_where_windows_0)  #237 (line in Coconut source)
    _coconut_where_base_0 = _absolute_or(_os.environ.get(_coconut_where_var_0, ""), _coconut_where_default_0)  #238 (line in Coconut source)


    if path:  #233 (line in Coconut source)
        return _coconut_tail_call_of(_os.path.join)(_coconut_where_base_0, path)  #233 (line in Coconut source)
    return _coconut_where_base_0  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xdg_directory)  #232 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def getXdgDirectory(kind: XdgDirectory, path: str) -> IO[str]:  #241 (line in Coconut source)
    """
    getXdgDirectory :: XdgDirectory -> FilePath -> IO FilePath
    -- path (usually an application's name) in one of the XDG directories,
    --  e.g. unIO(getXdgDirectory(XdgConfig(), "app")) == "/home/me/.config/app"
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _xdg_directory(kind, path))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getXdgDirectory)  #241 (line in Coconut source)


if TYPE_CHECKING:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def getXdgDirectoryList(kind: XdgDirectoryList) -> IO[T.List[str]]:  #250 (line in Coconut source)
        """
    getXdgDirectoryList :: XdgDirectoryList -> IO [FilePath]
    """  #250 (line in Coconut source)

        if _coconut.isinstance(kind, XdgDataDirs):  #255 (line in Coconut source)
            return _xdg_list("XDG_DATA_DIRS", ["/usr/local/share/", "/usr/share/"])  #255 (line in Coconut source)
        if _coconut.isinstance(kind, XdgConfigDirs):  #256 (line in Coconut source)
            return _xdg_list("XDG_CONFIG_DIRS", ["/etc/xdg",])  #256 (line in Coconut source)


        raise _coconut.NotImplementedError  #250 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(kind: XdgDirectoryList) -> None:  #250 (line in Coconut source)
        if _coconut.isinstance(kind, XdgDataDirs) or _coconut.isinstance(kind, XdgConfigDirs):  #250 (line in Coconut source)
            pass  #250 (line in Coconut source)
        else:  #250 (line in Coconut source)
            _coconut.match_must_be_total(kind)  #250 (line in Coconut source)

else:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'XdgDirectoryList', "return": 'IO[T.List[str]]'})  #253 (line in Coconut source)
    def getXdgDirectoryList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """
    getXdgDirectoryList :: XdgDirectoryList -> IO [FilePath]
    """  #250 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        if not _coconut_match_check_1:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, XdgDataDirs):  #255 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is XdgDataDirs and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, XdgDataDirs, 'XdgDataDirs', 0)  #255 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_1 = True  #255 (line in Coconut source)
            if _coconut_match_check_1:  #255 (line in Coconut source)

                return _coconut_tail_call_of(_xdg_list)("XDG_DATA_DIRS", ["/usr/local/share/", "/usr/share/"])  #255 (line in Coconut source)

        if not _coconut_match_check_1:  #256 (line in Coconut source)
            if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, XdgConfigDirs):  #256 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is XdgConfigDirs and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, XdgConfigDirs, 'XdgConfigDirs', 0)  #256 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_1 = True  #256 (line in Coconut source)
            if _coconut_match_check_1:  #256 (line in Coconut source)

                return _coconut_tail_call_of(_xdg_list)("XDG_CONFIG_DIRS", ["/etc/xdg",])  #256 (line in Coconut source)



        if _coconut_match_check_1 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getXdgDirectoryList:', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




@_coconut_tco  #259 (line in Coconut source)
def _xdg_list(var: str, posix: T.List[str]) -> IO[T.List[str]]:  #259 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (  #260 (line in Coconut source)
        splitSearchPath(_os.environ[var]) if _os.environ.get(var)  #261 (line in Coconut source)
        else posix if _os.name != "nt"  #262 (line in Coconut source)
        else [_os.environ.get("PROGRAMDATA", "C:\\ProgramData"),]))  #263 (line in Coconut source)


#: getUserDocumentsDirectory :: IO FilePath
#: -- the home directory, except on Windows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xdg_list)  #259 (line in Coconut source)


getUserDocumentsDirectory: IO[str] = IO(  #269 (line in Coconut source)
    lambda: _os.path.join(_os.path.expanduser("~"), "Documents") if _os.name == "nt" else _os.path.expanduser("~"))  #270 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)

#: getExecSearchPath :: IO [FilePath]
getExecSearchPath: IO[T.List[str]] = getSearchPath  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)


# Paths:


@_coconut_tco  #280 (line in Coconut source)
def makeAbsolute(path: str) -> IO[str]:  #280 (line in Coconut source)
    """
    makeAbsolute :: FilePath -> IO FilePath
    -- an absolute version of path (without resolving symbolic links)
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.abspath(path))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAbsolute)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def canonicalizePath(path: str) -> IO[str]:  #288 (line in Coconut source)
    """
    canonicalizePath :: FilePath -> IO FilePath
    -- an absolute version of path, with symbolic links resolved
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.realpath(path))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizePath)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def makeRelativeToCurrentDirectory(path: str) -> IO[str]:  #296 (line in Coconut source)
    """
    makeRelativeToCurrentDirectory :: FilePath -> IO FilePath
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: makeRelative(_os.getcwd(), path))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelativeToCurrentDirectory)  #296 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def doesPathExist(path: str) -> IO[bool]:  #303 (line in Coconut source)
    """
    doesPathExist :: FilePath -> IO Bool
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.exists(path))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesPathExist)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def doesFileExist(path: str) -> IO[bool]:  #310 (line in Coconut source)
    """
    doesFileExist :: FilePath -> IO Bool
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.isfile(path))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesFileExist)  #310 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def doesDirectoryExist(path: str) -> IO[bool]:  #317 (line in Coconut source)
    """
    doesDirectoryExist :: FilePath -> IO Bool
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.isdir(path))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesDirectoryExist)  #317 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def pathIsSymbolicLink(path: str) -> IO[bool]:  #324 (line in Coconut source)
    """
    pathIsSymbolicLink :: FilePath -> IO Bool
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.islink(path))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathIsSymbolicLink)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def getSymbolicLinkTarget(path: str) -> IO[str]:  #331 (line in Coconut source)
    """
    getSymbolicLinkTarget :: FilePath -> IO FilePath
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.readlink(path))  #335 (line in Coconut source)


#: the file extension of executables on this platform ("" or ".exe")
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSymbolicLinkTarget)  #331 (line in Coconut source)


exeExtension: str = ".exe" if _os.name == "nt" else ""  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def findExecutable(name: str) -> IO[Maybe[str]]:  #342 (line in Coconut source)
    """
    findExecutable :: String -> IO (Maybe FilePath)
    -- searches the PATH for an executable
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _maybe(_shutil.which(name)))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutable)  #342 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def findExecutablesInDirectories(dirs: _coconut.typing.Iterable[str], name: str) -> IO[T.List[str]]:  #350 (line in Coconut source)
    """
    findExecutablesInDirectories :: [FilePath] -> String -> IO [FilePath]
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find_files(dirs, name + exeExtension, lambda p: _os.access(p, _os.X_OK)))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutablesInDirectories)  #350 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def findExecutables(name: str) -> IO[T.List[str]]:  #357 (line in Coconut source)
    """
    findExecutables :: String -> IO [FilePath]
    -- every executable called name in the PATH
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(getExecSearchPath.__bind__)(_coconut_complex_partial(findExecutablesInDirectories, {1: name}, 2, ()))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutables)  #357 (line in Coconut source)


def _find_files(dirs: _coconut.typing.Iterable[str], name: str, cond: _coconut.typing.Callable[[str], bool]) -> T.List[str]:  #365 (line in Coconut source)
    return [p for p in (_os.path.join(d, name) for d in dirs) if _os.path.isfile(p) and cond(p)]  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_files)  #365 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def findFiles(dirs: _coconut.typing.Iterable[str], name: str) -> IO[T.List[str]]:  #369 (line in Coconut source)
    """
    findFiles :: [FilePath] -> String -> IO [FilePath]
    -- every dir </> name in dirs that's a file
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find_files(dirs, name, const(True)))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFiles)  #369 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def findFilesWith(cond: _coconut.typing.Callable[[str], IO[bool]], dirs: _coconut.typing.Iterable[str], name: str) -> IO[T.List[str]]:  #377 (line in Coconut source)
    """
    findFilesWith :: (FilePath -> IO Bool) -> [FilePath] -> String -> IO [FilePath]
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find_files(dirs, name, _coconut_base_compose(cond, (unIO, 0, False))))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFilesWith)  #377 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def findFile(dirs: _coconut.typing.Iterable[str], name: str) -> IO[Maybe[str]]:  #384 (line in Coconut source)
    """
    findFile :: [FilePath] -> String -> IO (Maybe FilePath)
    -- the first dir </> name in dirs that's a file
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda fs: Just(fs[0]) if fs else nothing, findFiles(dirs, name))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFile)  #384 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def findFileWith(cond: _coconut.typing.Callable[[str], IO[bool]], dirs: _coconut.typing.Iterable[str], name: str) -> IO[Maybe[str]]:  #392 (line in Coconut source)
    """
    findFileWith :: (FilePath -> IO Bool) -> [FilePath] -> String -> IO (Maybe FilePath)
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda fs: Just(fs[0]) if fs else nothing, findFilesWith(cond, dirs, name))  #396 (line in Coconut source)


# Metadata:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFileWith)  #392 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def getFileSize(path: str) -> IO[int]:  #402 (line in Coconut source)
    """
    getFileSize :: FilePath -> IO Integer
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.getsize(path))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileSize)  #402 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def _utc(timestamp: float) -> _datetime.datetime:  #409 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.datetime.fromtimestamp)(timestamp, _datetime.timezone.utc)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc)  #409 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def getModificationTime(path: str) -> IO[_datetime.datetime]:  #413 (line in Coconut source)
    """
    getModificationTime :: FilePath -> IO UTCTime
    -- a timezone-aware datetime in UTC
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _utc(_os.path.getmtime(path)))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModificationTime)  #413 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def getAccessTime(path: str) -> IO[_datetime.datetime]:  #421 (line in Coconut source)
    """
    getAccessTime :: FilePath -> IO UTCTime
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _utc(_os.path.getatime(path)))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTime)  #421 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def _set_times(path: str, atime: _coconut.typing.Optional[_datetime.datetime], mtime: _coconut.typing.Optional[_datetime.datetime]) -> None:  #428 (line in Coconut source)
    _coconut_where_now_0 = _os.stat(path)  #430 (line in Coconut source)


    return _coconut_tail_call_of(_os.utime)(path, ns=((_coconut_where_now_0.st_atime_ns if (__coconut_none_coalesce_0__ := _nanoseconds(atime)) is None else __coconut_none_coalesce_0__), (_coconut_where_now_0.st_mtime_ns if (__coconut_none_coalesce_1__ := _nanoseconds(mtime)) is None else __coconut_none_coalesce_1__)))  #429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_times)  #428 (line in Coconut source)


def _nanoseconds(t: _coconut.typing.Optional[_datetime.datetime]) -> _coconut.typing.Optional[int]:  #433 (line in Coconut source)
    return None if t is None else (t - _utc(0)) // _datetime.timedelta(microseconds=1) * 1000  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nanoseconds)  #433 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def setAccessTime(path: str, t: _datetime.datetime) -> IO[Unit]:  #437 (line in Coconut source)
    """
    setAccessTime :: FilePath -> UTCTime -> IO ()
    """  #440 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_set_times, path, t, None)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAccessTime)  #437 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def setModificationTime(path: str, t: _datetime.datetime) -> IO[Unit]:  #444 (line in Coconut source)
    """
    setModificationTime :: FilePath -> UTCTime -> IO ()
    """  #447 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_set_times, path, None, t)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setModificationTime)  #444 (line in Coconut source)


class Permissions(_coconut.typing.NamedTuple("Permissions", [("readable", 'bool'), ("writable", 'bool'), ("executable", 'bool'), ("searchable", 'bool')])):  #451 (line in Coconut source)
    """
    data Permissions = Permissions {readable, writable, executable, searchable :: Bool}
    -- a directory is searchable (and never executable); a file is
    --  executable (and never searchable)
    """  #456 (line in Coconut source)


    __slots__ = ()  #451 (line in Coconut source)
    _coconut_is_data = True  #451 (line in Coconut source)
    __match_args__ = ('readable', 'writable', 'executable', 'searchable')  #451 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #451 (line in Coconut source)
    def __eq__(self, other):  #451 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #451 (line in Coconut source)
    def __hash__(self):  #451 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #451 (line in Coconut source)
    if not TYPE_CHECKING:  #451 (line in Coconut source)
        readable: bool  #451 (line in Coconut source)
        writable: bool  #451 (line in Coconut source)
        executable: bool  #451 (line in Coconut source)
        searchable: bool  #451 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #451 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #451 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #451 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #451 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #451 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (readable, writable, executable, searchable,) = _coconut.data_field_getters(4)  #451 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #451 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('readable', 'writable', 'executable', 'searchable'))  #451 (line in Coconut source)

emptyPermissions = Permissions(False, False, False, False)  #459 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def setOwnerReadable(b: bool, p: Permissions) -> Permissions:  #462 (line in Coconut source)
    """
    setOwnerReadable :: Bool -> Permissions -> Permissions
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(readable=b)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerReadable)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def setOwnerWritable(b: bool, p: Permissions) -> Permissions:  #469 (line in Coconut source)
    """
    setOwnerWritable :: Bool -> Permissions -> Permissions
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(writable=b)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerWritable)  #469 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def setOwnerExecutable(b: bool, p: Permissions) -> Permissions:  #476 (line in Coconut source)
    """
    setOwnerExecutable :: Bool -> Permissions -> Permissions
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(executable=b)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerExecutable)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def setOwnerSearchable(b: bool, p: Permissions) -> Permissions:  #483 (line in Coconut source)
    """
    setOwnerSearchable :: Bool -> Permissions -> Permissions
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(searchable=b)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerSearchable)  #483 (line in Coconut source)


def _get_permissions(path: str) -> Permissions:  #490 (line in Coconut source)
    if not _os.path.exists(path):  #491 (line in Coconut source)
        raise FileNotFoundError(path)  #492 (line in Coconut source)
    is_dir = _os.path.isdir(path)  #493 (line in Coconut source)
    return Permissions(  #494 (line in Coconut source)
        readable=_os.access(path, _os.R_OK),  #495 (line in Coconut source)
        writable=_os.access(path, _os.W_OK),  #496 (line in Coconut source)
        executable=not is_dir and _os.access(path, _os.X_OK),  #497 (line in Coconut source)
        searchable=is_dir and _os.access(path, _os.X_OK))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_permissions)  #490 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def getPermissions(path: str) -> IO[Permissions]:  #502 (line in Coconut source)
    """
    getPermissions :: FilePath -> IO Permissions
    -- the current user's permissions on path
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_permissions(path))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPermissions)  #502 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def _set_permissions(path: str, p: Permissions) -> None:  #510 (line in Coconut source)
    _coconut_where_bits_0 = [  #512 (line in Coconut source)
        (p.readable, _stat.S_IRUSR),  #513 (line in Coconut source)
        (p.writable, _stat.S_IWUSR),  #514 (line in Coconut source)
        (p.executable or p.searchable, _stat.S_IXUSR)]  #515 (line in Coconut source)
    _coconut_where_others_0 = _os.stat(path).st_mode & ~(_stat.S_IRUSR | _stat.S_IWUSR | _stat.S_IXUSR)  #517 (line in Coconut source)
    _coconut_where_mode_0 = reduce((_coconut.operator.or_), (bit for on, bit in _coconut_where_bits_0 if on), _coconut_where_others_0)  #518 (line in Coconut source)


    return _coconut_tail_call_of(_os.chmod)(path, _coconut_where_mode_0)  #511 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_permissions)  #510 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def setPermissions(path: str, p: Permissions) -> IO[Unit]:  #521 (line in Coconut source)
    """
    setPermissions :: FilePath -> Permissions -> IO ()
    -- sets the owner's permission bits (the rest are left alone)
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_set_permissions, path, p)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPermissions)  #521 (line in Coconut source)


readable = ((lambda _coconut_obj: _coconut_obj.readable) if TYPE_CHECKING else _coconut.operator.attrgetter("readable"))  #529 (line in Coconut source)
writable = ((lambda _coconut_obj: _coconut_obj.writable) if TYPE_CHECKING else _coconut.operator.attrgetter("writable"))  #530 (line in Coconut source)
executable = ((lambda _coconut_obj: _coconut_obj.executable) if TYPE_CHECKING else _coconut.operator.attrgetter("executable"))  #531 (line in Coconut source)
searchable = ((lambda _coconut_obj: _coconut_obj.searchable) if TYPE_CHECKING else _coconut.operator.attrgetter("searchable"))  #532 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def copyPermissions(source: str, target: str) -> IO[Unit]:  #535 (line in Coconut source)
    """
    copyPermissions :: FilePath -> FilePath -> IO ()
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_shutil.copymode, source, target)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyPermissions)  #535 (line in Coconut source)


__all__ = [  #542 (line in Coconut source)
    "createDirectory",  #543 (line in Coconut source)
    "createDirectoryIfMissing",  #544 (line in Coconut source)
    "removeDirectory",  #545 (line in Coconut source)
    "removeDirectoryRecursive",  #546 (line in Coconut source)
    "removePathForcibly",  #547 (line in Coconut source)
    "removeFile",  #548 (line in Coconut source)
    "renameFile",  #549 (line in Coconut source)
    "renameDirectory",  #550 (line in Coconut source)
    "renamePath",  #551 (line in Coconut source)
    "copyFile",  #552 (line in Coconut source)
    "copyFileWithMetadata",  #553 (line in Coconut source)
    "createFileLink",  #554 (line in Coconut source)
    "createDirectoryLink",  #555 (line in Coconut source)
    "listDirectory",  #556 (line in Coconut source)
    "getDirectoryContents",  #557 (line in Coconut source)
    "getCurrentDirectory",  #558 (line in Coconut source)
    "setCurrentDirectory",  #559 (line in Coconut source)
    "withCurrentDirectory",  #560 (line in Coconut source)
    "getHomeDirectory",  #561 (line in Coconut source)
    "getTemporaryDirectory",  #562 (line in Coconut source)
    "getAppUserDataDirectory",  #563 (line in Coconut source)
    "makeAbsolute",  #564 (line in Coconut source)
    "canonicalizePath",  #565 (line in Coconut source)
    "makeRelativeToCurrentDirectory",  #566 (line in Coconut source)
    "doesPathExist",  #567 (line in Coconut source)
    "doesFileExist",  #568 (line in Coconut source)
    "doesDirectoryExist",  #569 (line in Coconut source)
    "pathIsSymbolicLink",  #570 (line in Coconut source)
    "getSymbolicLinkTarget",  #571 (line in Coconut source)
    "exeExtension",  #572 (line in Coconut source)
    "findExecutable",  #573 (line in Coconut source)
    "findFiles",  #574 (line in Coconut source)
    "findFilesWith",  #575 (line in Coconut source)
    "findFile",  #576 (line in Coconut source)
    "getFileSize",  #577 (line in Coconut source)
    "getModificationTime",  #578 (line in Coconut source)
    "getAccessTime",  #579 (line in Coconut source)
    "Permissions",  #580 (line in Coconut source)
    "emptyPermissions",  #581 (line in Coconut source)
    "setOwnerReadable",  #582 (line in Coconut source)
    "setOwnerWritable",  #583 (line in Coconut source)
    "setOwnerExecutable",  #584 (line in Coconut source)
    "setOwnerSearchable",  #585 (line in Coconut source)
    "getPermissions",  #586 (line in Coconut source)
    "setPermissions",  #587 (line in Coconut source)
    "XdgDirectory",  #588 (line in Coconut source)
    "XdgData",  #589 (line in Coconut source)
    "XdgConfig",  #590 (line in Coconut source)
    "XdgCache",  #591 (line in Coconut source)
    "XdgState",  #592 (line in Coconut source)
    "getXdgDirectory",  #593 (line in Coconut source)
    "XdgDirectoryList",  #594 (line in Coconut source)
    "XdgDataDirs",  #595 (line in Coconut source)
    "XdgConfigDirs",  #596 (line in Coconut source)
    "getXdgDirectoryList",  #597 (line in Coconut source)
    "getUserDocumentsDirectory",  #598 (line in Coconut source)
    "getExecSearchPath",  #599 (line in Coconut source)
    "findExecutables",  #600 (line in Coconut source)
    "findExecutablesInDirectories",  #601 (line in Coconut source)
    "findFileWith",  #602 (line in Coconut source)
    "removeDirectoryLink",  #603 (line in Coconut source)
    "readable",  #604 (line in Coconut source)
    "writable",  #605 (line in Coconut source)
    "executable",  #606 (line in Coconut source)
    "searchable",  #607 (line in Coconut source)
    "copyPermissions",  #608 (line in Coconut source)
    "setAccessTime",  #609 (line in Coconut source)
    "setModificationTime"]  #610 (line in Coconut source)
