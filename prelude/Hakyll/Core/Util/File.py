#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd43be37

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Util/File.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Util.File (the hakyll package): files and directories.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Exception import catch  #11 (line in Coconut source)
from prelude.Control.Monad import filterM  #12 (line in Coconut source)
from prelude.Control.Monad import mapM  #12 (line in Coconut source)
from prelude.Control.Monad import when  #12 (line in Coconut source)
from prelude.System.Directory import createDirectoryIfMissing  #13 (line in Coconut source)
from prelude.System.Directory import doesDirectoryExist  #13 (line in Coconut source)
from prelude.System.Directory import doesPathExist  #13 (line in Coconut source)
from prelude.System.Directory import listDirectory  #13 (line in Coconut source)
from prelude.System.Directory import removeDirectoryRecursive  #13 (line in Coconut source)
from prelude.System.FilePath import normalise  #20 (line in Coconut source)
from prelude.System.FilePath import pathSeparator  #20 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def _normal_path(path: str) -> str:  #23 (line in Coconut source)
    """A path as identifiers have them: with /s on Windows too, so that patterns and routes mean the same there."""  #24 (line in Coconut source)
    return _coconut_tail_call_of(normalise(path).replace)(pathSeparator, "/")  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal_path)  #23 (line in Coconut source)


def _read_text(path: str) -> str:  #28 (line in Coconut source)
    # (Hakyll sets the locale's encoding to this)
    with open(path, encoding="utf-8") as file:  #30 (line in Coconut source)
        return file.read()  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_text)  #28 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def readText(path: str) -> IO[str]:  #34 (line in Coconut source)
    """The text of a source or template, which is in UTF-8, whatever the locale is."""  #35 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_text(path))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readText)  #34 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def makeDirectories(path: str) -> IO[Unit]:  #39 (line in Coconut source)
    """
    makeDirectories :: FilePath -> IO ()
    -- the directories that a file goes into, if they aren't there
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(createDirectoryIfMissing)(True, takeDirectory(path))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeDirectories)  #39 (line in Coconut source)


def _below(directory: str, name: str) -> str:  #47 (line in Coconut source)
    return (f"{directory}/{name}" if directory else name)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_below)  #47 (line in Coconut source)


@do  #52 (line in Coconut source)
@_coconut_lazy_annotated  #53 (line in Coconut source)
async def getRecursiveContents(ignore: _coconut.typing.Callable[[str], IO[bool]], top: str) -> IO[T.List[str]]:  #53 (line in Coconut source)
    """
    getRecursiveContents :: (FilePath -> IO Bool) -> FilePath -> IO [FilePath]
    -- the files anywhere in a directory, relative to it, without those (and
    --  the directories) that a function of that path says to ignore, and
    --  without any that can't be read
    """  #59 (line in Coconut source)

    @do  #61 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #62 (line in Coconut source)
    async def go(directory: str) -> IO[T.List[str]]:  #62 (line in Coconut source)
        if not await doesDirectoryExist(_absolute(top, directory)):  #63 (line in Coconut source)
            return pure([])  #64 (line in Coconut source)
        names = await withPermissions(listDirectory(_absolute(top, directory)), [])  #65 (line in Coconut source)
        paths = await filterM(  #66 (line in Coconut source)
            lambda path: ignore(path).__fmap__((_coconut.operator.not_)),  #67 (line in Coconut source)
            [_below(directory, name) for name in sorted(names)])  #68 (line in Coconut source)
        return mapM(files, paths).__fmap__(  #70 (line in Coconut source)
            lambda found: [path for some in found for path in some])  #71 (line in Coconut source)


    @do  #74 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #75 (line in Coconut source)
    async def files(path: str) -> IO[T.List[str]]:  #75 (line in Coconut source)
        if await doesDirectoryExist(_absolute(top, path)):  #76 (line in Coconut source)
            return go(path)  #77 (line in Coconut source)
        return doesPathExist(_absolute(top, path)).__fmap__(  #78 (line in Coconut source)
            lambda exists: [path,] if exists else [])  #79 (line in Coconut source)


    return go("")  #82 (line in Coconut source)



def _absolute(top: str, path: str) -> str:  #85 (line in Coconut source)
    return f"{top}/{path}" if path else top  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_absolute)  #85 (line in Coconut source)


@do  #88 (line in Coconut source)
@_coconut_lazy_annotated  #89 (line in Coconut source)
async def removeDirectory(path: str) -> IO[Unit]:  #89 (line in Coconut source)
    """
    removeDirectory :: FilePath -> IO ()
    -- with everything in it, if it's there
    """  #93 (line in Coconut source)
    exists = await doesDirectoryExist(path)  #94 (line in Coconut source)
    return when(exists, removeDirectoryRecursive(path))  #95 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def withPermissions(action: IO[_coconut_typevar_A_0], default: _coconut_typevar_A_0) -> IO[_coconut_typevar_A_0]:  #98 (line in Coconut source)
    """
    withPermissions :: IO a -> a -> IO a
    -- the default if there's no permission to do it
    """  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _coconut_lambda_0(_: PermissionError):  #103 (line in Coconut source)
        return _coconut_tail_call_of(pure)(default)  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"PermissionError": lambda: PermissionError})  #103 (line in Coconut source)



    return _coconut_tail_call_of(catch)(action, _coconut_lambda_0)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPermissions)  #98 (line in Coconut source)


__all__ = [  #106 (line in Coconut source)
    "readText",  #107 (line in Coconut source)
    "makeDirectories",  #108 (line in Coconut source)
    "getRecursiveContents",  #109 (line in Coconut source)
    "removeDirectory",  #110 (line in Coconut source)
    "withPermissions"]  #111 (line in Coconut source)
