#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe395c53f

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/System/FilePath/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FilePath: manipulating file paths as strings (as in Haskell's
filepath package), with the conventions of the current platform.

Haskell's (</>) and (<.>) are combine and addExtension, and the custom
operators </> and <.> (from prelude.System.FilePath import operator </>).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
import os as _os  #10 (line in Coconut source)
import os.path as _path  #11 (line in Coconut source)
import re as _re  #12 (line in Coconut source)

from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)


FilePath = str  #18 (line in Coconut source)

#: the platform's path separator, e.g. "/"
pathSeparator: str = _path.sep  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)

#: all the characters that separate path components on this platform
pathSeparators: str = _path.sep + (_path.altsep or "")  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)

#: the separator in the PATH environment variable, e.g. ":"
searchPathSeparator: str = _path.pathsep  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)

#: the character that starts a file extension
extSeparator: str = "."  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


def isPathSeparator(c: str) -> bool:  #33 (line in Coconut source)
    """
    isPathSeparator :: Char -> Bool
    """  #36 (line in Coconut source)
    return c in pathSeparators  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPathSeparator)  #33 (line in Coconut source)


def isSearchPathSeparator(c: str) -> bool:  #40 (line in Coconut source)
    """
    isSearchPathSeparator :: Char -> Bool
    """  #43 (line in Coconut source)
    return c == searchPathSeparator  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSearchPathSeparator)  #40 (line in Coconut source)


def isExtSeparator(c: str) -> bool:  #47 (line in Coconut source)
    """
    isExtSeparator :: Char -> Bool
    """  #50 (line in Coconut source)
    return c == extSeparator  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExtSeparator)  #47 (line in Coconut source)


def splitSearchPath(s: str) -> T.List[str]:  #54 (line in Coconut source)
    """
    splitSearchPath :: String -> [FilePath]
    -- splits a PATH-style list (blank entries mean the current directory)
    """  #58 (line in Coconut source)
    return [p or "." for p in s.split(searchPathSeparator)]  #59 (line in Coconut source)


#: getSearchPath :: IO [FilePath]
#: -- the directories in the PATH environment variable
if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitSearchPath)  #54 (line in Coconut source)


getSearchPath: IO[T.List[str]] = IO(lambda: splitSearchPath(_os.environ.get("PATH", "")))  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


# Drives (on POSIX, the only one is /):


def splitDrive(p: str) -> (_coconut.typing.Tuple[str, str]):  #70 (line in Coconut source)
    """
    splitDrive :: FilePath -> (FilePath, FilePath)
    -- splitDrive("/test") == ("/", "test") on POSIX, and
    --  splitDrive("c:/file") == ("c:/", "file") on Windows
    """  #75 (line in Coconut source)
    _coconut_where_drive_0, _coconut_where_rest_0 = _path.splitdrive(p)  #77 (line in Coconut source)
    _coconut_where_end_0 = (  #78 (line in Coconut source)
        len(p) - len(_coconut_where_rest_0.lstrip(pathSeparators)) if _coconut_where_drive_0 or _os.name != "nt" else 0)  #79 (line in Coconut source)


    return (p[:_coconut_where_end_0], p[_coconut_where_end_0:])  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitDrive)  #70 (line in Coconut source)


def takeDrive(p: str) -> str:  #83 (line in Coconut source)
    """
    takeDrive :: FilePath -> FilePath
    """  #86 (line in Coconut source)
    return splitDrive(p)[0]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDrive)  #83 (line in Coconut source)


def dropDrive(p: str) -> str:  #90 (line in Coconut source)
    """
    dropDrive :: FilePath -> FilePath
    """  #93 (line in Coconut source)
    return splitDrive(p)[1]  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDrive)  #90 (line in Coconut source)


def hasDrive(p: str) -> bool:  #97 (line in Coconut source)
    """
    hasDrive :: FilePath -> Bool
    """  #100 (line in Coconut source)
    return bool(takeDrive(p))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasDrive)  #97 (line in Coconut source)


