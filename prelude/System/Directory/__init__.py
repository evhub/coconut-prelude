#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2fab8437

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import shutil as _shutil  #9 (line in Coconut source)
import stat as _stat  #10 (line in Coconut source)
import tempfile as _tempfile  #11 (line in Coconut source)
import datetime as _datetime  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import seqM  #14 (line in Coconut source)
from prelude.base.deriving import Bounded  #15 (line in Coconut source)
from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.deriving import Enum  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #15 (line in Coconut source)
from prelude.base.deriving import Read  #15 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.io import unIO  #17 (line in Coconut source)
from prelude.System.FilePath import makeRelative  #18 (line in Coconut source)
from prelude.System.FilePath import getSearchPath  #18 (line in Coconut source)
from prelude.System.FilePath import splitSearchPath  #18 (line in Coconut source)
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

@_coconut_tco  #169 (line in Coconut source)
def withCurrentDirectory(path: str, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #165 (line in Coconut source)
    """
    withCurrentDirectory :: FilePath -> IO a -> IO a
    -- runs action in path, then changes back (even if action raises)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #170 (line in Coconut source)
        getCurrentDirectory,  #171 (line in Coconut source)
        setCurrentDirectory,  #172 (line in Coconut source)
        lambda _: (seqM)(setCurrentDirectory(path), action))  #173 (line in Coconut source)


#: getHomeDirectory :: IO FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCurrentDirectory)  #165 (line in Coconut source)


getHomeDirectory: IO[str] = IO(lambda: _os.path.expanduser("~"))  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)

#: getTemporaryDirectory :: IO FilePath
getTemporaryDirectory: IO[str] = IO(  #181 (line in Coconut source)
    lambda: _os.environ.get("TMPDIR") or _tempfile.gettempdir())  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #181 (line in Coconut source)
    _coconut.globals())  #182 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def getAppUserDataDirectory(app: str) -> IO[str]:  #186 (line in Coconut source)
    """
    getAppUserDataDirectory :: String -> IO FilePath
    -- e.g. ~/.app on POSIX and %APPDATA%/app on Windows
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #191 (line in Coconut source)
        lambda: _os.path.join(  #192 (line in Coconut source)
            _os.environ["APPDATA"], app  #193 (line in Coconut source)
        ) if _os.name == "nt" and "APPDATA" in _os.environ else _os.path.join(_os.path.expanduser("~"), "." + app))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAppUserDataDirectory)  #186 (line in Coconut source)


@deriving(Ord, Enum, Bounded, Read)  #198 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('XdgDirectory'))  #199 (line in Coconut source)
class _coconut_union_XdgDirectory(_coconut.union_base):  #199 (line in Coconut source)
    """
    data XdgDirectory = XdgData | XdgConfig | XdgCache | XdgState
    -- directories for an application's files: data (like /usr/share, but for
    --  one user), configuration, a cache, and state (like logs and history)
    """  #204 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XdgData], _coconut.typing.Type[XdgConfig], _coconut.typing.Type[XdgCache], _coconut.typing.Type[XdgState]], ...]]'  #199 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XdgDirectory]]'  #199 (line in Coconut source)
    else:  #199 (line in Coconut source)
        _coconut_union_variants = ('XdgData', 'XdgConfig', 'XdgCache', 'XdgState')  #199 (line in Coconut source)
class XdgData(_coconut_union_XdgDirectory, _coconut.collections.namedtuple("XdgData", ()), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ()  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)

class XdgConfig(_coconut_union_XdgDirectory, _coconut.collections.namedtuple("XdgConfig", ()), _coconut.union_variant):  #206 (line in Coconut source)
    __slots__ = ()  #206 (line in Coconut source)
    _coconut_is_data = True  #206 (line in Coconut source)
    __match_args__ = ()  #206 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #206 (line in Coconut source)
    def __eq__(self, other):  #206 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #206 (line in Coconut source)
    def __hash__(self):  #206 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #206 (line in Coconut source)
    if not TYPE_CHECKING:  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #206 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #206 (line in Coconut source)

class XdgCache(_coconut_union_XdgDirectory, _coconut.collections.namedtuple("XdgCache", ()), _coconut.union_variant):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ()  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)

