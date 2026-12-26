#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9ff5bd9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/UnliftIO/Directory.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
UnliftIO.Directory (the unliftio package): System.Directory, for any
MonadUnliftIO.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.System.Directory import XdgData  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import XdgConfig  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import XdgCache  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import XdgState  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import XdgDataDirs  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import XdgConfigDirs  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import XdgDirectory  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import XdgDirectoryList  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import exeExtension  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import Permissions  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import emptyPermissions  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import readable  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import writable  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import executable  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import searchable  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import setOwnerReadable  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import setOwnerWritable  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import setOwnerExecutable  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.System.Directory import setOwnerSearchable  # NOQA (re-exported)  #9 (line in Coconut source)
import prelude.System.Directory as _Directory  #30 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #31 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import unlifted  #31 (line in Coconut source)

getCurrentDirectory: T.Any = liftIO(_Directory.getCurrentDirectory)  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
getHomeDirectory: T.Any = liftIO(_Directory.getHomeDirectory)  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
getUserDocumentsDirectory: T.Any = liftIO(_Directory.getUserDocumentsDirectory)  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
getTemporaryDirectory: T.Any = liftIO(_Directory.getTemporaryDirectory)  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
createDirectory = lifted(_Directory.createDirectory)  #37 (line in Coconut source)
createDirectoryIfMissing = lifted(_Directory.createDirectoryIfMissing)  #38 (line in Coconut source)
createFileLink = lifted(_Directory.createFileLink)  #39 (line in Coconut source)
createDirectoryLink = lifted(_Directory.createDirectoryLink)  #40 (line in Coconut source)
removeDirectoryLink = lifted(_Directory.removeDirectoryLink)  #41 (line in Coconut source)
getSymbolicLinkTarget = lifted(_Directory.getSymbolicLinkTarget)  #42 (line in Coconut source)
removeDirectory = lifted(_Directory.removeDirectory)  #43 (line in Coconut source)
removeDirectoryRecursive = lifted(_Directory.removeDirectoryRecursive)  #44 (line in Coconut source)
removePathForcibly = lifted(_Directory.removePathForcibly)  #45 (line in Coconut source)
renameDirectory = lifted(_Directory.renameDirectory)  #46 (line in Coconut source)
listDirectory = lifted(_Directory.listDirectory)  #47 (line in Coconut source)
getDirectoryContents = lifted(_Directory.getDirectoryContents)  #48 (line in Coconut source)
setCurrentDirectory = lifted(_Directory.setCurrentDirectory)  #49 (line in Coconut source)
getXdgDirectory = lifted(_Directory.getXdgDirectory)  #50 (line in Coconut source)
getXdgDirectoryList = lifted(_Directory.getXdgDirectoryList)  #51 (line in Coconut source)
getAppUserDataDirectory = lifted(_Directory.getAppUserDataDirectory)  #52 (line in Coconut source)
removeFile = lifted(_Directory.removeFile)  #53 (line in Coconut source)
renameFile = lifted(_Directory.renameFile)  #54 (line in Coconut source)
renamePath = lifted(_Directory.renamePath)  #55 (line in Coconut source)
copyFile = lifted(_Directory.copyFile)  #56 (line in Coconut source)
copyFileWithMetadata = lifted(_Directory.copyFileWithMetadata)  #57 (line in Coconut source)
canonicalizePath = lifted(_Directory.canonicalizePath)  #58 (line in Coconut source)
makeAbsolute = lifted(_Directory.makeAbsolute)  #59 (line in Coconut source)
makeRelativeToCurrentDirectory = lifted(_Directory.makeRelativeToCurrentDirectory)  #60 (line in Coconut source)
findExecutable = lifted(_Directory.findExecutable)  #61 (line in Coconut source)
findExecutables = lifted(_Directory.findExecutables)  #62 (line in Coconut source)
findExecutablesInDirectories = lifted(_Directory.findExecutablesInDirectories)  #63 (line in Coconut source)
findFile = lifted(_Directory.findFile)  #64 (line in Coconut source)
findFiles = lifted(_Directory.findFiles)  #65 (line in Coconut source)
getFileSize = lifted(_Directory.getFileSize)  #66 (line in Coconut source)
doesPathExist = lifted(_Directory.doesPathExist)  #67 (line in Coconut source)
doesFileExist = lifted(_Directory.doesFileExist)  #68 (line in Coconut source)
doesDirectoryExist = lifted(_Directory.doesDirectoryExist)  #69 (line in Coconut source)
pathIsSymbolicLink = lifted(_Directory.pathIsSymbolicLink)  #70 (line in Coconut source)
getPermissions = lifted(_Directory.getPermissions)  #71 (line in Coconut source)
setPermissions = lifted(_Directory.setPermissions)  #72 (line in Coconut source)
copyPermissions = lifted(_Directory.copyPermissions)  #73 (line in Coconut source)
getAccessTime = lifted(_Directory.getAccessTime)  #74 (line in Coconut source)
getModificationTime = lifted(_Directory.getModificationTime)  #75 (line in Coconut source)
setAccessTime = lifted(_Directory.setAccessTime)  #76 (line in Coconut source)
setModificationTime = lifted(_Directory.setModificationTime)  #77 (line in Coconut source)