def isDrive(p: str) -> bool:  #104 (line in Coconut source)
    """
    isDrive :: FilePath -> Bool
    -- whether p is just a drive
    """  #108 (line in Coconut source)
    return bool(p) and not dropDrive(p)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDrive)  #104 (line in Coconut source)


def joinDrive(drive: str, p: str) -> str:  #112 (line in Coconut source)
    """
    joinDrive :: FilePath -> FilePath -> FilePath
    """  #115 (line in Coconut source)
    return drive + p if not (drive and p) or isPathSeparator(drive[-1]) or (_os.name == "nt" and drive[1:] == ":") else (  #116 (line in Coconut source)
        drive + pathSeparator + p)  #117 (line in Coconut source)


# Extensions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinDrive)  #112 (line in Coconut source)


def splitExtension(p: str) -> (_coconut.typing.Tuple[str, str]):  #124 (line in Coconut source)
    """
    splitExtension :: FilePath -> (String, String)
    -- splitExtension("dir/file.tar.gz") == ("dir/file.tar", ".gz"), and
    --  splitExtension(".bashrc") == ("", ".bashrc")
    """  #129 (line in Coconut source)
    _coconut_where_name_0 = takeFileName(p)  #131 (line in Coconut source)
    _coconut_where_dot_0 = _coconut_where_name_0.rfind(extSeparator)  #132 (line in Coconut source)


    return (p, "") if _coconut_where_dot_0 < 0 else (p[:len(p) - len(_coconut_where_name_0) + _coconut_where_dot_0], _coconut_where_name_0[_coconut_where_dot_0:])  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtension)  #124 (line in Coconut source)


def takeExtension(p: str) -> str:  #135 (line in Coconut source)
    """
    takeExtension :: FilePath -> String
    """  #138 (line in Coconut source)
    return splitExtension(p)[1]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExtension)  #135 (line in Coconut source)


def dropExtension(p: str) -> str:  #142 (line in Coconut source)
    """
    dropExtension :: FilePath -> FilePath
    """  #145 (line in Coconut source)
    return splitExtension(p)[0]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropExtension)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def replaceExtension(p: str, ext: str) -> str:  #149 (line in Coconut source)
    """
    replaceExtension :: FilePath -> String -> FilePath
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(addExtension)(dropExtension(p), ext)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceExtension)  #149 (line in Coconut source)


def addExtension(p: str, ext: str) -> str:  #156 (line in Coconut source)
    """
    addExtension :: FilePath -> String -> FilePath
    (<.>) = addExtension
    -- adds ext (with or without its leading dot) to p
    """  #161 (line in Coconut source)
    return p if not ext else p + ext if ext.startswith(extSeparator) else p + extSeparator + ext  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExtension)  #156 (line in Coconut source)


def hasExtension(p: str) -> bool:  #165 (line in Coconut source)
    """
    hasExtension :: FilePath -> Bool
    """  #168 (line in Coconut source)
    return bool(takeExtension(p))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasExtension)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def isExtensionOf(ext: str, p: str) -> bool:  #172 (line in Coconut source)
    """
    isExtensionOf :: String -> FilePath -> Bool
    -- isExtensionOf("gz", "a.tar.gz") and isExtensionOf(".tar.gz", "a.tar.gz")
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(takeFileName(p).endswith)(ext if ext.startswith(extSeparator) else extSeparator + ext)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExtensionOf)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def stripExtension(ext: str, p: str) -> Maybe[str]:  #180 (line in Coconut source)
    """
    stripExtension :: String -> FilePath -> Maybe FilePath
    -- stripExtension("hs.o", "foo.x.hs.o") == Just("foo.x")
    """  #184 (line in Coconut source)
    _coconut_where_dotted_0 = ext if ext.startswith(extSeparator) else extSeparator + ext  #186 (line in Coconut source)


    if not ext:  #185 (line in Coconut source)
        return _coconut_tail_call_of(Just)(p)  #185 (line in Coconut source)
    if p.endswith(_coconut_where_dotted_0):  #185 (line in Coconut source)
        return _coconut_tail_call_of(Just)(p[:-len(_coconut_where_dotted_0)])  #185 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripExtension)  #180 (line in Coconut source)