class XdgState(_coconut_union_XdgDirectory, _coconut.collections.namedtuple("XdgState", ()), _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ()  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)



if TYPE_CHECKING:  #199 (line in Coconut source)
    XdgDirectory: _coconut.typing.TypeAlias = XdgData | XdgConfig | XdgCache | XdgState  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    _coconut_union_XdgDirectory.__union_variants__ = (XdgData, XdgConfig, XdgCache, XdgState)  #199 (line in Coconut source)
    _coconut_union_XdgDirectory.__union__ = _coconut_union_XdgDirectory  #199 (line in Coconut source)
    XdgDirectory = _coconut_union_XdgDirectory  #199 (line in Coconut source)

@deriving(Ord, Enum, Bounded, Read)  #211 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('XdgDirectoryList'))  #212 (line in Coconut source)
class _coconut_union_XdgDirectoryList(_coconut.union_base):  #212 (line in Coconut source)
    """
    data XdgDirectoryList = XdgDataDirs | XdgConfigDirs
    -- the directories to search for data and configuration files, after the
    --  user's own
    """  #217 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    if TYPE_CHECKING:  #212 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XdgDataDirs], _coconut.typing.Type[XdgConfigDirs]], ...]]'  #212 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XdgDirectoryList]]'  #212 (line in Coconut source)
    else:  #212 (line in Coconut source)
        _coconut_union_variants = ('XdgDataDirs', 'XdgConfigDirs')  #212 (line in Coconut source)
class XdgDataDirs(_coconut_union_XdgDirectoryList, _coconut.collections.namedtuple("XdgDataDirs", ()), _coconut.union_variant):  #218 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ()  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)

class XdgConfigDirs(_coconut_union_XdgDirectoryList, _coconut.collections.namedtuple("XdgConfigDirs", ()), _coconut.union_variant):  #219 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ()  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)



if TYPE_CHECKING:  #212 (line in Coconut source)
    XdgDirectoryList: _coconut.typing.TypeAlias = XdgDataDirs | XdgConfigDirs  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    _coconut_union_XdgDirectoryList.__union_variants__ = (XdgDataDirs, XdgConfigDirs)  #212 (line in Coconut source)
    _coconut_union_XdgDirectoryList.__union__ = _coconut_union_XdgDirectoryList  #212 (line in Coconut source)
    XdgDirectoryList = _coconut_union_XdgDirectoryList  #212 (line in Coconut source)

if TYPE_CHECKING:  #222 (line in Coconut source)
    def _xdg_place(kind: XdgDirectory) -> (_coconut.typing.Tuple[str, str, (_coconut.typing.Tuple[str, str])]):  #222 (line in Coconut source)
        """The variable that sets a directory, and where it is by default on POSIX and (under which variable) on Windows."""  #222 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #222 (line in Coconut source)
            if _coconut.isinstance(kind, XdgData) or _coconut.isinstance(kind, XdgConfig) or _coconut.isinstance(kind, XdgCache) or _coconut.isinstance(kind, XdgState):  #222 (line in Coconut source)
                pass  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #222 (line in Coconut source)
        if _coconut.isinstance(kind, XdgData):  #225 (line in Coconut source)
            return ("XDG_DATA_HOME", ".local/share", ("APPDATA", ""))  #225 (line in Coconut source)
        if _coconut.isinstance(kind, XdgConfig):  #226 (line in Coconut source)
            return ("XDG_CONFIG_HOME", ".config", ("APPDATA", ""))  #226 (line in Coconut source)
        if _coconut.isinstance(kind, XdgCache):  #227 (line in Coconut source)
            return ("XDG_CACHE_HOME", ".cache", ("LOCALAPPDATA", "cache"))  #227 (line in Coconut source)
        if _coconut.isinstance(kind, XdgState):  #228 (line in Coconut source)
            return ("XDG_STATE_HOME", ".local/state", ("LOCALAPPDATA", ""))  #228 (line in Coconut source)


        raise _coconut.NotImplementedError  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'XdgDirectory', "return": '(_coconut.typing.Tuple[str, str, (_coconut.typing.Tuple[str, str])])'})  #222 (line in Coconut source)
    def _xdg_place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """The variable that sets a directory, and where it is by default on POSIX and (under which variable) on Windows."""  #222 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_0:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, XdgData):  #225 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, XdgData, 'XdgData', 0)  #225 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_0 = True  #225 (line in Coconut source)
            if _coconut_match_check_0:  #225 (line in Coconut source)

                return ("XDG_DATA_HOME", ".local/share", ("APPDATA", ""))  #225 (line in Coconut source)

        if not _coconut_match_check_0:  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, XdgConfig):  #226 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, XdgConfig, 'XdgConfig', 0)  #226 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_0 = True  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)

                return ("XDG_CONFIG_HOME", ".config", ("APPDATA", ""))  #226 (line in Coconut source)

        if not _coconut_match_check_0:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, XdgCache):  #227 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, XdgCache, 'XdgCache', 0)  #227 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_0 = True  #227 (line in Coconut source)
            if _coconut_match_check_0:  #227 (line in Coconut source)

                return ("XDG_CACHE_HOME", ".cache", ("LOCALAPPDATA", "cache"))  #227 (line in Coconut source)

        if not _coconut_match_check_0:  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, XdgState):  #228 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, XdgState, 'XdgState', 0)  #228 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_0 = True  #228 (line in Coconut source)
            if _coconut_match_check_0:  #228 (line in Coconut source)

                return ("XDG_STATE_HOME", ".local/state", ("LOCALAPPDATA", ""))  #228 (line in Coconut source)



        if _coconut_match_check_0 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _xdg_place', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