# (taking actions, in the arguments with these positions)
withCurrentDirectory = unlifted(_Directory.withCurrentDirectory, 1)  #80 (line in Coconut source)
findFileWith = unlifted(_Directory.findFileWith, 0)  #81 (line in Coconut source)
findFilesWith = unlifted(_Directory.findFilesWith, 0)  #82 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "XdgData",  #86 (line in Coconut source)
    "XdgConfig",  #87 (line in Coconut source)
    "XdgCache",  #88 (line in Coconut source)
    "XdgState",  #89 (line in Coconut source)
    "XdgDataDirs",  #90 (line in Coconut source)
    "XdgConfigDirs",  #91 (line in Coconut source)
    "createDirectory",  #92 (line in Coconut source)
    "createDirectoryIfMissing",  #93 (line in Coconut source)
    "createFileLink",  #94 (line in Coconut source)
    "createDirectoryLink",  #95 (line in Coconut source)
    "removeDirectoryLink",  #96 (line in Coconut source)
    "getSymbolicLinkTarget",  #97 (line in Coconut source)
    "removeDirectory",  #98 (line in Coconut source)
    "removeDirectoryRecursive",  #99 (line in Coconut source)
    "removePathForcibly",  #100 (line in Coconut source)
    "renameDirectory",  #101 (line in Coconut source)
    "listDirectory",  #102 (line in Coconut source)
    "getDirectoryContents",  #103 (line in Coconut source)
    "getCurrentDirectory",  #104 (line in Coconut source)
    "setCurrentDirectory",  #105 (line in Coconut source)
    "withCurrentDirectory",  #106 (line in Coconut source)
    "getHomeDirectory",  #107 (line in Coconut source)
    "XdgDirectory",  #108 (line in Coconut source)
    "getXdgDirectory",  #109 (line in Coconut source)
    "XdgDirectoryList",  #110 (line in Coconut source)
    "getXdgDirectoryList",  #111 (line in Coconut source)
    "getAppUserDataDirectory",  #112 (line in Coconut source)
    "getUserDocumentsDirectory",  #113 (line in Coconut source)
    "getTemporaryDirectory",  #114 (line in Coconut source)
    "removeFile",  #115 (line in Coconut source)
    "renameFile",  #116 (line in Coconut source)
    "renamePath",  #117 (line in Coconut source)
    "copyFile",  #118 (line in Coconut source)
    "copyFileWithMetadata",  #119 (line in Coconut source)
    "canonicalizePath",  #120 (line in Coconut source)
    "makeAbsolute",  #121 (line in Coconut source)
    "makeRelativeToCurrentDirectory",  #122 (line in Coconut source)
    "findExecutable",  #123 (line in Coconut source)
    "findExecutables",  #124 (line in Coconut source)
    "findExecutablesInDirectories",  #125 (line in Coconut source)
    "findFile",  #126 (line in Coconut source)
    "findFiles",  #127 (line in Coconut source)
    "findFileWith",  #128 (line in Coconut source)
    "findFilesWith",  #129 (line in Coconut source)
    "exeExtension",  #130 (line in Coconut source)
    "getFileSize",  #131 (line in Coconut source)
    "doesPathExist",  #132 (line in Coconut source)
    "doesFileExist",  #133 (line in Coconut source)
    "doesDirectoryExist",  #134 (line in Coconut source)
    "pathIsSymbolicLink",  #135 (line in Coconut source)
    "Permissions",  #136 (line in Coconut source)
    "emptyPermissions",  #137 (line in Coconut source)
    "readable",  #138 (line in Coconut source)
    "writable",  #139 (line in Coconut source)
    "executable",  #140 (line in Coconut source)
    "searchable",  #141 (line in Coconut source)
    "setOwnerReadable",  #142 (line in Coconut source)
    "setOwnerWritable",  #143 (line in Coconut source)
    "setOwnerExecutable",  #144 (line in Coconut source)
    "setOwnerSearchable",  #145 (line in Coconut source)
    "getPermissions",  #146 (line in Coconut source)
    "setPermissions",  #147 (line in Coconut source)
    "copyPermissions",  #148 (line in Coconut source)
    "getAccessTime",  #149 (line in Coconut source)
    "getModificationTime",  #150 (line in Coconut source)
    "setAccessTime",  #151 (line in Coconut source)
    "setModificationTime"]  #152 (line in Coconut source)