def splitExtensions(p: str) -> (_coconut.typing.Tuple[str, str]):  #189 (line in Coconut source)
    """
    splitExtensions :: FilePath -> (FilePath, String)
    -- splitExtensions("dir/file.tar.gz") == ("dir/file", ".tar.gz")
    """  #193 (line in Coconut source)
    _coconut_where_name_1 = takeFileName(p)  #195 (line in Coconut source)
    _coconut_where_dot_1 = _coconut_where_name_1.find(extSeparator)  #196 (line in Coconut source)
    _coconut_where_exts_0 = _coconut_where_name_1[_coconut_where_dot_1:] if _coconut_where_dot_1 >= 0 else ""  #197 (line in Coconut source)


    return (p[:len(p) - len(_coconut_where_exts_0)], _coconut_where_exts_0)  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtensions)  #189 (line in Coconut source)


def takeExtensions(p: str) -> str:  #200 (line in Coconut source)
    """
    takeExtensions :: FilePath -> String
    """  #203 (line in Coconut source)
    return splitExtensions(p)[1]  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExtensions)  #200 (line in Coconut source)


def dropExtensions(p: str) -> str:  #207 (line in Coconut source)
    """
    dropExtensions :: FilePath -> FilePath
    """  #210 (line in Coconut source)
    return splitExtensions(p)[0]  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropExtensions)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def replaceExtensions(p: str, ext: str) -> str:  #214 (line in Coconut source)
    """
    replaceExtensions :: FilePath -> String -> FilePath
    -- replaceExtensions("file.fred.bob", "txt") == "file.txt"
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(addExtension)(dropExtensions(p), ext)  #219 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceExtensions)  #214 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _coconut_op_U2d_U3c_U2e_U3e(p: str, ext: str) -> str:  #226 (line in Coconut source)
    """
    (-<.>) :: FilePath -> String -> FilePath
    -- replaceExtension
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(replaceExtension)(p, ext)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3c_U2e_U3e)  #226 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _coconut_op_U3c_U2e_U3e(p: str, ext: str) -> str:  #234 (line in Coconut source)
    """
    (<.>) :: FilePath -> String -> FilePath
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(addExtension)(p, ext)  #238 (line in Coconut source)


# File names and directories:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3e)  #234 (line in Coconut source)


def splitFileName(p: str) -> (_coconut.typing.Tuple[str, str]):  #244 (line in Coconut source)
    """
    splitFileName :: FilePath -> (String, String)
    -- splitFileName("dir/file.txt") == ("dir/", "file.txt"), and the
    --  directory of a bare file name is "./"
    """  #249 (line in Coconut source)
    _coconut_where_name_2 = (  #251 (line in Coconut source)
        (_path.basename)(p.rstrip(pathSeparators))  #252 (line in Coconut source)
        if p and not isPathSeparator(p[-1])  #253 (line in Coconut source)
        else "")  #254 (line in Coconut source)
    _coconut_where_directory_0 = p[:len(p) - len(_coconut_where_name_2)]  #256 (line in Coconut source)


    return (_coconut_where_directory_0 or "." + pathSeparator, _coconut_where_name_2)  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitFileName)  #244 (line in Coconut source)


def takeFileName(p: str) -> str:  #259 (line in Coconut source)
    """
    takeFileName :: FilePath -> FilePath
    """  #262 (line in Coconut source)
    return splitFileName(p)[1]  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeFileName)  #259 (line in Coconut source)


def _raw_directory(p: str) -> str:  #266 (line in Coconut source)
    return p[:len(p) - len(takeFileName(p))]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_directory)  #266 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def replaceFileName(p: str, name: str) -> str:  #270 (line in Coconut source)
    """
    replaceFileName :: FilePath -> String -> FilePath
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(combine)(_raw_directory(p), name)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceFileName)  #270 (line in Coconut source)