def _absolute_or(path: str, default: str) -> str:  #231 (line in Coconut source)
    # (the specification says to ignore relative paths)
    return path if _os.path.isabs(path) else default  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_absolute_or)  #231 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _xdg_directory(kind: XdgDirectory, path: str) -> str:  #236 (line in Coconut source)
    _coconut_where_var_0, _coconut_where_posix_0, (_coconut_where_windows_var_0, _coconut_where_windows_0) = _xdg_place(kind)  #238 (line in Coconut source)
    _coconut_where_default_0 = _os.path.join(  #239 (line in Coconut source)
        _os.path.expanduser("~"),  #240 (line in Coconut source)
        _coconut_where_posix_0) if _os.name != "nt" else _os.path.join(_os.environ.get(_coconut_where_windows_var_0, _os.path.expanduser("~")), _coconut_where_windows_0)  #241 (line in Coconut source)
    _coconut_where_base_0 = _absolute_or(_os.environ.get(_coconut_where_var_0, ""), _coconut_where_default_0)  #242 (line in Coconut source)


    if path:  #237 (line in Coconut source)
        return _coconut_tail_call_of(_os.path.join)(_coconut_where_base_0, path)  #237 (line in Coconut source)
    return _coconut_where_base_0  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xdg_directory)  #236 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def getXdgDirectory(kind: XdgDirectory, path: str) -> IO[str]:  #245 (line in Coconut source)
    """
    getXdgDirectory :: XdgDirectory -> FilePath -> IO FilePath
    -- path (usually an application's name) in one of the XDG directories,
    --  e.g. unIO(getXdgDirectory(XdgConfig(), "app")) == "/home/me/.config/app"
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _xdg_directory(kind, path))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getXdgDirectory)  #245 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def getXdgDirectoryList(kind: XdgDirectoryList) -> IO[T.List[str]]:  #254 (line in Coconut source)
        """
    getXdgDirectoryList :: XdgDirectoryList -> IO [FilePath]
    """  #254 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #254 (line in Coconut source)
            if _coconut.isinstance(kind, XdgDataDirs) or _coconut.isinstance(kind, XdgConfigDirs):  #254 (line in Coconut source)
                pass  #254 (line in Coconut source)
            else:  #254 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #254 (line in Coconut source)
        if _coconut.isinstance(kind, XdgDataDirs):  #259 (line in Coconut source)
            return _xdg_list(  #259 (line in Coconut source)
                "XDG_DATA_DIRS", ["/usr/local/share/", "/usr/share/"])  #260 (line in Coconut source)
        if _coconut.isinstance(kind, XdgConfigDirs):  #262 (line in Coconut source)
            return _xdg_list("XDG_CONFIG_DIRS", ["/etc/xdg",])  #262 (line in Coconut source)


        raise _coconut.NotImplementedError  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'XdgDirectoryList', "return": 'IO[T.List[str]]'})  #254 (line in Coconut source)
    def getXdgDirectoryList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)
        """
    getXdgDirectoryList :: XdgDirectoryList -> IO [FilePath]
    """  #254 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        if not _coconut_match_check_1:  #259 (line in Coconut source)
            if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, XdgDataDirs):  #259 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, XdgDataDirs, 'XdgDataDirs', 0)  #259 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_1 = True  #259 (line in Coconut source)
            if _coconut_match_check_1:  #259 (line in Coconut source)

                return _coconut_tail_call_of(_xdg_list)(  #259 (line in Coconut source)
                    "XDG_DATA_DIRS", ["/usr/local/share/", "/usr/share/"])  #260 (line in Coconut source)

        if not _coconut_match_check_1:  #262 (line in Coconut source)
            if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, XdgConfigDirs):  #262 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, XdgConfigDirs, 'XdgConfigDirs', 0)  #262 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_1 = True  #262 (line in Coconut source)
            if _coconut_match_check_1:  #262 (line in Coconut source)

                return _coconut_tail_call_of(_xdg_list)("XDG_CONFIG_DIRS", ["/etc/xdg",])  #262 (line in Coconut source)



        if _coconut_match_check_1 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getXdgDirectoryList', _coconut_match_args, _coconut_match_kwargs)  #254 (line in Coconut source)




@_coconut_tco  #265 (line in Coconut source)
def _xdg_list(var: str, posix: T.List[str]) -> IO[T.List[str]]:  #265 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (  #266 (line in Coconut source)
        splitSearchPath(_os.environ[var]) if _os.environ.get(var)  #267 (line in Coconut source)
        else posix if _os.name != "nt"  #268 (line in Coconut source)
        else [_os.environ.get("PROGRAMDATA", "C:\\ProgramData"),]))  #269 (line in Coconut source)


#: getUserDocumentsDirectory :: IO FilePath
#: -- the home directory, except on Windows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xdg_list)  #265 (line in Coconut source)


getUserDocumentsDirectory: IO[str] = IO(  #275 (line in Coconut source)
    lambda: _os.path.join(  #276 (line in Coconut source)
        _os.path.expanduser("~"), "Documents"  #277 (line in Coconut source)
    ) if _os.name == "nt" else _os.path.expanduser("~"))  #278 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)

#: getExecSearchPath :: IO [FilePath]
getExecSearchPath: IO[T.List[str]] = getSearchPath  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #282 (line in Coconut source)


# Paths:


@_coconut_tco  #288 (line in Coconut source)
def makeAbsolute(path: str) -> IO[str]:  #288 (line in Coconut source)
    """
    makeAbsolute :: FilePath -> IO FilePath
    -- an absolute version of path (without resolving symbolic links)
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.abspath(path))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAbsolute)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def canonicalizePath(path: str) -> IO[str]:  #296 (line in Coconut source)
    """
    canonicalizePath :: FilePath -> IO FilePath
    -- an absolute version of path, with symbolic links resolved
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.realpath(path))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizePath)  #296 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def makeRelativeToCurrentDirectory(path: str) -> IO[str]:  #304 (line in Coconut source)
    """
    makeRelativeToCurrentDirectory :: FilePath -> IO FilePath
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: makeRelative(_os.getcwd(), path))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelativeToCurrentDirectory)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def doesPathExist(path: str) -> IO[bool]:  #311 (line in Coconut source)
    """
    doesPathExist :: FilePath -> IO Bool
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.exists(path))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesPathExist)  #311 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def doesFileExist(path: str) -> IO[bool]:  #318 (line in Coconut source)
    """
    doesFileExist :: FilePath -> IO Bool
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.isfile(path))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesFileExist)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def doesDirectoryExist(path: str) -> IO[bool]:  #325 (line in Coconut source)
    """
    doesDirectoryExist :: FilePath -> IO Bool
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.isdir(path))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesDirectoryExist)  #325 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def pathIsSymbolicLink(path: str) -> IO[bool]:  #332 (line in Coconut source)
    """
    pathIsSymbolicLink :: FilePath -> IO Bool
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.islink(path))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathIsSymbolicLink)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def getSymbolicLinkTarget(path: str) -> IO[str]:  #339 (line in Coconut source)
    """
    getSymbolicLinkTarget :: FilePath -> IO FilePath
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _plain(_os.readlink(path)))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSymbolicLinkTarget)  #339 (line in Coconut source)


def _plain(target: str) -> str:  #346 (line in Coconut source)
    r"""Without the \\?\ that Windows puts before the absolute path of a link's target."""  #347 (line in Coconut source)
    return (  #348 (line in Coconut source)
        target  #349 (line in Coconut source)
        if not target.startswith("\\\\?\\") or target.startswith("\\\\?\\UNC")  #350 (line in Coconut source)
        else target[4:])  #351 (line in Coconut source)


#: the file extension of executables on this platform ("" or ".exe")
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #346 (line in Coconut source)


exeExtension: str = ".exe" if _os.name == "nt" else ""  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #356 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def findExecutable(name: str) -> IO[Maybe[str]]:  #359 (line in Coconut source)
    """
    findExecutable :: String -> IO (Maybe FilePath)
    -- searches the PATH for an executable
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _maybe(_shutil.which(name)))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutable)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def findExecutablesInDirectories(dirs: _coconut.typing.Iterable[str], name: str) -> IO[T.List[str]]:  #367 (line in Coconut source)
    """
    findExecutablesInDirectories :: [FilePath] -> String -> IO [FilePath]
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find_files(dirs, name + exeExtension, lambda p: _os.access(p, _os.X_OK)))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutablesInDirectories)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def findExecutables(name: str) -> IO[T.List[str]]:  #374 (line in Coconut source)
    """
    findExecutables :: String -> IO [FilePath]
    -- every executable called name in the PATH
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(getExecSearchPath.__bind__)(_coconut_complex_partial(findExecutablesInDirectories, {1: name}, 2, ()))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutables)  #374 (line in Coconut source)


def _find_files(dirs: _coconut.typing.Iterable[str], name: str, cond: _coconut.typing.Callable[[str], bool]) -> T.List[str]:  #382 (line in Coconut source)
    return [p for p in (_os.path.join(d, name) for d in dirs) if _os.path.isfile(p) and cond(p)]  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_files)  #382 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def findFiles(dirs: _coconut.typing.Iterable[str], name: str) -> IO[T.List[str]]:  #386 (line in Coconut source)
    """
    findFiles :: [FilePath] -> String -> IO [FilePath]
    -- every dir </> name in dirs that's a file
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find_files(dirs, name, const(True)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFiles)  #386 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def findFilesWith(cond: _coconut.typing.Callable[[str], IO[bool]], dirs: _coconut.typing.Iterable[str], name: str) -> IO[T.List[str]]:  #394 (line in Coconut source)
    """
    findFilesWith :: (FilePath -> IO Bool) -> [FilePath] -> String -> IO [FilePath]
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find_files(dirs, name, _coconut_base_compose(cond, (unIO, 0, False))))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFilesWith)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def findFile(dirs: _coconut.typing.Iterable[str], name: str) -> IO[Maybe[str]]:  #401 (line in Coconut source)
    """
    findFile :: [FilePath] -> String -> IO (Maybe FilePath)
    -- the first dir </> name in dirs that's a file
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda fs: Just(fs[0]) if fs else nothing, findFiles(dirs, name))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFile)  #401 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def findFileWith(cond: _coconut.typing.Callable[[str], IO[bool]], dirs: _coconut.typing.Iterable[str], name: str) -> IO[Maybe[str]]:  #409 (line in Coconut source)
    """
    findFileWith :: (FilePath -> IO Bool) -> [FilePath] -> String -> IO (Maybe FilePath)
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda fs: Just(fs[0]) if fs else nothing, findFilesWith(cond, dirs, name))  #413 (line in Coconut source)


# Metadata:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFileWith)  #409 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def getFileSize(path: str) -> IO[int]:  #419 (line in Coconut source)
    """
    getFileSize :: FilePath -> IO Integer
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.getsize(path))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileSize)  #419 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def _utc(timestamp: float) -> _datetime.datetime:  #426 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.datetime.fromtimestamp)(timestamp, _datetime.timezone.utc)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc)  #426 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def getModificationTime(path: str) -> IO[_datetime.datetime]:  #430 (line in Coconut source)
    """
    getModificationTime :: FilePath -> IO UTCTime
    -- a timezone-aware datetime in UTC
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _utc(_os.path.getmtime(path)))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModificationTime)  #430 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def getAccessTime(path: str) -> IO[_datetime.datetime]:  #438 (line in Coconut source)
    """
    getAccessTime :: FilePath -> IO UTCTime
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _utc(_os.path.getatime(path)))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTime)  #438 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def _set_times(  #445 (line in Coconut source)
    path: str,  #446 (line in Coconut source)
    atime: _coconut.typing.Optional[_datetime.datetime],  #447 (line in Coconut source)
    mtime: _coconut.typing.Optional[_datetime.datetime]) -> None:  #448 (line in Coconut source)
    _coconut_where_now_0 = _os.stat(path)  #457 (line in Coconut source)


    return _coconut_tail_call_of(_os.utime)(  #450 (line in Coconut source)
        path,  #451 (line in Coconut source)
        ns=(  #452 (line in Coconut source)
            (_coconut_where_now_0.st_atime_ns if (__coconut_none_coalesce_0__ := _nanoseconds(atime)) is None else __coconut_none_coalesce_0__),  #453 (line in Coconut source)
            (_coconut_where_now_0.st_mtime_ns if (__coconut_none_coalesce_1__ := _nanoseconds(mtime)) is None else __coconut_none_coalesce_1__)))  #454 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_times)  #445 (line in Coconut source)