def dropFileName(p: str) -> str:  #277 (line in Coconut source)
    """
    dropFileName :: FilePath -> FilePath
    """  #280 (line in Coconut source)
    return splitFileName(p)[0]  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropFileName)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def takeBaseName(p: str) -> str:  #284 (line in Coconut source)
    """
    takeBaseName :: FilePath -> String
    -- the file name without its extension
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(dropExtension)(takeFileName(p))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeBaseName)  #284 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def replaceBaseName(p: str, name: str) -> str:  #292 (line in Coconut source)
    """
    replaceBaseName :: FilePath -> String -> FilePath
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(combine)(_raw_directory(p), addExtension(name, takeExtension(p)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceBaseName)  #292 (line in Coconut source)


def takeDirectory(p: str) -> str:  #299 (line in Coconut source)
    """
    takeDirectory :: FilePath -> FilePath
    -- takeDirectory("dir/file.txt") == "dir", and "." for a bare file name
    """  #303 (line in Coconut source)
    return _path.dirname(p) or "."  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDirectory)  #299 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def replaceDirectory(p: str, directory: str) -> str:  #307 (line in Coconut source)
    """
    replaceDirectory :: FilePath -> String -> FilePath
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(combine)(directory, takeFileName(p))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceDirectory)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def combine(a: str, b: str) -> str:  #314 (line in Coconut source)
    """
    combine :: FilePath -> FilePath -> FilePath
    (</>) = combine
    -- joins two paths; if b is absolute, the result is b
    """  #319 (line in Coconut source)
    if a:  #320 (line in Coconut source)
        return _coconut_tail_call_of(_path.join)(a, b)  #320 (line in Coconut source)
    return b  #320 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine)  #314 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def _coconut_op_U3c_U2f_U3e(a: str, b: str) -> str:  #326 (line in Coconut source)
    """
    (</>) :: FilePath -> FilePath -> FilePath
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(combine)(a, b)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U3e)  #326 (line in Coconut source)


def splitPath(p: str) -> T.List[str]:  #333 (line in Coconut source)
    """
    splitPath :: FilePath -> [FilePath]
    -- splitPath("/dir/file.txt") == ["/", "dir/", "file.txt"]
    """  #337 (line in Coconut source)
    return [part for part in _split_path_parts(p) if part]  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPath)  #333 (line in Coconut source)


def _split_path_parts(p: str) -> T.List[str]:  #341 (line in Coconut source)
    _coconut_where_root_0 = p[:len(p) - len(p.lstrip(pathSeparators))]  #343 (line in Coconut source)
    _coconut_where_seps_0 = _re.escape(pathSeparators)  #344 (line in Coconut source)


    return [_coconut_where_root_0,] + _re.findall("[^" + _coconut_where_seps_0 + "]+[" + _coconut_where_seps_0 + "]*", p[len(_coconut_where_root_0):])  #342 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path_parts)  #341 (line in Coconut source)


def splitDirectories(p: str) -> T.List[str]:  #347 (line in Coconut source)
    """
    splitDirectories :: FilePath -> [FilePath]
    -- splitDirectories("/dir/file.txt") == ["/", "dir", "file.txt"]
    """  #351 (line in Coconut source)
    return [  #352 (line in Coconut source)
        part if part == pathSeparator else part.rstrip(pathSeparators)  #353 (line in Coconut source)
        for part in splitPath(p)]  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitDirectories)  #347 (line in Coconut source)


def joinPath(parts: _coconut.typing.Iterable[str]) -> str:  #358 (line in Coconut source)
    """
    joinPath :: [FilePath] -> FilePath
    """  #361 (line in Coconut source)
    return reduce(combine, parts, "")  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinPath)  #358 (line in Coconut source)