def _nanoseconds(t: _coconut.typing.Optional[_datetime.datetime]) -> _coconut.typing.Optional[int]:  #460 (line in Coconut source)
    return None if t is None else (t - _utc(0)) // _datetime.timedelta(microseconds=1) * 1000  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nanoseconds)  #460 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def setAccessTime(path: str, t: _datetime.datetime) -> IO[Unit]:  #464 (line in Coconut source)
    """
    setAccessTime :: FilePath -> UTCTime -> IO ()
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_set_times, path, t, None)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAccessTime)  #464 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def setModificationTime(path: str, t: _datetime.datetime) -> IO[Unit]:  #471 (line in Coconut source)
    """
    setModificationTime :: FilePath -> UTCTime -> IO ()
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_set_times, path, None, t)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setModificationTime)  #471 (line in Coconut source)


class Permissions(_coconut.NamedTuple("Permissions", [("readable", 'bool'), ("writable", 'bool'), ("executable", 'bool'), ("searchable", 'bool')])):  #478 (line in Coconut source)
    """
    data Permissions = Permissions {readable, writable, executable, searchable :: Bool}
    -- a directory is searchable (and never executable); a file is
    --  executable (and never searchable)
    """  #483 (line in Coconut source)


    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('readable', 'writable', 'executable', 'searchable')  #478 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        readable: bool  #478 (line in Coconut source)
        writable: bool  #478 (line in Coconut source)
        executable: bool  #478 (line in Coconut source)
        searchable: bool  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #478 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (readable, writable, executable, searchable,) = _coconut.data_field_getters(4)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('readable', 'writable', 'executable', 'searchable'))  #478 (line in Coconut source)

emptyPermissions = Permissions(False, False, False, False)  #486 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def setOwnerReadable(b: bool, p: Permissions) -> Permissions:  #489 (line in Coconut source)
    """
    setOwnerReadable :: Bool -> Permissions -> Permissions
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(readable=b)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerReadable)  #489 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def setOwnerWritable(b: bool, p: Permissions) -> Permissions:  #496 (line in Coconut source)
    """
    setOwnerWritable :: Bool -> Permissions -> Permissions
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(writable=b)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerWritable)  #496 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def setOwnerExecutable(b: bool, p: Permissions) -> Permissions:  #503 (line in Coconut source)
    """
    setOwnerExecutable :: Bool -> Permissions -> Permissions
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(executable=b)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerExecutable)  #503 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def setOwnerSearchable(b: bool, p: Permissions) -> Permissions:  #510 (line in Coconut source)
    """
    setOwnerSearchable :: Bool -> Permissions -> Permissions
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(searchable=b)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOwnerSearchable)  #510 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _is_executable(path: str) -> bool:  #517 (line in Coconut source)
    if _os.name == "nt":  #519 (line in Coconut source)
        return _os.path.splitext(path)[1].lower() in (".bat", ".cmd", ".com", ".exe")  #518 (line in Coconut source)
    return _coconut_tail_call_of(_os.access)(path, _os.X_OK)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_executable)  #517 (line in Coconut source)