def normalise(p: str) -> str:  #365 (line in Coconut source)
    """
    normalise :: FilePath -> FilePath
    -- removes redundant separators and "." components (but, unlike
    --  os.path.normpath, keeps ".." components, as Haskell does)
    """  #370 (line in Coconut source)
    _coconut_where_root_1 = pathSeparator if p.startswith(pathSeparator) else ""  #372 (line in Coconut source)
    _coconut_where_body_0 = pathSeparator.join(  #373 (line in Coconut source)
        (part for part in p.split(pathSeparator) if part not in ("", ".")))  #374 (line in Coconut source)
    _coconut_where_core_0 = _coconut_where_root_1 + _coconut_where_body_0  #376 (line in Coconut source)
    _coconut_where_ends_with_separator_0 = p.endswith(pathSeparator) or p.endswith(  #377 (line in Coconut source)
        pathSeparator + ".")  #378 (line in Coconut source)


    return _coconut_where_core_0 + pathSeparator if _coconut_where_body_0 and _coconut_where_ends_with_separator_0 else _coconut_where_core_0 or ("." + pathSeparator if _coconut_where_ends_with_separator_0 else ".")  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalise)  #365 (line in Coconut source)


def makeRelative(root: str, p: str) -> str:  #382 (line in Coconut source)
    """
    makeRelative :: FilePath -> FilePath -> FilePath
    -- p relative to root, if p is inside root (otherwise p)
    """  #386 (line in Coconut source)
    _coconut_where_inside_0 = (  #388 (line in Coconut source)
        bool(root)  #389 (line in Coconut source)
        and _path.commonpath([_path.abspath(root), _path.abspath(p)])  #390 (line in Coconut source)
        == _path.abspath(root))  #391 (line in Coconut source)
    _coconut_where_rel_0 = _path.relpath(p, root) if _coconut_where_inside_0 else p  #393 (line in Coconut source)


    return _coconut_where_rel_0 + pathSeparator if _coconut_where_inside_0 and _coconut_where_rel_0 != "." and hasTrailingPathSeparator(p) else _coconut_where_rel_0 if _coconut_where_inside_0 else p  #387 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelative)  #382 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def isAbsolute(p: str) -> bool:  #396 (line in Coconut source)
    """
    isAbsolute :: FilePath -> Bool
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(_path.isabs)(p)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAbsolute)  #396 (line in Coconut source)


def isRelative(p: str) -> bool:  #403 (line in Coconut source)
    """
    isRelative :: FilePath -> Bool
    """  #406 (line in Coconut source)
    return not isAbsolute(p)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRelative)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def hasTrailingPathSeparator(p: str) -> bool:  #410 (line in Coconut source)
    """
    hasTrailingPathSeparator :: FilePath -> Bool
    """  #413 (line in Coconut source)
    if TYPE_CHECKING:  #414 (line in Coconut source)
        return bool(p) and isPathSeparator(p[-1])  #414 (line in Coconut source)
    else:  #414 (line in Coconut source)
        _coconut_tail_operand_0 = bool(p)  #414 (line in Coconut source)
        if not _coconut_tail_operand_0:  #414 (line in Coconut source)
            return _coconut_tail_operand_0  #414 (line in Coconut source)
        return _coconut_tail_call_of(isPathSeparator)(p[-1])  #414 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasTrailingPathSeparator)  #410 (line in Coconut source)


def addTrailingPathSeparator(p: str) -> str:  #417 (line in Coconut source)
    """
    addTrailingPathSeparator :: FilePath -> FilePath
    """  #420 (line in Coconut source)
    return p if hasTrailingPathSeparator(p) else p + pathSeparator  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addTrailingPathSeparator)  #417 (line in Coconut source)


def dropTrailingPathSeparator(p: str) -> str:  #424 (line in Coconut source)
    """
    dropTrailingPathSeparator :: FilePath -> FilePath
    """  #427 (line in Coconut source)
    return p.rstrip(pathSeparators) or p[:1] if hasTrailingPathSeparator(p) else p  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropTrailingPathSeparator)  #424 (line in Coconut source)


def equalFilePath(a: str, b: str) -> bool:  #431 (line in Coconut source)
    """
    equalFilePath :: FilePath -> FilePath -> Bool
    """  #434 (line in Coconut source)
    return dropTrailingPathSeparator(normalise(a)) == dropTrailingPathSeparator(normalise(b))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equalFilePath)  #431 (line in Coconut source)


def isValid(p: str) -> bool:  #438 (line in Coconut source)
    """
    isValid :: FilePath -> Bool
    """  #441 (line in Coconut source)
    return bool(p) and "\0" not in p  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValid)  #438 (line in Coconut source)


def makeValid(p: str) -> str:  #445 (line in Coconut source)
    """
    makeValid :: FilePath -> FilePath
    """  #448 (line in Coconut source)
    return p.replace("\0", "_") or "_"  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeValid)  #445 (line in Coconut source)


__all__ = [  #452 (line in Coconut source)
    "FilePath",  #453 (line in Coconut source)
    "pathSeparator",  #454 (line in Coconut source)
    "pathSeparators",  #455 (line in Coconut source)
    "searchPathSeparator",  #456 (line in Coconut source)
    "extSeparator",  #457 (line in Coconut source)
    "isPathSeparator",  #458 (line in Coconut source)
    "splitSearchPath",  #459 (line in Coconut source)
    "splitExtension",  #460 (line in Coconut source)
    "takeExtension",  #461 (line in Coconut source)
    "dropExtension",  #462 (line in Coconut source)
    "replaceExtension",  #463 (line in Coconut source)
    "addExtension",  #464 (line in Coconut source)
    "hasExtension",  #465 (line in Coconut source)
    "isExtensionOf",  #466 (line in Coconut source)
    "stripExtension",  #467 (line in Coconut source)
    "splitExtensions",  #468 (line in Coconut source)
    "takeExtensions",  #469 (line in Coconut source)
    "dropExtensions", "_coconut_op_U3c_U2e_U3e",  #470 (line in Coconut source)
    "splitFileName",  #472 (line in Coconut source)
    "takeFileName",  #473 (line in Coconut source)
    "replaceFileName",  #474 (line in Coconut source)
    "dropFileName",  #475 (line in Coconut source)
    "takeBaseName",  #476 (line in Coconut source)
    "replaceBaseName",  #477 (line in Coconut source)
    "takeDirectory",  #478 (line in Coconut source)
    "replaceDirectory",  #479 (line in Coconut source)
    "combine", "_coconut_op_U3c_U2f_U3e",  #480 (line in Coconut source)
    "splitPath",  #482 (line in Coconut source)
    "splitDirectories",  #483 (line in Coconut source)
    "joinPath",  #484 (line in Coconut source)
    "normalise",  #485 (line in Coconut source)
    "makeRelative",  #486 (line in Coconut source)
    "isAbsolute",  #487 (line in Coconut source)
    "isRelative",  #488 (line in Coconut source)
    "hasTrailingPathSeparator",  #489 (line in Coconut source)
    "addTrailingPathSeparator",  #490 (line in Coconut source)
    "dropTrailingPathSeparator",  #491 (line in Coconut source)
    "equalFilePath",  #492 (line in Coconut source)
    "isValid",  #493 (line in Coconut source)
    "isSearchPathSeparator",  #494 (line in Coconut source)
    "isExtSeparator",  #495 (line in Coconut source)
    "getSearchPath",  #496 (line in Coconut source)
    "splitDrive",  #497 (line in Coconut source)
    "joinDrive",  #498 (line in Coconut source)
    "takeDrive",  #499 (line in Coconut source)
    "dropDrive",  #500 (line in Coconut source)
    "hasDrive",  #501 (line in Coconut source)
    "isDrive",  #502 (line in Coconut source)
    "replaceExtensions", "_coconut_op_U2d_U3c_U2e_U3e",  #503 (line in Coconut source)
    "makeValid"]  #505 (line in Coconut source)