def _get_permissions(path: str) -> Permissions:  #524 (line in Coconut source)
    if not _os.path.exists(path):  #525 (line in Coconut source)
        raise FileNotFoundError(path)  #526 (line in Coconut source)
    is_dir = _os.path.isdir(path)  #527 (line in Coconut source)
    return Permissions(  #528 (line in Coconut source)
        readable=_os.access(path, _os.R_OK),  #529 (line in Coconut source)
        writable=_os.access(path, _os.W_OK),  #530 (line in Coconut source)
        executable=not is_dir and _is_executable(path),  #531 (line in Coconut source)
        searchable=is_dir and _os.access(path, _os.X_OK))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_permissions)  #524 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def getPermissions(path: str) -> IO[Permissions]:  #536 (line in Coconut source)
    """
    getPermissions :: FilePath -> IO Permissions
    -- the current user's permissions on path
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_permissions(path))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPermissions)  #536 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def _set_permissions(path: str, p: Permissions) -> None:  #544 (line in Coconut source)
    _coconut_where_bits_0 = [  #546 (line in Coconut source)
        (p.readable, _stat.S_IRUSR),  #547 (line in Coconut source)
        (p.writable, _stat.S_IWUSR),  #548 (line in Coconut source)
        (p.executable or p.searchable, _stat.S_IXUSR)]  #549 (line in Coconut source)
    _coconut_where_others_0 = _os.stat(path).st_mode & ~(  #551 (line in Coconut source)
        _stat.S_IRUSR | _stat.S_IWUSR | _stat.S_IXUSR)  #552 (line in Coconut source)
    _coconut_where_mode_0 = reduce((_coconut.operator.or_), (bit for on, bit in _coconut_where_bits_0 if on), _coconut_where_others_0)  #554 (line in Coconut source)


    return _coconut_tail_call_of(_os.chmod)(path, _coconut_where_mode_0)  #545 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_permissions)  #544 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def setPermissions(path: str, p: Permissions) -> IO[Unit]:  #557 (line in Coconut source)
    """
    setPermissions :: FilePath -> Permissions -> IO ()
    -- sets the owner's permission bits (the rest are left alone)
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_set_permissions, path, p)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPermissions)  #557 (line in Coconut source)


readable = ((lambda _coconut_obj: _coconut_obj.readable) if TYPE_CHECKING else _coconut.operator.attrgetter("readable"))  #565 (line in Coconut source)
writable = ((lambda _coconut_obj: _coconut_obj.writable) if TYPE_CHECKING else _coconut.operator.attrgetter("writable"))  #566 (line in Coconut source)
executable = ((lambda _coconut_obj: _coconut_obj.executable) if TYPE_CHECKING else _coconut.operator.attrgetter("executable"))  #567 (line in Coconut source)
searchable = ((lambda _coconut_obj: _coconut_obj.searchable) if TYPE_CHECKING else _coconut.operator.attrgetter("searchable"))  #568 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def copyPermissions(source: str, target: str) -> IO[Unit]:  #571 (line in Coconut source)
    """
    copyPermissions :: FilePath -> FilePath -> IO ()
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(_unit_io)(_shutil.copymode, source, target)  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyPermissions)  #571 (line in Coconut source)


__all__ = [  #578 (line in Coconut source)
    "createDirectory",  #579 (line in Coconut source)
    "createDirectoryIfMissing",  #580 (line in Coconut source)
    "removeDirectory",  #581 (line in Coconut source)
    "removeDirectoryRecursive",  #582 (line in Coconut source)
    "removePathForcibly",  #583 (line in Coconut source)
    "removeFile",  #584 (line in Coconut source)
    "renameFile",  #585 (line in Coconut source)
    "renameDirectory",  #586 (line in Coconut source)
    "renamePath",  #587 (line in Coconut source)
    "copyFile",  #588 (line in Coconut source)
    "copyFileWithMetadata",  #589 (line in Coconut source)
    "createFileLink",  #590 (line in Coconut source)
    "createDirectoryLink",  #591 (line in Coconut source)
    "listDirectory",  #592 (line in Coconut source)
    "getDirectoryContents",  #593 (line in Coconut source)
    "getCurrentDirectory",  #594 (line in Coconut source)
    "setCurrentDirectory",  #595 (line in Coconut source)
    "withCurrentDirectory",  #596 (line in Coconut source)
    "getHomeDirectory",  #597 (line in Coconut source)
    "getTemporaryDirectory",  #598 (line in Coconut source)
    "getAppUserDataDirectory",  #599 (line in Coconut source)
    "makeAbsolute",  #600 (line in Coconut source)
    "canonicalizePath",  #601 (line in Coconut source)
    "makeRelativeToCurrentDirectory",  #602 (line in Coconut source)
    "doesPathExist",  #603 (line in Coconut source)
    "doesFileExist",  #604 (line in Coconut source)
    "doesDirectoryExist",  #605 (line in Coconut source)
    "pathIsSymbolicLink",  #606 (line in Coconut source)
    "getSymbolicLinkTarget",  #607 (line in Coconut source)
    "exeExtension",  #608 (line in Coconut source)
    "findExecutable",  #609 (line in Coconut source)
    "findFiles",  #610 (line in Coconut source)
    "findFilesWith",  #611 (line in Coconut source)
    "findFile",  #612 (line in Coconut source)
    "getFileSize",  #613 (line in Coconut source)
    "getModificationTime",  #614 (line in Coconut source)
    "getAccessTime",  #615 (line in Coconut source)
    "Permissions",  #616 (line in Coconut source)
    "emptyPermissions",  #617 (line in Coconut source)
    "setOwnerReadable",  #618 (line in Coconut source)
    "setOwnerWritable",  #619 (line in Coconut source)
    "setOwnerExecutable",  #620 (line in Coconut source)
    "setOwnerSearchable",  #621 (line in Coconut source)
    "getPermissions",  #622 (line in Coconut source)
    "setPermissions",  #623 (line in Coconut source)
    "XdgDirectory",  #624 (line in Coconut source)
    "XdgData",  #625 (line in Coconut source)
    "XdgConfig",  #626 (line in Coconut source)
    "XdgCache",  #627 (line in Coconut source)
    "XdgState",  #628 (line in Coconut source)
    "getXdgDirectory",  #629 (line in Coconut source)
    "XdgDirectoryList",  #630 (line in Coconut source)
    "XdgDataDirs",  #631 (line in Coconut source)
    "XdgConfigDirs",  #632 (line in Coconut source)
    "getXdgDirectoryList",  #633 (line in Coconut source)
    "getUserDocumentsDirectory",  #634 (line in Coconut source)
    "getExecSearchPath",  #635 (line in Coconut source)
    "findExecutables",  #636 (line in Coconut source)
    "findExecutablesInDirectories",  #637 (line in Coconut source)
    "findFileWith",  #638 (line in Coconut source)
    "removeDirectoryLink",  #639 (line in Coconut source)
    "readable",  #640 (line in Coconut source)
    "writable",  #641 (line in Coconut source)
    "executable",  #642 (line in Coconut source)
    "searchable",  #643 (line in Coconut source)
    "copyPermissions",  #644 (line in Coconut source)
    "setAccessTime",  #645 (line in Coconut source)
    "setModificationTime"]  #646 (line in Coconut source)
